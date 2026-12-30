"""`curate`: add a module folder (from scratch or pulled from a registry), freeze its seed, export its rows, check rows
and quotes, fetch articles."""

import csv
import io
import json
import os
import re
import tempfile
import urllib.request
from collections import Counter
from pathlib import Path

import typer
import yaml
from just_dna_compiler.compiler import reverse_module

from just_dna_curation.check import (
    FAILING, INFO, INPUT_MISSING, UNKNOWN, WARNING, Finding, Kind, check_quotes, check_rows, cited_notes, exit_code,
    ordered, summary,
)
from just_dna_curation.export import (HERITABILITY, QUOTE_SOURCES, InputMissing, Refused, export_module, format_version, write)
from just_dna_curation.fetch import Outcome, Source, Supplement, fetch
from just_dna_curation.seed import SeedExists, add_to_seed, seed_module, write_pull_record

app = typer.Typer(no_args_is_help=True, add_completion=False)
check_app = typer.Typer(
    no_args_is_help=True,
    help="The checks of docs/FORMATS.md. Exit 0 all passed, 1 a failure, 2 an input missing, 4 nothing failed but "
    "something (or everything) could not be checked.",
)
app.add_typer(check_app, name="check")

DEFAULT_REGISTRY = "https://module-polygon.just-dna.life"
NAME_PATTERN = re.compile(r"^[a-z][a-z0-9_]*$")

REQUIREMENTS_TEMPLATE = """\
# {title}: requirements

The person's document. The curator reads it whole before the first row and never settles what it
leaves open; that goes to the person.

## What the module reports

<!-- The trait or condition, for whom, and what a reader learns from a result. -->

## Seed list

<!-- Where the variants come from: the module's current spec, an anchor GWAS, a panel. -->

## What counts as evidence

<!-- Which study designs set which tier; what replication means here; what drops a row. -->

## Decisions left to the module's author

<!-- Open questions, numbered, each answered here once the person decides. -->
"""

PROGRESS_TEMPLATE = """\
# {title}: curation progress

The curator's order of work for this module, and why that order.

## Next

## Done
"""


def _module_dir(root: Path, name: str) -> Path:
    if not NAME_PATTERN.match(name):
        raise typer.BadParameter(f"{name!r}: a module name is lower case letters, digits and underscores")
    target = root / "modules" / name
    if target.exists():
        raise typer.BadParameter(f"{target} already exists; a module is added once")
    return target


def _write_templates(target: Path, title: str) -> None:
    (target / "rows").mkdir(parents=True, exist_ok=True)
    (target / "rows" / ".gitkeep").touch()
    (target / "REQUIREMENTS.md").write_text(REQUIREMENTS_TEMPLATE.format(title=title))
    (target / "PROGRESS.md").write_text(PROGRESS_TEMPLATE.format(title=title))


HUMAN_TAXON = 9606


def known_assemblies() -> frozenset[str] | None:
    """The assemblies the installed just-dna-format names, or None where it names none (it holds the human
    contigs alone, and then which build a spec may carry is unknown here rather than decided here)."""
    from just_dna_format import spelling
    table = getattr(spelling, "ASSEMBLIES", None)
    return frozenset(table) if table else None


def assembly_taxon(build: str) -> int | None:
    """The NCBI taxon the installed just-dna-format gives that assembly, or None where it gives none (an
    older library that names no assemblies, or a build it does not know). Unknown, never a guess: the taxon
    is the library's to state, and nothing here infers one from an assembly's name."""
    from just_dna_format import spelling
    table = getattr(spelling, "ASSEMBLIES", None)
    entry = table.get(build) if table else None
    return getattr(entry, "taxon", None)


def spec_takes_species() -> bool:
    """Whether the installed just-dna-format's module spec declares a `species` field (0.14's RM652).

    It is asked rather than assumed because the spec forbids a key it does not declare: on the pinned 0.13.x
    a `species:` line is not ignored, it refuses the whole spec, and every check and export of that module
    then fails (measured 2026-12-24)."""
    from just_dna_format.spec import ModuleSpecConfig
    return "species" in ModuleSpecConfig.model_fields


def new_module_folder(root: Path, name: str, title: str, description: str, build: str = "GRCh38") -> Path:
    """Create modules/<name>/ with an empty spec, templates and rows/.

    `build` is written into the spec as it is given. A module of another species carries its own assembly
    (`CanFam3.1`, `Felis_catus_9.0`), and the default is human only because most modules here are: a dog module
    scaffolded before this parameter existed said `GRCh38` while every row of it was a dog's (RM48).

    Where the library states that assembly's taxon and its spec declares the field, the taxon is written as
    `species` too, so a non-human module says which species it is rather than leaving a reader to infer it from
    the build. `species_name`, the binomial, is not written: the library states a taxon and no name, and a name
    invented here would be ours wearing the format's authority.
    """
    known = known_assemblies()
    if known is not None and build not in known:
        raise typer.BadParameter(f"{build!r}: the installed just-dna-format names no such assembly "
                                 f"({', '.join(sorted(known))})")
    target = _module_dir(root, name)
    spec_dir = target / "spec"
    spec_dir.mkdir(parents=True)
    spec = {
        "schema_version": "1.0",
        "module": {"name": name, "title": title, "report_title": title, "description": description, "version": "0.1.0"},
        "genome_build": build,
    }
    taxon = assembly_taxon(build)
    if taxon is not None and taxon != HUMAN_TAXON and spec_takes_species():
        spec["species"] = taxon
    (spec_dir / "module_spec.yaml").write_text(yaml.safe_dump(spec, sort_keys=False))
    _write_templates(target, title)
    from just_dna_curation.seed import empty_seed
    empty_seed(target)
    return target


def _get(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=120) as response:
        return response.read()


def _post_json(url: str, body: bytes) -> bytes:
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as response:
        return response.read()


def pull_module_folder(root: Path, namespace: str, name: str, version: str | None, registry: str) -> Path:
    """Download a published module's artifact and reverse it into modules/<name>/spec/."""
    target = _module_dir(root, name)
    base = f"{registry.rstrip('/')}/api/v1/modules/{namespace}/{name}"
    if version is None:
        version = json.loads(_get(base))["latest_version"]
    listing = json.loads(_get(f"{base}/versions/{version}/download"))
    manifest = json.loads(_get(f"{base}/versions/{version}/manifest"))
    extras = [manifest.get("readme"), manifest.get("logo")]
    with tempfile.TemporaryDirectory() as tmp:
        artifact = Path(tmp)
        for entry in listing["files"]:
            (artifact / entry["name"]).write_bytes(_get(f"{registry.rstrip('/')}{entry['url']}"))
        for extra in extras:
            file_name = extra.get("name") if isinstance(extra, dict) else extra
            if file_name:
                (artifact / file_name).write_bytes(_get(f"{base}/versions/{version}/files/{file_name}"))
        (artifact / "manifest.json").write_text(json.dumps(manifest))
        reverse_module(artifact, target / "spec")
    title = manifest.get("display", {}).get("title") or name
    _write_templates(target, title)
    seed_module(target)  # the pulled tables, frozen before any row: what `curate export` writes from
    write_pull_record(target, registry, namespace, name, version)  # where they came from, beside them (RM33)
    return target


@app.command("new-module")
def new_module(
    name: str,
    title: str = typer.Option(..., help="The module's display title."),
    description: str = typer.Option("", help="One line on what it reports."),
    build: str = typer.Option("GRCh38", help="The assembly its positions are read on; a module of another "
                                             "species carries its own (CanFam3.1, Felis_catus_9.0)."),
    root: Path = typer.Option(Path("."), help="The repository root."),
) -> None:
    """Create an empty module folder."""
    typer.echo(new_module_folder(root, name, title, description, build))


@app.command("pull")
def pull(
    module: str = typer.Argument(..., help="namespace/name"),
    version: str | None = typer.Option(None, help="Defaults to the latest version."),
    registry: str = typer.Option(DEFAULT_REGISTRY, help="The registry's base URL."),
    root: Path = typer.Option(Path("."), help="The repository root."),
) -> None:
    """Bring a published module in as its editable spec."""
    namespace, _, name = module.partition("/")
    if not name:
        raise typer.BadParameter("give the module as namespace/name")
    folder = pull_module_folder(root, namespace, name, version, registry)
    typer.echo(folder)
    typer.echo(f"{folder / 'seed' / 'PULL.json'}: records this pull. Its commit is empty until the pull is "
               f"committed, and `curate check seed {name}` reads the commit that added that file.")


@app.command("seed")
def seed(
    module: str = typer.Argument(..., help="The module's name."),
    root: Path = typer.Option(Path("."), help="The repository root."),
    add: bool = typer.Option(False, "--add", help="Add the spec tables the seed does not yet hold, leaving every "
                             "table it does hold untouched (a module that grows a kind of table it lacked)."),
) -> None:
    """Freeze the module's spec/variants.csv and spec/studies.csv (and a panel's diplotypes.csv, haplotypes.csv,
    allele_function.csv) into modules/<m>/seed/, once: the input
    `curate export` writes from. Exit 0 copied, 1 seed/ exists (nothing touched), 2 no module or no tables.

    With --add, the seed grows instead: every spec table the seed lacks is copied in and every table it already
    holds is left exactly as it is. Exit 0 added (the names), 2 no seed to add to, or nothing to add."""
    folder = root / "modules" / module
    if not folder.is_dir():
        typer.echo(f"no module folder: {folder}", err=True)
        raise typer.Exit(2)
    if add:
        try:
            added = add_to_seed(folder)
        except FileNotFoundError as e:
            typer.echo(str(e), err=True)
            raise typer.Exit(2) from e
        typer.echo(f"added to {folder / 'seed'}: {', '.join(added)}")
        return
    try:
        typer.echo(seed_module(folder))
    except SeedExists as e:
        typer.echo(str(e), err=True)
        raise typer.Exit(1) from e
    except FileNotFoundError as e:
        typer.echo(str(e), err=True)
        raise typer.Exit(2) from e


@app.command("export")
def export_cmd(
    module: str = typer.Argument(..., help="The module's name."),
    out: Path | None = typer.Option(None, "--out", help="Where to write; the module's spec/ by default, and "
                                    "quote_sources.csv beside it in the module folder (into --out when given)."),
    root: Path = typer.Option(Path("."), help="The repository root."),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="List each gap's details."),
) -> None:
    """The module's rows and its seed written as variants.csv and studies.csv (docs/FORMATS.md, the export).
    Exit 0 written, 1 refused (the rows fail their check, or the format refuses a line; nothing written), 2 an input
    missing (module, seed, vocabulary, a weight scale with no compute). Each exported quote is looked up in
    $CURATION_CACHE for quote_sources.csv; with no cache each line says no_cache, and the run says so."""
    env = os.environ.get("CURATION_CACHE", "")
    cache = Path(env) if env and Path(env).is_dir() else None
    try:
        result = export_module(root, module, cache)
    except InputMissing as e:
        typer.echo(f"input missing: {e}", err=True)
        raise typer.Exit(2) from e
    except Refused as e:
        for line in e.lines:
            typer.echo(f"refused: {line}")
        typer.echo("nothing written")
        raise typer.Exit(1) from e
    target = out if out is not None else root / "modules" / module / "spec"
    # --out moves the spec tables only. quote_sources.csv and heritability.csv are the module's own record of where
    # its quotes and its figures came from, read from the module folder by whoever checks our work, so they always
    # go there; a run that wrote them beside a scratch export left the module's copies stale while looking done
    # (the curator, 654535336). Both paths are printed below, so nothing about this is silent.
    sources_dir = root / "modules" / module
    write(result, target, sources_dir)
    c = result.counts
    typer.echo(f"{module}: rows kept {c['kept']}, re-tiered {c['re-tiered']}, dropped {c['dropped']}, "
               f"added (not in the seed) {c['added']}; seed variant lines unchanged {c['seed lines kept']}")
    if c["seed text fixes applied"]:
        typer.echo(f"seed text fixes applied {c['seed text fixes applied']} (vocab.yaml seed_text_fixes)")
    if c["seed values written"]:
        typer.echo(f"seed values written {c['seed values written']} (vocab.yaml seed_values); lines without an odds "
                   "ratio keep their words, counted below as a gap")
    if c["seed weights blanked"]:
        typer.echo(f"seed weights blanked {c['seed weights blanked']}: every scale of the vocabulary is compute: none, "
                   "so no seed line keeps a hand weight")
    if result.variants is not None:
        typer.echo(f"wrote {target / 'variants.csv'} ({c['variants.csv lines']} lines) and "
                   f"{target / 'studies.csv'} ({c['studies.csv lines']} lines), each line parsed by "
                   f"just-dna-format {format_version()}")
    if result.diplotypes is not None:
        typer.echo(f"wrote {target / 'diplotypes.csv'} ({c['diplotypes.csv lines']} lines, seed lines unchanged "
                   f"{c['seed diplotype lines kept']}), each line parsed by just-dna-format {format_version()}"
                   + "".join(f"; carried {target / t} unchanged" for t in sorted(result.carried)))
    if result.pharm_variants is not None:
        typer.echo(f"wrote {target / 'pharm_variants.csv'} ({c['pharm_variants.csv lines']} lines, seed lines unchanged "
                   f"{c['seed pharm-variant lines kept']}), each line parsed by just-dna-format {format_version()}")
    if result.pharm_empty:
        typer.echo(f"no pharm_variants.csv written: no line of it is in this release, and the compiler refuses the "
                   f"table with none; an older {target / 'pharm_variants.csv'} is removed")
    results = Counter(r["result"] for r in csv.DictReader(io.StringIO(result.quote_sources)))
    typer.echo(f"wrote {sources_dir / QUOTE_SOURCES}: " + (", ".join(f"{k} {n}" for k, n in sorted(results.items())) or "no quotes"))
    typer.echo(f"wrote {sources_dir / HERITABILITY}: {c['heritability lines written']} lines")
    if cache is None and results:
        typer.echo(f"CURATION_CACHE names no directory ({env!r}): no quote was looked up, each says no_cache")
    for reason, n, details in result.by_reason():
        shown = f": {', '.join(details)}" if details and (verbose or len(details) <= 3) else ""
        typer.echo(f"gap ({n}) {reason.value}{shown}")
    for ch in result.changes:
        typer.echo(f"weight changed {ch.rsid} {ch.genotype} ({ch.verdict}): seed {ch.seed or '(none)'} -> "
                   f"export {ch.new or '(none)'}")
    if not result.changes and (c["kept"] or c["re-tiered"]):
        typer.echo("weights: every curated genotype weighs what the seed gave it")


def _shown(path: Path, root: Path) -> str:
    try:
        return str(path.resolve().relative_to(root.resolve()))
    except ValueError:
        return str(path)


SAID_WHOLE = frozenset({Kind.NO_REFERENCE, Kind.CLAIM_UNREAD})  # an unknown whose reason is its detail


def _line(f: Finding, root: Path) -> str:
    return f"{f.kind.value:13} {f.module or '-':16} {_shown(f.path, root)}  {f.where}  {f.detail}".rstrip()


def _report(findings: list[Finding], verbose: bool, root: Path) -> None:
    """A line per failure and per input missing, in (module, file, kind) order; the unknowns by file with a count;
    warnings and computed values counted by kind, listed with -v; the passes only counted. Then the exit."""
    for f in findings:
        if f.kind in FAILING or f.kind in INPUT_MISSING or f.kind in SAID_WHOLE or (verbose and f.kind in WARNING | INFO):
            typer.echo(_line(f, root))
    unknown = Counter((f.module, _shown(f.path, root), f.kind.value) for f in findings
                      if f.kind in UNKNOWN and f.kind not in SAID_WHOLE)   # said above, each with its reason
    for (module, path, kind), n in sorted(unknown.items()):
        typer.echo(f"{kind:13} {module or '-':16} {path}  {n} " + ("record(s) not read" if kind == Kind.NO_RECORD.value else "quote(s) not checked"))
    if not verbose:
        for kind, n in sorted(Counter(f.kind.value for f in findings if f.kind in WARNING).items()):
            typer.echo(f"warning {kind}: {n} (-v lists them)")
    computed = Counter((f.where, f.detail) for f in findings if f.kind is Kind.COMPUTED)
    # a panel's placeable count is why `check rows` reads a panel at all (RM29), and a line that needs -v to be seen
    # is a line that will be missed on the day it matters: the module seat ran the check, read the summary as the
    # whole output and concluded the number was not there (653496266). So these print whether or not -v was asked.
    for (where, detail), _n in sorted(computed.items()):
        if where.endswith(" placeable") and not verbose:
            typer.echo(f"{'computed':13} {where}  {detail}")
    eur = {d: n for (w, d), n in computed.items() if w == "eur_only_evidence"}
    if eur:
        typer.echo("computed eur_only_evidence: " + ", ".join(f"{d} {n}" for d, n in sorted(eur.items())))
    also = sum(n for (w, d), n in computed.items() if w == "also_in" and d != "none")
    if eur:
        typer.echo(f"computed also_in: {also} row(s) held by another module too" + ("" if verbose else " (-v lists them)"))
    counts = summary(findings)
    code = exit_code(findings)
    if counts:
        typer.echo("  ".join(f"{k.value}: {n}" for k, n in sorted(counts.items(), key=lambda kv: kv[0].value)))
    if code == 4:
        typer.echo("not all checked: what is above is neither a pass nor a failure" if counts
                   else "nothing to check: no file was read, which is not a pass")
    raise typer.Exit(code)


def _run(fn, *args, **kwargs) -> list[Finding]:
    try:
        return fn(*args, **kwargs)
    except FileNotFoundError as e:
        typer.echo(str(e), err=True)
        raise typer.Exit(2) from e


def _cache() -> Path:
    """$CURATION_CACHE, refused when unset or not a directory: never a silent fallback to another place."""
    cache = os.environ.get("CURATION_CACHE", "")
    if not cache or not Path(cache).is_dir():
        typer.echo(f"CURATION_CACHE names no directory: {cache!r}", err=True)
        raise typer.Exit(2)
    return Path(cache)


@check_app.command("rows")
def rows_cmd(
    modules: list[str] = typer.Argument(None, help="Modules to check; every module with a vocabulary or a row when none."),
    root: Path = typer.Option(Path("."), help="The repository root."),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="List warnings and computed values too."),
) -> None:
    """Each row against docs/FORMATS.md, its module's vocab.yaml and the corpus; computes each row's
    eur_only_evidence and also_in."""
    _report(_run(check_rows, root, modules or None), verbose, root)


@check_app.command("reader")
def reader_cmd(
    modules: list[str] = typer.Argument(None, help="Modules to check; every module with a row when none."),
    root: Path = typer.Option(Path("."), help="The repository root."),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="List warnings and computed values too."),
) -> None:
    """The fields the report prints, read for a curator's words in a reader's place: a citation phrase in a
    studies column, method words where the figure's own words are printed, a unit saying "two copies" where the
    figure is per copy."""
    from just_dna_curation.reader import COVERAGE, reader_findings
    findings = _run(reader_findings, root, modules or None)
    typer.echo(COVERAGE)
    odd = [f for f in findings if f.kind is Kind.UNVERIFIED]
    if odd and not verbose:  # a warning is hidden without -v, and these are few and meant to be read
        typer.echo("words that stand nowhere else in this repository, so read each: a real word, or one cut by a sweep?")
        for f in odd:
            typer.echo(f"  {f.module}  {f.path.stem}  {f.detail}")
    _report(findings, verbose, root)


@check_app.command("claims")
def claims_cmd(
    modules: list[str] = typer.Argument(None, help="Modules to check; every module with a row when none."),
    root: Path = typer.Option(Path("."), help="The repository root."),
    csv_out: Path | None = typer.Option(None, "--csv", help="Write every failure and warning here, one line each."),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="List the warnings too."),
) -> None:
    """Each row against what its own sources say: its figure and letter against the quotes its effect cites, the
    frequency its text states against the module's gnomAD table and the 1000 Genomes records kept under $CURATION_CACHE
    (never fetched), its direction against the frozen seed's, its headline against its text. A frequency that fits only
    the other letter and a headline against its text fail (exit 1); the rest are warnings a person reads, and a row a
    rule cannot read is unknown (exit 4), counted by reason."""
    from just_dna_curation.claims import COVERAGE, Rule, Says, check_claims
    env = os.environ.get("CURATION_CACHE", "")
    cache = Path(env) if env and Path(env).is_dir() else None
    findings, tally = _run(check_claims, root, modules or None, cache)
    typer.echo(COVERAGE)
    if cache is None:
        typer.echo(f"CURATION_CACHE names no directory ({env!r}): no 1000 Genomes record was read")
    for rule in Rule:
        n = {says: sum(k for (_, r, s), k in tally.items() if r is rule and s is says) for says in Says}
        typer.echo(f"{rule.value:10} " + "  ".join(f"{says.value} {n[says]}" for says in Says))
    if csv_out is not None:
        listed = [f for f in findings if f.kind in (Kind.RULE, Kind.CLAIM)]
        with csv_out.open("w", encoding="utf-8", newline="") as fh:
            out = csv.writer(fh, lineterminator="\n")
            out.writerow(["module", "row", "strength", "rule", "where", "detail"])
            for f in listed:
                rule, _, detail = f.detail.partition(": ")
                out.writerow([f.module, f.path.stem, "failure" if f.kind is Kind.RULE else "warning", rule, f.where, detail])
        typer.echo(f"wrote {csv_out} ({len(listed)} line(s))")
    _report(findings, verbose, root)


@check_app.command("indels")
def indels_cmd(
    modules: list[str] = typer.Argument(None, help="Modules to check; every module with a row when none."),
    root: Path = typer.Option(Path("."), help="The repository root."),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="List warnings and computed values too."),
) -> None:
    """Each indel row against its own build's reference in canonical spelling: a row not written leftmost matches
    no file a variant caller ever produced, and fails by finding nothing. A human one is also held against how common
    it and its reverse are in Europeans (Ensembl, then gnomAD, kept under $CURATION_CACHE): a row naming the ordinary version as the
    changed one fails. Without $CURATION_CACHE that half is unknown (exit 4)."""
    from just_dna_curation.alleles import indel_findings
    cache = Path(os.environ["CURATION_CACHE"]) if os.environ.get("CURATION_CACHE") else None
    if cache is not None and not cache.is_dir():
        cache = None
    _report(_run(indel_findings, root, modules or None, cache, _get, _post_json), verbose, root)


@check_app.command("scores")
def scores_cmd(
    modules: list[str] = typer.Argument(None, help="Modules to check; every module with a pgs.csv when none."),
    root: Path = typer.Option(Path("."), help="The repository root."),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="List warnings and computed values too."),
) -> None:
    """Each polygenic score a module carries against just-prs's own grades: one excluded, graded Low, unknown to it,
    reading 100,000 variants or more, or tested on another trait than its own fails."""
    from just_dna_curation.scores import score_findings
    _report(_run(score_findings, root, modules or None), verbose, root)


@check_app.command("phenotypes")
def phenotypes_cmd(
    module: str = typer.Argument(..., help="The module to check; it needs a phenotypes.yaml."),
    root: Path = typer.Option(Path("."), help="The repository root."),
    jobs: int = typer.Option(None, help="Files read at once; every core this process may use when not given."),
) -> None:
    """A module's rows against what people who published their genome say about themselves (openSNP's dump, in the
    folder $CURATION_OPENSNP names). A finding, never a score. Exit 0 nothing contradicts the rows, 1 something does,
    2 an input is missing, 4 too few people to tell."""
    from just_dna_curation import phenotypes as ph
    folder = os.environ.get(ph.FOLDER, "")
    if not folder or not Path(folder).is_dir():
        typer.echo(f"{ph.FOLDER} names no directory: {folder!r}", err=True)
        raise typer.Exit(2)
    try:
        results = ph.check_module(root, module, Path(folder), jobs)
    except (FileNotFoundError, ph.BadRules) as e:
        typer.echo(str(e), err=True)
        raise typer.Exit(2) from e
    for r in results:
        typer.echo(f"== {module}, {r.trait}")
        for line in r.lines:
            typer.echo(f"  {line}")
        if r.against_rows:
            typer.echo(f"  rows these people contradict one by one: {', '.join(r.against_rows)}")
        typer.echo(f"  {ph.SAYS[r.verdict]}")
    raise typer.Exit(ph.exit_code(results))


@check_app.command("seed")
def seed_cmd(
    modules: list[str] = typer.Argument(None, help="Modules to check; every module with a seed when none."),
    root: Path = typer.Option(Path("."), help="The repository root."),
    csv_out: Path | None = typer.Option(None, "--csv", help="Write every differing cell here, values whole."),
) -> None:
    """Each module's frozen seed against the pull it came from, naming every differing cell rather than counting
    them: a cell the module declares as ours (seed/DECLARED.csv) with its reason, one nothing declares as unknown,
    and a module with no pull record (seed/PULL.json) as unknown too. Nothing here is a failure: a difference is
    evidence, and whose words a cell holds is what the listing is for."""
    from just_dna_curation.seed_check import check_seed, read_declarations, write_cells
    findings, cells = _run(check_seed, root, modules or None)
    for f in ordered(findings):  # every cell, never a count: aggregating is the fault this check exists to find
        typer.echo(_line(f, root))
    if csv_out is not None:
        declarations = {m: read_declarations(root / "modules" / m / "seed")[0] for m in {m for m, _ in cells}}
        write_cells(csv_out, cells, declarations)
        typer.echo(f"wrote {csv_out} ({len(cells)} differing cell(s))")
    counts = summary(findings)
    if counts:
        typer.echo("  ".join(f"{k.value}: {n}" for k, n in sorted(counts.items(), key=lambda kv: kv[0].value)))
    code = exit_code(findings)
    if code == 4:
        typer.echo("not all checked: a cell nothing declares is unknown, neither ours nor the panel's")
    raise typer.Exit(code)


@check_app.command("quotes")
def quotes_cmd(
    module: str | None = typer.Option(None, "--module", help="Only the notes this module's rows cite."),
    root: Path = typer.Option(Path("."), help="The repository root."),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="List warnings too."),
    quiet: bool = typer.Option(False, "--quiet", "-q", help="No progress line per note on stderr."),
) -> None:
    """Each note's quotes found verbatim in $CURATION_CACHE/<key>.txt (and <key>.supp-*.txt for a supplement)."""
    cache = _cache()
    keys, early = None, []
    if module is not None:
        keys, early = _run(cited_notes, root, module)
    progress = None if quiet else (lambda done, total, k: typer.echo(f"[{done}/{total}] {k}", err=True))
    found = _run(check_quotes, root / "corpus", cache, keys, module or "", progress)
    _report(sorted(early + found, key=Finding.sort_key), verbose, root)


@check_app.command("alleles")
def alleles_cmd(
    modules: list[str] = typer.Argument(None, help="Modules to check; every module with a vocabulary or a row when none."),
    root: Path = typer.Option(Path("."), help="The repository root."),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="List warnings too."),
    seed: bool = typer.Option(False, "--seed", help="Also the frozen seed's variants that no row replaces."),
) -> None:
    """Each row's alleles against the variant's GRCh38 record and its 1000 Genomes European frequencies (Ensembl, kept
    under $CURATION_CACHE/ensembl/): an allele not in the record, an effect allele printed on the reverse strand, an A/T or
    C/G pair at 0.4 to 0.6 without strand_unconfirmed. A record that cannot be read is unknown (exit 4), never a pass."""
    from .alleles import check_alleles
    _report(sorted(_run(check_alleles, root, modules or None, _cache(), _get, _post_json, seed), key=Finding.sort_key), verbose, root)


@app.command("index")
def index_cmd(
    check: bool = typer.Option(False, "--check", help="Write nothing; exit 1 when the committed index is stale."),
    root: Path = typer.Option(Path("."), help="The repository root."),
) -> None:
    """The joint index of every module's variants and every cited article, index/variants.csv and index/studies.csv."""
    from just_dna_curation import index
    if check:
        stale = index.stale(root)
        for name in stale:
            typer.echo(f"stale: {index.INDEX_DIR}/{name} (run curate index)")
        raise typer.Exit(1 if stale else 0)
    for path in index.write(root):
        typer.echo(f"wrote {path}")


@app.command("fetch")
def fetch_cmd(
    pmids: list[str] = typer.Argument(..., help="PMIDs, or preprints' Europe PMC ids (PPR...), to fetch"),
    supplement: bool = typer.Option(False, "--supplement",
                                    help="Also fetch the supplementary files: Europe PMC's archive, else PMC's "
                                         "open-data store, else the publisher's own, for this one article."),
) -> None:
    """Fetch articles into $CURATION_CACHE: Europe PMC's open full text where there is one, else the abstract, with
    a <key>.source.json sidecar. Exit 0 all fetched as full text, 1 one has no record, no text, was refused or
    answered malformed, 3 the service did not answer (retry), 4 everything asked for arrived but at least one came
    as the abstract alone: the article is cached and what it says beyond its abstract is unknown.

    Every line says what Europe PMC holds by way of supplementary files, which is a different question from
    whether the article has any: `not_in_europepmc` means Europe PMC holds none, and the publisher of a paywalled
    paper commonly serves its supplement openly all the same (RM40).

    With --supplement, an article Europe PMC will not serve one for is asked of PMC's open-data store, which holds
    the files of an open-access article one by one, and then of its publisher: Crossref gives the
    publisher's own identifier for the article and its host is asked for the files numbered under it, this one
    article's and no other's. A name there says which of the article's files it is, never which table it holds."""
    cache = _cache()
    results = [fetch(int(p) if p.isdigit() else p, cache, supplement=supplement) for p in pmids]
    for r in results:
        typer.echo(f"{r.outcome.value:12} {r.key}  {r.source.value if r.source else ''}  "
                   f"supplement:{r.supplement.value}  {r.title or r.detail}".rstrip())
        if r.kept:
            typer.echo(f"             only the abstract could be fetched; {r.kept}")
        for name in r.supplement_files:
            # which supplementary table a file holds is what the file says, never what the route says: the
            # publisher's host names its files by number, and the number is not a title (RM40)
            whose = {"publisher": "the publisher's file", "pmc-open-data": "from PMC's open-data store:"}
            typer.echo(f"             {cache / (r.key + '.suppl-' + name)}  {whose[r.supplement_from]} {name}"
                       if r.supplement_from in whose else
                       f"             {cache / (r.key + '.supplement.zip')} holds {name}")
        if r.open_data_detail:
            typer.echo(f"             PMC's open-data store: {r.open_data_detail}")
        if r.supplement_detail:
            typer.echo(f"             the publisher's own route found none: {r.supplement_detail}")
        # a reading that stops at the abstract stops with the next step in front of it, not with a dead end: the
        # publisher commonly serves a supplement its paywall does not cover, and that is the ladder's next rung.
        # The DOI is the article's own identifier, never a path guessed from it (RM40)
        if r.source is Source.ABSTRACT and r.supplement is not Supplement.IN_HAND and r.doi:
            typer.echo(f"             next, for what the abstract does not say: https://doi.org/{r.doi} — the "
                       f"publisher's own page, through the browser step, where a supplement may be served openly")
        if r.supplement is Supplement.HELD:
            # with the flag already given, "run it with the flag" is the one thing this line must not say: the
            # store was asked and would not serve, which is a different answer and sends the reader to the ladder
            typer.echo(f"             Europe PMC holds supplementary files for {r.key} and would not serve them"
                       if supplement else
                       f"             Europe PMC holds supplementary files for {r.key}: fetch --supplement brings them")
        if r.supplement is Supplement.UNREACHABLE:
            typer.echo(f"             the supplementary files for {r.key} did not all arrive: run it again")
    if any(r.outcome is Outcome.UNREACHABLE or r.supplement is Supplement.UNREACHABLE for r in results):
        raise typer.Exit(3)
    if not all(results):
        raise typer.Exit(1)
    # An abstract is not the full text that was asked for. It used to exit 0, so a caller read success and had to
    # open the sidecar to find out it held two thousand characters; three agents hit that in one morning chasing
    # coefficient tables (2026-12-23). The text is cached either way, and 4 is this repository's "not all of it".
    if any(r.source is Source.ABSTRACT for r in results):
        raise typer.Exit(4)


@app.command("validate")
def validate_cmd(
    modules: list[str] = typer.Argument(..., help="Modules whose rows to hold against the GWAS Catalog."),
    root: Path = typer.Option(Path("."), help="The repository root."),
    refresh: bool = typer.Option(False, "--refresh", help="Read the Catalog again instead of the cached copy."),
) -> None:
    """Each row's anchor effect against the GWAS Catalog (EBI's curators, a source that filled none of our values):
    the same variant listed for the same paper, its allele, direction and p-value; writes modules/<name>/validation.csv.
    A variant the Catalog does not list is unknown, not wrong. Exit 0, 1 when a direction disagrees, 3 when the
    Catalog was unreachable for a paper (retry)."""
    from just_dna_curation.fetch import _get
    from just_dna_curation.validate import Status, summary, validate_module, write_rows

    cache = _cache()
    failed = unreachable = False
    for module in modules:
        result = _run(validate_module, root, module, cache, lambda url: _get(url, 60.0), refresh)
        write_rows(result, root / "modules" / module / "validation.csv")
        for line in summary(result):
            typer.echo(line)
        failed |= result.counts()[Status.DIRECTION_DIFFERS] > 0
        unreachable |= bool(result.unreachable)
    if unreachable:
        raise typer.Exit(3)
    if failed:
        raise typer.Exit(1)


@app.command("headlines")
def headlines_cmd(
    module: str = typer.Argument(..., help="The module whose written headlines to compare with the generated ones."),
    root: Path = typer.Option(Path("."), help="The repository root."),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="List every headline that differs."),
) -> None:
    """Each genotype's written `phenotype` against the headline the export would write from the row's fields and the
    vocabulary's `headline` map (docs/FORMATS.md): the same (the written one can go), different (an override, or a
    stale text), or none generated (the row must keep its own). Reads only; changes nothing."""
    from just_dna_curation.check import genotype_headline, load_vocab, _load_row

    folder = root / "modules" / module
    vocab, _ = load_vocab(folder / "vocab.yaml", module)
    if vocab is None or not vocab.headline:
        typer.echo(f"{module}: vocab.yaml has no usable headline map", err=True)
        raise typer.Exit(2)
    counts: Counter = Counter()
    for path in sorted((folder / "rows").glob("*.yaml")):
        row = _load_row(path)
        if not isinstance(row, dict):
            continue
        for g in row.get("genotypes") or []:
            written, made = g.get("phenotype"), genotype_headline(row, g, vocab)
            kind = "none generated" if made is None else "same" if written == made else "not written" if not written else "different"
            counts[kind] += 1
            if verbose and kind == "different":
                typer.echo(f"{path.stem} {g.get('genotype')}: written {written!r}, generated {made!r}")
    typer.echo(f"{module}: " + ", ".join(f"{k} {counts[k]}" for k in ("same", "different", "none generated", "not written")))
