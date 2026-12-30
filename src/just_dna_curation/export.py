"""RM3: a module's curated rows and its frozen seed projected onto its `spec/variants.csv` and `spec/studies.csv`.
docs/FORMATS.md ("The export") is its prose. Ported in spirit from longevity-loci's `loci export` (read, never
imported), with one change of shape: here the rows replace part of a seed that keeps the rest, so the seed's header,
column order, line order and CSV dialect are kept, and an export with no rows gives the seed back byte for byte.

The export reads `seed/`, `rows/`, `vocab.yaml` and `corpus/`, never the tables it writes. It refuses a module whose
`curate check rows` fails; every line it writes is parsed by the installed just-dna-format's own `VariantRow` / `StudyRow`
through the compiler's own CSV loader before anything is written. What the format has no place for is reported by
reason with a count (`Gap`), never dropped silently; what curation changed in a weight is reported per genotype."""

from __future__ import annotations

import csv
import io
import math
import re
import tempfile
from collections import Counter, defaultdict
from importlib.metadata import PackageNotFoundError, version as _package_version
from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path

import yaml
from just_dna_compiler.compiler.load import load_csv_rows
from just_dna_format.pgx import DiplotypeRow, PharmVariantRow
from just_dna_format.spec import StudyRow, VariantRow

from just_dna_curation.check import (
    FAILING, INPUT_MISSING, Kind, Note, Vocab, _front_matter, check_quotes, genotype_headline, check_scales, _load_row, _number, _row_scale,
    check_rows, load_corpus, rows_and_notes, text_of, load_vocab, NO_ESTIMATE, NOT_APPLICABLE, NOT_FOUND,
)
from just_dna_curation.seed import PANEL_TABLES, PHARM_TABLE, SEED_TABLES, authored_headers

# The variants' curator cell on a curated line: this repository's curator seat, which wrote the row. A study's own
# `curator` (who located its quote) goes on its studies.csv line.
CURATOR = "just-dna-curation curator seat"
COMPUTES = ("neg_log_or", "neg_beta", "beta_over")
FLAG_SEP = "|"  # the seed's: tier:A|also_in:lipidmetabolism
def format_version() -> str:
    """The just-dna-format actually installed, for anything a person reads.

    Never a literal. The refusal text named 0.11 while the environment ran 0.12.1, and it cost a seat
    minutes on the day it was chasing a toolchain question (the module seat, 2026-12-22)."""
    try:
        return _package_version("just-dna-format")
    except PackageNotFoundError:  # not installed: say so rather than naming a version we guessed
        return "an unknown version"


MULTI_SEP = ";"  # a list cell (ancestry), which 0.11 splits on , ; or |
LINE_END = "\r\n"  # the seed's dialect: csv's minimal quoting, CRLF
QUOTE_SOURCES = "quote_sources.csv"
QUOTE_SOURCE_COLUMNS = ("rsid", "pmid", "note", "quote", "depth", "result", "file")
# result: where `curate check quotes` stands on the quote. located (file names the cached file it is in), not_found,
# no_text and shallow_text (unknown: the file it was read in is not cached, or only its abstract is), no_cache (the
# export ran without $CURATION_CACHE: unknown), quote_absent (the study cites no quote).
HERITABILITY = "heritability.csv"
# `bound` is empty for an estimate, `at_most` or `at_least` where the study states a limit: a ceiling drawn as
# a measurement is a different claim from the one the paper made (the curator, 654664334)
HERITABILITY_COLUMNS = ("category", "kind", "low", "high", "bound", "status", "short", "groups", "pmid", "note")
# short: the few words a reader meets beside the bar, written for a reader; note stays the curator's record of where
# the figure came from, for whoever checks our work. The two are never the same text (D41, the curator 654535336).
# kind: twin_or_family (everything inherited), common_variants (the share of the differences between people these
# spots explain), or share_of_heritable (the share of what is inherited that they explain, a different denominator).
# The three measure different things and a chart that puts them on one axis says something none of the estimates
# says; share_of_heritable exists because a figure of that third shape was written as common_variants for want of a
# value, and only its prose note said otherwise (D41). one_region is the share of the differences between people
# that one named stretch of the genome explains: the same denominator as a twin figure, a smaller numerator (D42).
HERITABILITY_KIND = {"twin": "twin_or_family", "family": "twin_or_family", "snp": "common_variants",
                     "of_heritable": "share_of_heritable", "region": "one_region"}
HERITABILITY_SEP = "|"  # a list cell: the groups a line covers, the pmids that state it
# the two absences the README wording rule already separates, as a status a report can branch on
NOT_FOUND_STATUS, NOT_APPLICABLE_STATUS = "not_yet_found", "not_applicable"
# the chromosome is whatever the species calls it (a cat's run A1 to F2); `check rows` holds a human module to human names
POSITION = re.compile(r"^(?:chr)?(?P<chrom>[A-Za-z0-9]+)-(?P<start>[1-9]\d*)-(?P<ref>[ACGTN]+)-(?P<alt>[ACGTN]+)$")


UNIT_CITE = re.compile(r"(?:pmid|doi|db)-[^#\s,;()]+#q\d+")


def _reader_cell(value: object) -> object:
    """A study column a reader meets, with the cites the curator keeps in it taken out.

    The report prints `population` and `statistical_test` in the studies table, and both carried cite markers
    straight through to the reader: 1,310 such cells across the modules, measured 2026-12-24 by
    `curate check reader`. This is the rule `unit_without_cites` already applies to the unit, for the same reason
    and with the same safety — the study line carries its own `pmid`, `doi` and `provenance_quote`, so nothing
    about where the claim came from is lost by taking the marker out of a sentence a reader reads.
    """
    return unit_without_cites(value) if isinstance(value, str) and value else value


def unit_without_cites(unit: str) -> str:
    """An effect_unit with the cites a row keeps beside it taken out: a parenthesis holding only cites goes whole, a
    cite inside other words goes alone; the report prints the unit to the reader, and the study line carries its own
    note and quote."""
    if not UNIT_CITE.search(unit):
        return unit
    out = re.sub(r"\s*\((?:\s*(?:pmid|doi|db)-[^#\s,;()]+#q\d+\s*[,;]?)+\)", "", unit)
    out = re.sub(r"[,;]?\s*" + UNIT_CITE.pattern, "", out)
    return re.sub(r"\s{2,}", " ", out).strip(" ,;")


class Gap(StrEnum):
    """What the export could not write as the row holds it, by reason; counted, never a failure."""

    NOT_RELEASED = "seed line of a drug, or of a gene no released drug uses, that vocab.yaml release_drugs leaves out"
    WAITING = "curated row of a drug that vocab.yaml waiting_drugs holds for a later release"
    PANEL_FILL = "cell the panel left empty, filled from panel_additions/fills/ and checked by the enricher after"
    FILL_NOT_RELEASED = "fill line of a gene no released drug uses: kept in panel_additions/fills/, written nowhere in this release"
    PANEL_ADDITION = "line appended from panel_additions/: a definition the pulled panel never carried"
    PHENOTYPE_TEXT = "drug-less seed line given the reader's words for its phenotype from vocab.yaml (the panel's own text stays in conclusion)"

    STUDY_CI = "study ci: no 0.11 column (the interval stays in the row)"
    STUDY_ROLE = "study role: no 0.11 column (anchor, replication, null, other stay in the row)"
    STUDY_INDEPENDENT = "study independent_of_anchor: no 0.11 column"
    QUOTE_ABSENT = "study quote_absent: provenance_quote left empty"
    EFFECT_UNIT = "effect.effect_unit: no variants.csv column (each study's own effect_unit is written)"
    EFFECT_MODEL = "effect.effect_model: no 0.11 column"
    ORIENTED_FROM = "effect.oriented_from: no 0.11 column"
    EFFECT_DIRECTION = "effect.direction: carried by effect_allele; direction per genotype is its state (the seed's convention)"
    CLINVAR = "clinvar entry: no 0.11 column for accession, classification, stars, snapshot"
    NEGATIVE_TEXT = "negatives entry without text: not written"
    NO_PRIORITY = "priority empty: the vocabulary names none for this tier and the seed has no single one"
    NO_ALLELE = "effect allele in no genotype of the row: every computed weight is 0"
    SEED_DIRECTION = "seed lines whose direction is not their state (the export writes the state)"
    SEED_ALLELE = "seed genotype with an allele that is neither the record's ref nor an alt (spec/resolution.csv): no genome matches it"
    TEXT_FIX_UNUSED = "seed text fix that matched no kept seed line (vocab.yaml seed_text_fixes)"
    SEED_VALUES_NONE = "kept seed line without an odds ratio and its allele, its words kept (vocab.yaml seed_values)"
    TEXT_FIX_RSID_UNUSED = "scoped seed text fix that changed no kept seed line of a listed rsid (curated, not in the seed, or its text lacks `from`)"
    ALLELES_UNCHECKED = "genotype alleles unchecked: the rsid is not in spec/resolution.csv (or the file is missing)"
    ALSO_IN_SEED = "also_in kept from the seed for a module outside this repository"
    UNIT_FROM_VOCAB = "study line without effect_unit: its paper's unit for its measure from vocab.yaml study_units written on it"
    UNIT_CITE_STRIPPED = "effect_unit naming its cites: the cites left in the row, the unit written without them (the report prints it)"
    ANCESTRY_FROM_VOCAB = "study line without ancestry: its paper's codes for that population from vocab.yaml study_ancestry written on it"
    UNIT_CARRIED = "anchor study without effect_unit: the row's effect_unit written on it (same allele, same effect size)"
    COLUMN_ADDED = "column the seed's header lacks, added at its end because a row writes it"
    HERITABILITY_NO_VOCAB = "no heritability table: the module has no row and no vocabulary to read one from"
    HERITABILITY_WHY = "report section with no heritability figure whose vocabulary reason says neither 'not yet found' nor 'not applicable': written as unknown"


@dataclass
class WeightChange:
    rsid: str
    verdict: str
    genotype: str
    seed: str  # "" where the seed has no line for the genotype
    new: str  # "" where the row has no genotype the seed has


@dataclass
class Export:
    module: str
    variants: str | None = ""  # None: a panel module with no variant tables, so none is written
    studies: str | None = ""
    diplotypes: str | None = None  # None: the module has no diplotypes.csv
    pharm_variants: str | None = None  # None: the module has no pharm_variants.csv, or this release leaves it no line
    pharm_empty: bool = False  # the seed has the table and no line of it is released: no file, and an older one removed
    carried: dict[str, bytes] = field(default_factory=dict)  # haplotypes.csv, allele_function.csv: the seed's, unchanged
    quote_sources: str = ""
    heritability: str = ""
    counts: Counter[str] = field(default_factory=Counter)
    gaps: Counter[tuple[Gap, str]] = field(default_factory=Counter)
    changes: list[WeightChange] = field(default_factory=list)

    def gap(self, reason: Gap, detail: str = "") -> None:
        self.gaps[(reason, detail)] += 1

    def by_reason(self) -> list[tuple[Gap, int, list[str]]]:
        """Each reason once, with its count and its details sorted."""
        totals: Counter[Gap] = Counter()
        details: dict[Gap, set[str]] = defaultdict(set)
        for (reason, detail), n in self.gaps.items():
            totals[reason] += n
            if detail:
                details[reason].add(detail)
        order = list(Gap)
        return [(r, totals[r], sorted(details[r])) for r in sorted(totals, key=order.index)]


class InputMissing(Exception):
    """Exit 2: the module, its seed, or a vocabulary its rows need is not there, or a scale cannot be computed."""


class Refused(Exception):
    """Exit 1: the rows fail their check, or a line the format refuses; nothing written."""

    def __init__(self, lines: list[str]) -> None:
        super().__init__("; ".join(lines))
        self.lines = lines


def cell(v: object) -> str:
    """One CSV cell as the seed writes it: empty for None, an integral float without `.0`, -0 as 0."""
    if v is None:
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, float):
        if v == 0:
            return "0"
        return str(int(v)) if v.is_integer() and abs(v) < 1e15 else repr(v)
    if isinstance(v, (list, tuple)):
        return MULTI_SEP.join(cell(x) for x in v)
    return str(v)


def rsid_key(rsid: str) -> tuple[int, str]:
    return (int(rsid[2:]) if rsid.startswith("rs") and rsid[2:].isdigit() else -1, rsid)


def read_table(path: Path) -> tuple[list[str], list[list[str]]]:
    with open(path, encoding="utf-8", newline="") as f:
        lines = list(csv.reader(f))
    if not lines:
        raise InputMissing(f"{path} is empty: no header")
    return lines[0], lines[1:]


def render(header: list[str], lines: list[list[str]]) -> str:
    buf = io.StringIO(newline="")
    w = csv.writer(buf, lineterminator=LINE_END)
    w.writerow(header)
    w.writerows(lines)
    return buf.getvalue()


def _tokens(flags: str) -> list[str]:
    return [t for t in flags.split(FLAG_SEP) if t]


def _tier(flags: str) -> str | None:
    return next((t[5:] for t in _tokens(flags) if t.startswith("tier:")), None)


# ---------------------------------------------------------------------------------------------------------------
# Weights

def per_copy(scale: dict, size: float, measure: str) -> float:
    """The weight of one copy of the effect allele by the scale's `compute`; ValueError when the effect's measure is
    not the one the compute reads."""
    c = scale["compute"]
    if c == "neg_log_or":
        if measure not in ("OR", "HR"):
            raise ValueError(f"neg_log_or reads an OR or HR, not a {measure}")
        return -math.log(size)
    if measure != "beta":
        raise ValueError(f"{c if isinstance(c, str) else 'beta_over'} reads a beta, not an {measure}")
    if c == "neg_beta":
        return -size
    return size / _number(c["beta_over"])


def genotype_weight(scale: dict, w: float, copies: int) -> float:
    value = copies * w
    cap = scale.get("cap")
    if cap is not None:
        value = min(max(value, _number(cap[0])), _number(cap[1]))
    if scale.get("rounding") is not None:
        value = round(value, scale["rounding"])
    return value


# ---------------------------------------------------------------------------------------------------------------
# The seed's conventions

def priority_convention(seed_lines: list[dict[str, str]]) -> dict[str, set[str]]:
    """Each tier the seed writes, with the priorities its lines carry: one is a convention, several are not."""
    seen: dict[str, set[str]] = defaultdict(set)
    for line in seed_lines:
        tier = _tier(line.get("flags", ""))
        if tier is not None:
            seen[tier].add(line.get("priority", ""))
    return seen


def holders(root: Path, module: str, texts: dict[Path, str] | None = None) -> tuple[dict[str, set[str]], set[str]]:
    """For each rsid, the other modules of this repository that hold it (in their seed and not dropped by a row, or
    in a row not dropped); and the names of this repository's modules."""
    held: dict[str, set[str]] = defaultdict(set)
    names = set()
    for d in sorted(p for p in (root / "modules").iterdir() if p.is_dir()):
        names.add(d.name)
        if d.name == module:
            continue
        rsids: set[str] = set()
        if (d / "seed" / "variants.csv").is_file():
            header, lines = read_table(d / "seed" / "variants.csv")
            if "rsid" in header:
                i = header.index("rsid")
                rsids = {x[i] for x in lines if len(x) > i and x[i]}
        for path in sorted((d / "rows").glob("*.yaml")):
            row = _load_row(path, texts)
            if isinstance(row, dict) and isinstance(row.get("rsid"), str):
                (rsids.discard if row.get("verdict") == "dropped" else rsids.add)(row["rsid"])
        for r in rsids:
            held[r].add(d.name)
    return held, names


# ---------------------------------------------------------------------------------------------------------------
# A row's lines

@dataclass
class _Context:
    module: str
    vocab: Vocab
    groups: dict[str, dict]  # group name -> its method and category, from vocab.yaml
    trait_ids: dict[str | None, str | None]  # trait name (None for a one-trait module) -> its id
    notes: dict[str, Note]
    heads: dict[str, dict]
    priorities: dict[str, set[str]]
    held: dict[str, set[str]]
    names: set[str]
    out: Export


def _also_in(rsid: str, seed_flags: list[str], ctx: _Context) -> list[str]:
    """This repository's modules that hold the rsid now, and the seed's also_in tokens for modules outside it (their
    rows are not here to ask), sorted."""
    mods = set(ctx.held.get(rsid, set()))
    for flags in seed_flags:
        for t in _tokens(flags):
            if t.startswith("also_in:") and (m := t[8:]) not in ctx.names and m not in mods:
                mods.add(m)
                ctx.out.gap(Gap.ALSO_IN_SEED, m)
    return [f"also_in:{m}" for m in sorted(mods)]


def _anchor(row: dict, trait: str | None) -> dict | None:
    return next((s for s in row.get("studies") or [] if s.get("role") == "anchor" and s.get("trait") == trait), None)


# what a genotype may state of itself beyond its result: whether a reader can act on it, and the step to take.
# just-dna-lite's list of results to confirm with a doctor reads both from the variant line.
OWN_COLUMNS = ("actionability", "conclusion_concise")


def grow_header(header: list[str], seed: list[list[str]], rows: dict, out) -> None:
    """A column of OWN_COLUMNS that a kept row writes and the seed's header lacks, added at the header's end with an
    empty cell on every seed line, and counted. The seed's own columns keep their order; a module whose rows write
    neither is exported byte for byte as before."""
    for column in OWN_COLUMNS:
        if column in header:
            continue
        if any(isinstance(g, dict) and g.get(column) is not None
               for _, row in rows.values() if row.get("verdict") != "dropped"
               for g in row.get("genotypes") or []):
            header.append(column)
            for line in seed:
                line.append("")
            out.gap(Gap.COLUMN_ADDED, f"variants.csv {column}")


def variant_lines(row: dict, path: Path, seed_for: list[dict[str, str]], ctx: _Context) -> list[dict[str, str]]:
    """The row's genotypes as variants.csv lines (column -> cell), sorted by genotype."""
    out, vocab = ctx.out, ctx.vocab
    rsid = row.get("rsid") or ""
    locus = {k: (seed_for[0].get(k, "") if seed_for else "") for k in ("chrom", "start", "ref", "alts")}
    if not rsid and (m := POSITION.match(path.stem)):
        locus = {"chrom": m["chrom"], "start": m["start"], "ref": m["ref"], "alts": m["alt"]}
    tier = row["tier"]["value"]
    group = ctx.groups[row["group"]]
    trait = row.get("trait")
    scale_name = _row_scale(row, vocab)
    scale = vocab.scales[scale_name]
    effect = row.get("effect") or {}
    neutral = tier in vocab.neutral_tiers
    legacy = vocab.legacy(scale_name)
    unweighted = vocab.unweighted(scale_name)
    w = None
    allele = effect.get("effect_allele")
    if not (neutral or legacy or unweighted):
        try:
            w = per_copy(scale, float(effect["effect_size"]), effect["effect_measure"])
        except ValueError as e:
            raise Refused([f"{ctx.module} {rsid or path.stem}: weight scale {scale_name}: {e}"]) from e
        if not any(allele in g["genotype"].split("/") for g in row["genotypes"]):
            out.gap(Gap.NO_ALLELE, rsid)
    for key, reason in (("effect_unit", Gap.EFFECT_UNIT), ("effect_model", Gap.EFFECT_MODEL),
                        ("oriented_from", Gap.ORIENTED_FROM), ("direction", Gap.EFFECT_DIRECTION)):
        if effect.get(key) is not None:
            out.gap(reason, "" if key in ("effect_unit", "oriented_from") else str(effect[key]))
    if row.get("clinvar") is not None:
        out.gap(Gap.CLINVAR)
    negatives = []
    raw_neg = row.get("negatives")
    for n in raw_neg if isinstance(raw_neg, list) else [raw_neg] if raw_neg else []:
        text = n.get("text") if isinstance(n, dict) else None
        if isinstance(text, str) and text.strip():
            negatives.append(" ".join(text.split()))
        else:
            out.gap(Gap.NEGATIVE_TEXT, rsid)
    priorities = ctx.priorities.get(tier, set())
    # the vocabulary's tier priority first; else the one priority the seed's lines of that tier carry
    priority = ctx.vocab.priorities.get(tier) or (next(iter(priorities)) if len(priorities) == 1 else "")
    if not priority:
        out.gap(Gap.NO_PRIORITY, f"tier {tier}: " + (", ".join(sorted(priorities)) if priorities else "none in the seed"))
    flags = [f"tier:{tier}"]
    for f in row.get("flags") or []:
        token = (f.get("token") if isinstance(f, dict) else f).strip()
        if token not in flags:
            flags.append(token)
    flags += [t for t in _also_in(rsid, [s.get("flags", "") for s in seed_for], ctx) if t not in flags]
    anchor = _anchor(row, trait)
    shared = {
        "rsid": rsid, **locus, "negatives": " ".join(negatives) or None, "priority": priority,
        "gene": row["gene"], "category": group.get("category") or None, "curator": CURATOR,
        "method": group.get("method") or None,
        "stat_significance": (anchor or {}).get("stat_significance") or "unknown",
        "effect_size": _number(effect.get("effect_size")), "effect_measure": effect.get("effect_measure"),
        "effect_allele": allele, "flags": FLAG_SEP.join(flags), "trait_efo_id": ctx.trait_ids[trait],
    }
    lines = []
    for g in row["genotypes"]:
        if unweighted:
            weight: float | None = None
        elif neutral:
            weight = 0.0
        elif legacy:
            weight = float(_number(g["weight"]))
        else:
            weight = genotype_weight(scale, w, g["genotype"].split("/").count(allele))
        values = {**shared, "genotype": g["genotype"], "weight": weight, "state": g["state"],
                  "direction": g["state"], "phenotype": g.get("phenotype") or genotype_headline(row, g, ctx.vocab), "conclusion": " ".join(str(g["conclusion"]).split())}
        own = [t for t in (str(f.get("token") if isinstance(f, dict) else f).strip() for f in g.get("flags") or [])
               if t not in flags]
        if own:  # this genotype's own, after the row's: one copy a warning for males only, two copies for every dog
            values["flags"] = FLAG_SEP.join([*flags, *dict.fromkeys(own)])
        for key in OWN_COLUMNS:  # written only where the genotype states it; the format's own list checks the first
            if g.get(key) is not None:
                values[key] = " ".join(str(g[key]).split())
        if "effect_size" in g:  # this genotype's own figure in place of the row's (check.own_figure_problems)
            values["effect_size"] = _number(g["effect_size"])
        elif g.get("phenotype") and NO_ESTIMATE.search(str(g["phenotype"])):
            # the headline says no study measured this genotype (two copies of a rare version): the row's figure is
            # another genotype's, and a line carrying it would print it beside "not studied" (the curator, 2026-12-25)
            values["effect_size"] = None
        lines.append({k: cell(v) for k, v in values.items()})
    return sorted(lines, key=lambda x: x["genotype"])


def _study_unit(row: dict, s: dict, out) -> str | None:
    """The study's own effect_unit; an anchor study with none gets the row's, when the row's effect is that study's
    estimate (the same effect allele and effect size), so a reader of studies.csv learns the unit and the per-copy model
    (the module seat, 2026-12-14: skin's 165 study lines carried no unit). Counted, never silent."""
    if s.get("effect_unit") is not None:
        return s["effect_unit"]
    effect = row.get("effect") if isinstance(row.get("effect"), dict) else {}
    unit = effect.get("effect_unit")
    if (unit is None or s.get("role") != "anchor" or s.get("effect_allele") != effect.get("effect_allele")
            or _number(s.get("effect_size")) is None or _number(s.get("effect_size")) != _number(effect.get("effect_size"))):
        return None
    out.gap(Gap.UNIT_CARRIED, row.get("rsid") or "")
    return unit


# a multiple of the odds or a figure in a headline, said to be for each copy: "(0.91× odds/copy)"
PER_COPY_FIGURE = re.compile(r"\d[^()]*(?:/copy\b|\bper copy\b|\beach copy\b)", re.I)
PER_COPY_UNIT = re.compile(r"\bper[ -](?:copy|allele|additional|\w+ allele)|\badditive\b", re.I)


def per_copy_without_a_unit(v_header: list[str], v_lines: list[list[str]], s_header: list[str],
                            s_lines: list[list[str]]) -> list[str]:
    """Each place whose headline gives a figure per copy while no study line of it says so in its effect_unit. The
    compiled weights and the report take the unit from the study line, so such a place reads "per copy" in one column
    and has no unit in the next (the model-reviewer, 2026-12-29: three insomnia places of Sleep 1.0.20, whose rows count
    the other allele than their study, so `_study_unit` carried nothing). Read on the finished tables, after every way a
    unit can arrive. A place with no study line that states a size is not judged: it has no figure to give a unit to."""
    if "effect_unit" not in s_header or "phenotype" not in v_header:
        return []
    key = [c for c in ("rsid", "chrom", "start", "ref") if c in v_header and c in s_header]

    def place(line: dict[str, str]) -> tuple[str, ...]:
        return (line["rsid"],) if line.get("rsid") else tuple(line[c] for c in key)

    studies: dict[tuple[str, ...], list[dict[str, str]]] = defaultdict(list)
    for x in s_lines:
        d = dict(zip(s_header, x))
        studies[place(d)].append(d)
    found: dict[tuple[str, ...], str] = {}
    for x in v_lines:
        d = dict(zip(v_header, x))
        own = [s for s in studies.get(place(d), []) if s.get("effect_size")]
        if own and PER_COPY_FIGURE.search(d["phenotype"]) and not any(PER_COPY_UNIT.search(s["effect_unit"]) for s in own):
            found.setdefault(place(d), d["phenotype"])
    return [f"{' '.join(filter(None, k))}: the headline {h!r} gives a figure per copy, and no study line of it says so: "
            f"state the unit on the study's own line (effect_unit)" for k, h in sorted(found.items())]


def study_lines(row: dict, ctx: _Context, header: list[str], path: Path | None = None) -> list[dict[str, str]]:
    """The row's studies as studies.csv lines, sorted by pmid, then every cell in the header's order. A row named by
    its position (no rsid) keys its studies by chrom, start and ref, as its variant lines are keyed (model-reviewer,
    651853695: eyes_ears 0.1.0's two position-only deletions exported studies with every key blank)."""
    out = ctx.out
    lines = []
    locus = {}
    if not row.get("rsid") and path is not None and (m := POSITION.match(path.stem)):
        locus = {"chrom": m["chrom"], "start": m["start"], "ref": m["ref"]}
    for s in row.get("studies") or []:
        head = ctx.heads[s["note"]]
        pmid = head.get("pmid")
        quote = None
        if s.get("quote") is not None:
            quote = ctx.notes[s["note"]].quotes[s["quote"]].text
        else:
            out.gap(Gap.QUOTE_ABSENT, str(s.get("quote_absent")))
        for key, reason in (("ci", Gap.STUDY_CI), ("role", Gap.STUDY_ROLE),
                            ("independent_of_anchor", Gap.STUDY_INDEPENDENT)):
            if s.get(key) is not None:
                out.gap(reason, str(s[key]) if key != "ci" else "")
        values = {
            "rsid": row.get("rsid") or "", **locus, "pmid": str(pmid) if pmid else "NONE",
            "doi": None if pmid else head.get("doi"), "population": _reader_cell(s.get("population")),
            "p_value": s.get("p_value"), "study_design": s.get("study_design"),
            "stat_significance": s.get("stat_significance"), "effect_size": _number(s.get("effect_size")),
            "effect_measure": s.get("effect_measure"), "effect_allele": s.get("effect_allele"),
            "trait_efo_id": ctx.trait_ids[s.get("trait")],
            "statistical_test": _reader_cell(s.get("statistical_test")),
            "provenance_quote": quote, "curator": s.get("curator"), "p_value_num": _number(s.get("p_value_num")),
            "sample_size": s.get("sample_size"), "sample_unit": s.get("sample_unit"), "n_cases": s.get("n_cases"),
            "ancestry": s.get("ancestry"), "proxy_rsid": s.get("proxy_rsid"), "effect_unit": _study_unit(row, s, out),
        }
        lines.append({k: cell(v) for k, v in values.items()})
    return sorted(lines, key=lambda x: (x["pmid"], tuple(x.get(c, "") for c in header)))


def quote_sources(rows: dict[str, tuple[Path, dict]], ctx: _Context | None, root: Path, cache: Path | None) -> str:
    """Per exported study, where its quote was located in the cache, one line per (rsid, note, quote), sorted."""
    cites: set[tuple[str, str, str]] = set()
    for key, (_, row) in rows.items():
        if row["verdict"] == "dropped":
            continue
        for s in row.get("studies") or []:
            cites.add((row.get("rsid") or key, s["note"], "" if s.get("quote") is None else str(s["quote"])))
    where: dict[tuple[str, str], tuple[str, str]] = {}
    if cache is not None and cites:
        for f in check_quotes(root / "corpus", cache, {n for _, n, _ in cites}):
            if f.where:
                file = (f.detail.removeprefix("in ") or f"{f.path.stem}.txt") if f.kind is Kind.LOCATED else ""
                where[(f.path.stem, f.where)] = (f.kind.value, file)
    lines = []
    for rsid, note, qid in sorted(cites, key=lambda c: (rsid_key(c[0]), c[1], c[2])):
        head = ctx.heads[note] if ctx else {}
        if not qid:
            result, file, depth = "quote_absent", "", ""
        else:
            depth = ctx.notes[note].quotes[qid].depth if ctx else ""
            result, file = ("no_cache", "") if cache is None else where.get((note, qid), (Kind.NO_TEXT.value, ""))
        lines.append({"rsid": rsid, "pmid": str(head.get("pmid") or ""), "note": note, "quote": qid, "depth": depth,
                      "result": result, "file": file})
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=QUOTE_SOURCE_COLUMNS, lineterminator="\n")
    w.writeheader()
    w.writerows(lines)
    return buf.getvalue()


def _bounds(value: object) -> tuple[str, str]:
    """A vocabulary value as a low and a high, in the unit the vocabulary keeps (a share of variance from 0 to 1).

    A point is written as a point: both ends are the one figure the vocabulary states, never widened into an
    interval nobody measured. Anton, 2026-12-23: "we can just visualize with bar charts and even show uncertanty
    behind them" - the uncertainty shown has to be the one the study reported."""
    parts = [p.strip() for p in re.split(r"[\u2013\u2014-]", str(value or "").strip()) if p.strip()]
    if not parts:
        return "", ""
    return parts[0], parts[-1]


def _pmids(cites: object) -> str:
    """The papers a heritability entry cites, from its quote ids (`pmid-15099278#q1`), each once, in the order given."""
    seen: dict[str, None] = {}
    for c in cites if isinstance(cites, list) else []:
        head = str(c).split("#", 1)[0]
        if head.startswith("pmid-"):
            seen.setdefault(head.removeprefix("pmid-"), None)
    return HERITABILITY_SEP.join(seen)


def heritability_table(vocab: Vocab, groups: dict[str, dict], out: Export) -> str:
    """Each report section's heritability as data, from `vocab.yaml`: RM31.

    The figures are already in the vocabulary as a range and a kind; what left this repository was the README's
    sentences, so a report wanting a bar with an interval had to read our prose and hope its shape never changed.
    The prose note stays exactly where it is, because it carries what a number cannot - that a twin estimate
    measures everything inherited rather than the share these spots explain, which is the distinction a bar chart
    is most likely to flatten.

    One line per section and estimate, sorted. A section with no figure keeps its line and says which absence it
    is: `not_yet_found`, `not_applicable`, or `unknown` where the vocabulary's reason says neither. Those are
    different things to tell a reader - a trait nobody has measured, and a result read from one person's pair of
    gene versions, where how much a trait varies across a population is a question that does not apply - and a
    status of zero would be a third thing again."""
    by_category: dict[str, set[str]] = defaultdict(set)
    for group, v in groups.items():
        category = str((v or {}).get("category") or "").strip()
        if category:
            by_category[category].add(group)
    lines: list[dict[str, str]] = []

    def figure(category: str, covered: list[str], h: dict) -> None:
        low, high = _bounds(h.get("value"))
        lines.append({"category": category, "kind": HERITABILITY_KIND.get(str(h.get("kind")), str(h.get("kind"))),
                      "low": low, "high": high, "bound": str(h.get("bound") or ""),
                      "status": "found", "short": str(h.get("short") or ""),
                      "groups": HERITABILITY_SEP.join(covered), "pmid": _pmids(h.get("cites")),
                      "note": str(h.get("note") or "")})

    if not by_category:
        # a module whose groups carry no category reports one section, the trait itself (coronary): there is no
        # section name to key on, so the entry's own trait is the category rather than an invented one
        for h in vocab.heritability:
            figure(str(h.get("trait") or ""), sorted(h.get("groups") or []), h)
    else:
        for category, gs in sorted(by_category.items()):
            wanted = [h for h in vocab.heritability if gs & set(h.get("groups") or [])]
            for h in wanted:
                figure(category, sorted(gs & set(h.get("groups") or [])), h)
            if wanted:
                continue
            # every group of a section without a figure, by which absence its vocabulary reason states: a section
            # whose groups disagree keeps both lines rather than one line that averages two different answers
            by_status: dict[str, list[str]] = defaultdict(list)
            for g in sorted(gs):
                why = str(vocab.heritability_unknown.get(g) or "").lower()
                status = NOT_APPLICABLE_STATUS if NOT_APPLICABLE in why else \
                    NOT_FOUND_STATUS if NOT_FOUND in why else "unknown"
                if status == "unknown":
                    out.gap(Gap.HERITABILITY_WHY, f"{category}: {g}")
                by_status[status].append(g)
            for status, covered in sorted(by_status.items()):
                note = "; ".join(sorted({str(vocab.heritability_unknown.get(g) or "") for g in covered} - {""}))
                lines.append({"category": category, "kind": "", "low": "", "high": "", "bound": "", "status": status,
                              "short": "", "groups": HERITABILITY_SEP.join(covered), "pmid": "", "note": note})
    lines.sort(key=lambda l: tuple(l[c] for c in HERITABILITY_COLUMNS))
    out.counts["heritability lines written"] += len(lines)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=HERITABILITY_COLUMNS, lineterminator="\n")
    w.writeheader()
    w.writerows(lines)
    return buf.getvalue()


# ---------------------------------------------------------------------------------------------------------------
# The module

def _as_line(values: dict[str, str], header: list[str], table: str) -> list[str]:
    missing = sorted(k for k, v in values.items() if v and k not in header)
    if missing:
        raise Refused([f"{table}: the seed's header has no column {', '.join(missing)}"])
    return [values.get(c, "") for c in header]


def _validate_table(text: str, name: str, model: type, genome_build: str) -> list[str]:
    """One table through the compiler's own CSV loader and its 0.11 model; the refusals verbatim."""
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / name
        p.write_text(text, encoding="utf-8", newline="")
        _, errs, _ = load_csv_rows(p, model, name, genome_build)
    return errs


def _validate(variants: str, studies: str, genome_build: str) -> list[str]:
    """Every line through the compiler's own CSV loader and the installed format's VariantRow / StudyRow; the
    refusals verbatim."""
    with tempfile.TemporaryDirectory() as tmp:
        errors = []
        for name, text, model in (("variants.csv", variants, VariantRow), ("studies.csv", studies, StudyRow)):
            p = Path(tmp) / name
            p.write_text(text, encoding="utf-8", newline="")
            _, errs, _ = load_csv_rows(p, model, name, genome_build)
            errors += errs
    return errors


def check_alleles(resolution: Path, header: list[str], lines: list[list[str]], curated: set[str], out: Export) -> list[str]:
    """Each line's genotype alleles against its rsid's ref and alts in the module's last resolution (the enricher's
    record of the variant); a curated row's mismatch is returned as a refusal, a seed line's is reported."""
    if "genotype" not in header or "rsid" not in header:
        return []
    record: dict[str, set[str]] = {}
    if resolution.is_file():
        with resolution.open(newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r.get("rsid") and r.get("ref"):
                    record.setdefault(r["rsid"], set()).update({r["ref"], *(a for a in (r.get("alts") or "").split(",") if a)})
    gi, ri = header.index("genotype"), header.index("rsid")
    refusals: dict[str, set[str]] = defaultdict(set)
    for line in lines:
        rsid, genotype = line[ri], line[gi]
        if not rsid or not genotype:
            continue
        if rsid not in record:
            out.gap(Gap.ALLELES_UNCHECKED, rsid)
            continue
        stray = {a for a in re.split(r"[/|]", genotype) if a and a not in record[rsid]}
        if stray and rsid in curated:
            refusals[rsid] |= stray
        elif stray:
            out.gap(Gap.SEED_ALLELE, f"{rsid} {genotype} (record {'/'.join(sorted(record[rsid]))})")
    return [f"{r}: genotype allele {', '.join(sorted(a))} is neither the record's ref nor an alt "
            f"({'/'.join(sorted(record[r]))}, spec/resolution.csv)" for r, a in sorted(refusals.items(), key=lambda x: rsid_key(x[0]))]


def _rows_build(folder: Path) -> str | None:
    """The assembly a module's rows are written on, from its own `vocab.yaml`, where it differs from the assembly
    the module publishes on. The spec's `genome_build` is what the tables are published on; the rows keep the
    build their papers state, and nothing about that is the format's business (D44)."""
    path = folder / "vocab.yaml"
    if not path.is_file():
        return None
    try:
        loaded = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError:
        return None
    value = loaded.get("rows_genome_build")
    return str(value) if value else None


FLANK = 10   # letters read either side of a change whose surroundings are compared whole
READER_TEXT = ("conclusion_lay", "conclusion_concise", "conclusion", "negatives", "phenotype")
_TURN = str.maketrans("ACGTN", "TGCAN")


def _names_allele(text: str, allele: str) -> bool:
    """Whether a sentence names this allele by its letters. A lone A is also a word, so it counts only where the
    sentence uses it as a letter."""
    if allele == "A":
        return bool(re.search(r"\bA\b(?=[/>]| (?:version|letter|allele|cop|base))|(?<=[/>])A\b|\b(?:the|one|two) A\b", text))
    return bool(re.search(rf"\b{re.escape(allele)}\b", text))


def _respelled(cell_text: str, letters: dict[str, str]) -> str:
    """A genotype or an allele in the target's letters. An unphased genotype is sorted again, as the format asks."""
    parts = [letters.get(x.upper(), x) for x in re.split(r"[/|]", cell_text)]
    return "|".join(parts) if "|" in cell_text else "/".join(sorted(parts))


def _letters_left_behind(v_header: list[str], v_lines: list[list[str]], s_header: list[str], s_lines: list[list[str]],
                         turned: dict, build: str) -> list[str]:
    """What rewriting the letter cells would leave wrong: a cell holding letters the change does not have, and a
    reader's sentence naming an allele whose letters are different on the target."""
    found: set[str] = set()
    for header, lines in ((v_header, v_lines), (s_header, s_lines)):
        if not {"chrom", "start", "ref"} <= set(header):
            continue
        c, s, r = (header.index(x) for x in ("chrom", "start", "ref"))
        for line in lines:
            known = turned.get((line[c], line[s], line[r].upper()))
            if known is None:
                continue
            for name in sorted({"genotype", "effect_allele"} & set(header)):
                for x in re.split(r"[/|]", line[header.index(name)].upper()):
                    if x and x not in known[4]:
                        found.add(f"{line[c]}:{line[s]} has {x} in {name}, which is neither letter of the change")
            for name in sorted(set(READER_TEXT) & set(header)):
                for x, new in sorted(known[4].items()):
                    if x != new and _names_allele(line[header.index(name)], x):
                        found.add(f"{line[c]}:{line[s]} is written {new} for {x} on {build}, and its {name} names {x}: "
                                  f"the sentence has to say it without the letters")
    return sorted(found)


def _carried_whole(asks: dict[tuple[str, str, str], str], old: "Build", target: "Build", chain: Path,
                   ) -> dict[tuple[str, str, str], tuple[str, int, str, str, dict[str, str], bool]]:
    """Changes one base cannot settle: those on a sequence that runs the other way, and a deletion or insertion the
    target assembly itself carries. `asks` maps a site to its one alternative.

    The change is written out both ways with its surroundings on the old assembly, turned over where the target runs
    the other way, and held against the target's own letters between the same two edges. Whichever it equals whole
    is the target's reference, and the other is the change. One that equals neither is absent from the answer.
    Returns, per site: chromosome, position, reference, alternative, old letters to new letters, whether they
    traded places."""
    from .assembly import chromosome_of, left_aligned, stretches
    from .species import lift
    edges, olds, news = {}, {}, {}
    for key in asks:
        first, last = int(key[1]) - FLANK, int(key[1]) + len(key[2]) - 1 + FLANK
        a, b = (lift(chain, key[0], p) if first > 0 else None for p in (first, last))
        if a is None or b is None or a[0] != b[0] or a[2] != b[2] or (place := chromosome_of(target.report, a[0])) is None:
            continue
        low, high = sorted((a[1], b[1]))
        if (a[1] <= b[1]) != (a[2] == "+") or high - low > last - first + 1000:
            continue
        start = max(1, low - 60)
        edges[key] = (place, low, high, a[2])
        olds[key], news[key] = (key[0], first, last - first + 1), (place, start, high - start + 1)
    was, now = stretches(old, set(olds.values())), stretches(target, set(news.values()))
    found = {}
    for key, (place, low, high, strand) in edges.items():
        before, text, ref, alt = was.get(olds[key], ""), now.get(news[key], ""), key[2], asks[key]
        if not text or before[FLANK:FLANK + len(ref)] != ref:
            continue
        both = {x: before[:FLANK] + x + before[FLANK + len(ref):] for x in (ref, alt)}
        if strand == "-":
            both = {x: whole.translate(_TURN)[::-1] for x, whole in both.items()}
        start = news[key][1]
        here = text[low - start:]
        if here not in both.values():
            beside = _beside(here, both[ref], alt, ref) if strand == "+" and len(ref) != len(alt) else None
            if beside is not None:
                found[key] = (place, low + beside[0], beside[1], beside[2], beside[3], False)
            continue
        same = here == both[ref]
        held, other = (ref, alt) if same else (alt, ref)
        at, new_ref, new_alt = left_aligned(lambda s, e: text[s - start:e - start + 1] if s >= start else "",
                                            low, both[held], both[other])
        if at <= start:   # the letters repeat past what was read, so where a caller writes it is not known
            continue
        found[key] = (place, at, new_ref, new_alt, {held: new_ref, other: new_alt}, not same)
    return found


def _beside(here: str, whole_ref: str, alt: str, ref: str) -> tuple[int, str, str, dict[str, str]] | None:
    """A deletion or insertion whose first letter the target assembly reads differently, and nothing else.

    Two assemblies are two individuals, and the newer one may carry another change on the very letter a deletion is
    written from: the newest cat reads G where the older reads T beside FGF5's deleted A, because that cat carries the
    neighbouring long-hair change. **The letters an animal carries there are the same on both assemblies; only which
    of them is called the reference moves.** So no genotype is respelled: the reference becomes what the target
    reads (GA), and the older reference (TA) joins the alternatives beside the change (T). The first shape of this
    renamed the older reference to the newer one, which gave an ordinary cat's text to a cat with two copies of the
    neighbouring change; the reviewer caught it on six real cats before any release.
    Returns the offset into `here`, the reference, the alternatives and the letters a cell may hold; None where
    more than that one letter differs."""
    differs = [i for i, (x, y) in enumerate(zip(here, whole_ref)) if x != y]
    if len(here) != len(whole_ref) or differs != [FLANK]:
        return None
    reads = here[FLANK:FLANK + len(ref)]
    return FLANK, reads, ",".join(sorted({alt, ref})), {x: x for x in (ref, alt, reads)}


def recompute_positions(v_header: list[str], v_lines: list[list[str]], s_header: list[str],
                        s_lines: list[list[str]], rows_build: str, build: str, out: "Export") -> list[str]:
    """Every exported position carried from the build its paper states to the build the module publishes on, each
    one checked where it lands (D44). Returns the refusals; an empty list means every line was carried.

    **The check is the point, not the carrying.** A lift returns a clean single mapping with no warning into the
    wrong assembly: the first one made here went to `Dog10K_Boxer_Tasha` because that is what the chain nicknamed
    `canFam6` is (2026-12-24). So a position whose reference base does not read as the row's at the destination is
    refused rather than published, and so is one we cannot check at all."""
    from .assembly import assemblies_root, builds, chromosome_of, held_as, left_aligned, stretches
    from .species import chain_for, lift
    root = assemblies_root()
    if root is None:
        return [f"this module's rows are on {rows_build} and it publishes on {build}, and CURATION_ASSEMBLIES "
                f"names no folder of assemblies: a position cannot be carried across unchecked"]
    target = held_as(builds(root), build)
    if target is None:
        return [f"{build} is not held on this machine, so a position carried onto it could not be checked"]
    chain = chain_for(root, rows_build, build)
    if chain is None:
        return [f"no chain from {rows_build} to {build} is on this machine"]
    if not {"chrom", "start", "ref"} <= set(v_header):
        return ["variants.csv has no chrom, start and ref columns, so no position in it can be carried"]
    ci, si, ri = (v_header.index(c) for c in ("chrom", "start", "ref"))
    ai = v_header.index("alts") if "alts" in v_header else None
    # a variant is its place and its letters: two at one position are two sites, each checked and swapped alone
    sites: dict[tuple[str, str, str], set[str]] = {}
    for line in v_lines:
        if line[si]:
            alts = re.split(r"[,/|]", line[ai].upper()) if ai is not None else []
            sites.setdefault((line[ci], line[si], line[ri].upper()), set()).update(a for a in alts if a)
    refusals: list[str] = []
    placed: dict[tuple[str, str, str], tuple[str, int]] = {}
    whole: dict[tuple[str, str, str], str] = {}   # a site one base cannot settle, and what to say if nothing does
    for key in sorted(sites):
        chrom, start, ref = key
        said = f"{rows_build} {chrom}:{start}"
        site = lift(chain, chrom, int(start)) if start.isdigit() and ref else None
        if site is None:
            refusals.append(f"{said} does not map onto {build} once and only once")
        elif site[2] != "+":
            whole[key] = (f"{said} lands on {build} where the sequence runs the other way, and the letters around it "
                          f"there are neither the row's reference nor its alternative turned over")
        elif (place := chromosome_of(target.report, site[0])) is None:
            refusals.append(f"{said} lands on {site[0]}, which {build} places on no chromosome")
        else:
            placed[key] = (place, site[1])
    margin = 60  # how far left an indel is looked at, as `curate check indels` does
    asks = {k: (c, max(1, at - margin), at - max(1, at - margin) + len(k[2])) for k, (c, at) in placed.items()}
    read = stretches(target, set(asks.values()))
    swapped: dict[tuple[str, str, str], str] = {}
    for key, (place, at) in sorted(placed.items()):
        chrom, start, ref = key
        alts, text, first = sites[key], read.get(asks[key], ""), asks[key][1]
        here = text[at - first:]
        said = f"{rows_build} {chrom}:{start} carried to {build} {place}:{at}"
        only = next(iter(alts)) if len(alts) == 1 else ""
        if here == ref:
            for alt in sorted(a for a in alts if len(ref) != len(a) and set(a) <= set("ACGTN")):
                if left_aligned(lambda s, e: text[s - first:e - first + 1] if s >= first else "", at, ref, alt) \
                        != (at, ref, alt):
                    refusals.append(f"{said} is not where a caller writes {ref}>{alt} on that assembly")
        elif len(ref) == 1 and len(only) == 1 and here == only:
            # **A reference swap is not a failed lift.** Two assemblies are two individuals, so at some sites the
            # newer one carries what the older called the variant. The two letters trade places and nothing else
            # moves: which allele is called reference belongs to the assembly, which carries the finding belongs
            # to the biology, so the genotypes, effect allele, direction and weight stay exactly as they are.
            swapped[key] = only
        else:
            whole[key] = (f"{said} reads {here or 'nothing'}, which is neither the row's reference {ref} nor its "
                          f"alternative {'/'.join(sorted(alts)) or '(none stated)'}")
    asked = {k: next(iter(sites[k])) for k in whole if len(sites[k]) == 1 and set("".join(sites[k])) <= set("ACGT")}
    old = held_as(builds(root), rows_build) if asked else None
    turned = _carried_whole(asked, old, target, chain) if old is not None else {}
    refusals += [why for key, why in sorted(whole.items()) if key not in turned]
    refusals += _letters_left_behind(v_header, v_lines, s_header, s_lines, turned, build)
    studies = {"chrom", "start", "ref"} <= set(s_header)
    if studies:  # a study line with a place no variant line has would be left behind on the old build
        sc, ss, sr = (s_header.index(c) for c in ("chrom", "start", "ref"))
        refusals += sorted({f"a study line at {rows_build} {x[sc]}:{x[ss]} {x[sr]} belongs to no variant line"
                            for x in s_lines if x[ss] and (x[sc], x[ss], x[sr].upper()) not in sites})
    if refusals:
        return refusals
    for header, lines in ((v_header, v_lines), (s_header, s_lines)) if studies else ((v_header, v_lines),):
        c, s, r = (header.index(x) for x in ("chrom", "start", "ref"))
        a = header.index("alts") if "alts" in header else None
        for line in lines:
            key = (line[c], line[s], line[r].upper())
            if not line[s]:
                continue
            if key in turned:
                line[c], at, line[r], alt, letters, _ = turned[key]
                line[s] = str(at)
                if a is not None:
                    line[a] = alt
                for name in {"genotype", "effect_allele"} & set(header):
                    i = header.index(name)
                    line[i] = _respelled(line[i], letters)
                continue
            line[c], line[s] = placed[key][0], str(placed[key][1])
            if key in swapped:
                line[r] = swapped[key]
                if a is not None:
                    line[a] = key[2]
    out.counts[f"positions carried from {rows_build} to {build}"] = len(set(placed) | set(turned))
    traded = len(swapped) + sum(t[5] for t in turned.values())
    if traded:
        out.counts[f"of those, re-expressed because {build} carries the other allele"] = traded
    if turned:
        out.counts["of those, letters rewritten from the whole stretch around the change"] = len(turned)
    beside = sum(1 for t in turned.values() if "," in t[3])
    if beside:
        out.counts[f"of those, given a new reference because {build} reads another letter beside the change"] = beside
    return []


def export_module(root: Path, module: str, cache: Path | None = None) -> Export:
    """The projection, in memory and validated. InputMissing (exit 2), Refused (exit 1). With `cache`, each exported
    quote is looked up there for `quote_sources`; without, each says no_cache."""
    folder = root / "modules" / module
    if not folder.is_dir():
        raise InputMissing(f"no module folder: {folder}")
    has_variants = all((folder / "seed" / t).is_file() for t in SEED_TABLES)
    has_diplotypes = (folder / "seed" / "diplotypes.csv").is_file()
    has_pharm = (folder / "seed" / PHARM_TABLE).is_file()
    if not has_variants and not has_diplotypes and not has_pharm:
        missing = [t for t in SEED_TABLES if not (folder / "seed" / t).is_file()]
        raise InputMissing(f"{folder / 'seed'} lacks {', '.join(missing)} (and diplotypes.csv, and {PHARM_TABLE}): "
                           f"run `curate seed {module}` first")
    out = Export(module)
    if has_variants:
        v_header, v_seed = read_table(folder / "seed" / "variants.csv")
        s_header, s_seed = read_table(folder / "seed" / "studies.csv")
    else:  # a panel module: no variant line, so the variant half of the export runs on nothing and writes nothing
        headers = authored_headers()
        v_header, v_seed, s_header, s_seed = headers["variants.csv"], [], headers["studies.csv"], []
    for h, t in ((v_header, "variants.csv"), (s_header, "studies.csv")):
        if "rsid" not in h:
            raise InputMissing(f"seed/{t} has no rsid column")
    v_dicts = [dict(zip(v_header, x)) for x in v_seed]
    for d in v_dicts:
        if d.get("direction", "") != d.get("state", ""):
            out.gap(Gap.SEED_DIRECTION)

    row_paths = sorted((folder / "rows").glob("*.yaml"))
    rows: dict[str, tuple[Path, dict]] = {}
    drows: dict[str, tuple[Path, dict]] = {}  # diplotype rows, by file stem
    prows: dict[str, tuple[Path, dict]] = {}  # pharm-variant rows, by file stem
    ctx = None
    if row_paths:
        texts = rows_and_notes(root)  # read once here, for the check, the notes and the other modules' rows
        findings = [f for f in check_rows(root, [module], texts) if f.module == module]
        if any(f.kind in INPUT_MISSING for f in findings):
            raise InputMissing("; ".join(f"{f.kind.value} {f.path}: {f.detail}" for f in findings if f.kind in INPUT_MISSING))
        failing = [f for f in findings if f.kind in FAILING]
        if failing:
            raise Refused([f"`curate check rows {module}` fails: {f.kind.value} {f.path.name} {f.where} {f.detail}".rstrip()
                           for f in failing])
        vocab, _ = load_vocab(folder / "vocab.yaml", module)
        assert vocab is not None  # the check above refuses a vocabulary that cannot be used
        bad = check_scales(vocab)
        if bad:
            raise InputMissing("; ".join(bad))
        raw = yaml.safe_load((folder / "vocab.yaml").read_text(encoding="utf-8"))
        # a trait the ontology has no term for is null in the vocabulary: its lines leave trait_efo_id empty
        trait_ids = ({t: None if i is None else str(i) for t, i in raw["traits"].items()} if "traits" in raw
                     else {None: None if raw["trait_efo_id"] is None else str(raw["trait_efo_id"])})
        notes, _ = load_corpus(root / "corpus", texts)
        heads = {k: _front_matter(text_of(n.path, texts))[0] for k, n in notes.items()}
        held, names = holders(root, module, texts)
        groups = _groups_of(raw)
        ctx = _Context(module, vocab, groups, trait_ids, notes, heads, priority_convention(v_dicts), held, names, out)
        for path in row_paths:
            row = _load_row(path, texts)
            assert isinstance(row, dict)  # the check refuses a row that does not parse
            if "diplotype" in row:
                drows[path.stem] = (path, row)
            elif "pharm_variant" in row:
                prows[path.stem] = (path, row)
            else:
                rows[row.get("rsid") or path.stem] = (path, row)
        if rows and not has_variants:
            raise Refused([f"{len(rows)} variant row(s), but the seed has no variants.csv and studies.csv to write them into"])
        if drows and not has_diplotypes:
            raise Refused([f"{len(drows)} diplotype row(s), but the seed has no diplotypes.csv to write them into"])
        if prows and not has_pharm:
            raise Refused([f"{len(prows)} pharm-variant row(s), but the seed has no {PHARM_TABLE} to write them into: "
                           f"`curate seed {module} --add` once the spec holds the table"])

    seed_by_rsid: dict[str, list[dict[str, str]]] = defaultdict(list)
    for d in v_dicts:
        seed_by_rsid[d["rsid"]].append(d)
    v_header = list(v_header)
    grow_header(v_header, v_seed, rows, out)
    built_v: dict[str, list[list[str]]] = {}
    built_s: dict[str, list[list[str]]] = {}
    for key, (path, row) in rows.items():
        if row["verdict"] == "dropped":
            out.counts["dropped"] += 1
            continue
        if row["verdict"] != "added":  # an added row is counted as added, with every rsid the seed lacks
            out.counts[row["verdict"]] += 1
        new = variant_lines(row, path, seed_by_rsid.get(key, []), ctx)
        built_v[key] = [_as_line(x, v_header, "variants.csv") for x in new]
        built_s[key] = [_as_line(x, s_header, "studies.csv") for x in study_lines(row, ctx, s_header, path)]
        seed_w = {d["genotype"]: d.get("weight", "") for d in seed_by_rsid.get(key, [])}
        new_w = {x["genotype"]: x["weight"] for x in new}
        if seed_w:
            for g in sorted(set(seed_w) | set(new_w)):
                a, b = seed_w.get(g, ""), new_w.get(g, "")
                if (a == "" or b == "") and a != b or a and b and float(a) != float(b):
                    out.changes.append(WeightChange(key, row["verdict"], g, a, b))

    # variants: the seed's order, a curated rsid's lines in place of its seed lines, new rsids after, sorted
    v_lines: list[list[str]] = []
    placed: set[str] = set()
    ri = v_header.index("rsid")
    # a vocabulary whose every scale weighs nothing leaves a seed line no scale to keep its hand weight on
    wi = v_header.index("weight") if "weight" in v_header else None
    fixes = ctx.vocab.seed_text_fixes if ctx is not None else []
    used: Counter[int] = Counter()
    hit: set[tuple[int, str]] = set()  # (fix, rsid) a scoped fix changed
    weightless = ctx is not None and bool(ctx.vocab.scales) and all(ctx.vocab.unweighted(n) for n in ctx.vocab.scales)
    for line in v_seed:
        r = line[ri]
        if r not in rows:
            if weightless and wi is not None and line[wi] != "":
                line = [*line[:wi], "", *line[wi + 1:]]
                out.counts["seed weights blanked"] += 1
            for n, fx in enumerate(fixes):
                fi = v_header.index(fx["field"]) if fx["field"] in v_header else None
                if "rsids" in fx and r not in fx["rsids"]:
                    continue
                if fi is not None and fx["from"] in line[fi]:
                    line = [*line[:fi], line[fi].replace(fx["from"], fx["to"]), *line[fi + 1:]]
                    used[n] += 1
                    hit.add((n, r))
            if ctx is not None and ctx.vocab.seed_values:
                line = _seed_values(line, v_header, ctx.vocab.seed_values, out)
            v_lines.append(line)
            out.counts["seed lines kept"] += 1
        elif r not in placed:
            placed.add(r)
            v_lines += built_v.get(r, [])
    for r in sorted(set(built_v) - placed, key=rsid_key):
        v_lines += built_v[r]
        out.counts["added"] += 1
    # studies: the same, a curated rsid's studies at the place of its first seed study
    s_lines: list[list[str]] = []
    placed_s: set[str] = set()
    si = s_header.index("rsid")
    for line in s_seed:
        r = line[si]
        if r not in rows:
            for n, fx in enumerate(fixes):  # a fix of a study column (statistical_test) rewrites the kept seed study lines
                fi = s_header.index(fx["field"]) if fx["field"] in s_header and fx["field"] not in v_header else None
                if fi is None or ("rsids" in fx and r not in fx["rsids"]):
                    continue
                if fx["from"] in line[fi]:
                    line = [*line[:fi], line[fi].replace(fx["from"], fx["to"]), *line[fi + 1:]]
                    used[n] += 1
                    hit.add((n, r))
            s_lines.append(line)
        elif r not in placed_s:
            placed_s.add(r)
            s_lines += built_s.get(r, [])
    for r in sorted(set(built_s) - placed_s, key=rsid_key):
        s_lines += built_s[r]
    for n, fx in enumerate(fixes):
        if used[n]:
            out.counts["seed text fixes applied"] += used[n]
        else:
            out.gap(Gap.TEXT_FIX_UNUSED, f"{fx['field']}: {fx['from'][:60]}")
        for r in fx.get("rsids", []) if used[n] else []:
            if (n, r) not in hit:
                why = "curated" if r in rows else "not in the seed" if not any(x[ri] == r for x in v_seed) and not any(x[si] == r for x in s_seed) else "text lacks it"
                out.gap(Gap.TEXT_FIX_RSID_UNUSED, f"{r} ({why}): {fx['field']}: {fx['from'][:60]}")

    if ctx is not None and ctx.vocab.study_units and "effect_unit" in s_header and "pmid" in s_header:
        ui, pi, mi = s_header.index("effect_unit"), s_header.index("pmid"), s_header.index("effect_measure")
        for line in s_lines:  # only a line of the stated measure: a beta, or a line with no measure, keeps none
            unit = ctx.vocab.study_units.get((line[pi], line[mi]))
            if unit and not line[ui]:
                line[ui] = unit
                out.gap(Gap.UNIT_FROM_VOCAB, line[pi])
    if ctx is not None and ctx.vocab.study_ancestry and {"ancestry", "pmid", "population"} <= set(s_header):
        ai, pi, oi = s_header.index("ancestry"), s_header.index("pmid"), s_header.index("population")
        for line in s_lines:  # an entry names the line's population whole, or its part before the first ';' or ':'
            if line[ai]:
                continue
            pop = line[oi].strip()
            heads = {pop, pop.split(";")[0].strip(), pop.split(":")[0].strip()}
            codes = next((c for p, text, c in ctx.vocab.study_ancestry if p == line[pi] and text in heads), None)
            if codes:
                line[ai] = cell(codes)
                out.gap(Gap.ANCESTRY_FROM_VOCAB, line[pi])
    if "effect_unit" in s_header:
        ui = s_header.index("effect_unit")
        for line in s_lines:
            unit = unit_without_cites(line[ui])
            if unit != line[ui]:
                line[ui] = unit
                out.gap(Gap.UNIT_CITE_STRIPPED, line[s_header.index("rsid")] if "rsid" in s_header else "")
    spec_yaml = folder / "spec" / "module_spec.yaml"
    build = "GRCh38"
    if spec_yaml.is_file():
        build = (yaml.safe_load(spec_yaml.read_text(encoding="utf-8")) or {}).get("genome_build") or build
    rows_build = _rows_build(folder) or build
    if rows_build != build:  # D44: the module publishes on its species' newest assembly, coordinates recomputed
        refusals = recompute_positions(v_header, v_lines, s_header, s_lines, rows_build, build, out)
        if refusals:
            raise Refused(refusals)
    if has_variants:
        bad_rows = check_alleles(folder / "spec" / "resolution.csv", v_header, v_lines, set(rows), out)
        if bad_rows:
            raise Refused(bad_rows)
        out.variants, out.studies = render(v_header, v_lines), render(s_header, s_lines)
        out.counts["variants.csv lines"], out.counts["studies.csv lines"] = len(v_lines), len(s_lines)
        unbacked = per_copy_without_a_unit(v_header, v_lines, s_header, s_lines)
        if unbacked:
            raise Refused(unbacked)
        errors = _validate(out.variants, out.studies, build)
        if errors:
            raise Refused([f"just-dna-format {format_version()} refuses {e}" for e in errors])
        marked = markdown_in_reader_text(out.variants, "variants.csv")
        if marked:
            raise Refused(marked)
    else:
        out.variants = out.studies = None
    if has_diplotypes:
        d_header, d_seed = read_table(folder / "seed" / "diplotypes.csv")
        release = release_drugs(folder)
        genes = None
        if release is not None:
            waiting = waiting_drugs(folder)
            for stem in sorted(s for s, (_, r) in drows.items() if r["verdict"] != "dropped" and str(r["drug"]) in waiting):
                out.gap(Gap.WAITING, f"{drows.pop(stem)[1]['drug']}")
            d_seed, genes = released_lines(d_header, d_seed, drows, release, out)
        out.diplotypes = diplotypes_table(d_header, d_seed, drows, ctx, out)
        errors = _validate_table(out.diplotypes, "diplotypes.csv", DiplotypeRow, build)
        if errors:
            raise Refused([f"just-dna-format {format_version()} refuses {e}" for e in errors])
        marked = markdown_in_reader_text(out.diplotypes, "diplotypes.csv")
        if marked:
            raise Refused(marked)
        for t in PANEL_TABLES[1:]:
            if (folder / "seed" / t).is_file():
                raw_t = (folder / "seed" / t).read_bytes()
                raw_t = raw_t if genes is None else lines_of_genes(raw_t, genes, t, out)
                out.carried[t] = with_additions(folder, t, with_fills(folder, t, raw_t, out, genes), genes, out)
    if has_pharm:
        p_header, p_seed = read_table(folder / "seed" / PHARM_TABLE)
        release = release_drugs(folder)
        if release is not None:
            waiting = waiting_drugs(folder)
            for stem in sorted(s for s, (_, r) in prows.items() if r["verdict"] != "dropped" and str(r["drug"]) in waiting):
                out.gap(Gap.WAITING, f"{prows.pop(stem)[1]['drug']}")
            p_seed = released_pharm_lines(p_header, p_seed, prows, release, out)
        out.pharm_variants = pharm_variants_table(p_header, p_seed, prows, ctx, out)
        errors = _validate_table(out.pharm_variants, PHARM_TABLE, PharmVariantRow, build)
        if errors:
            raise Refused([f"just-dna-format {format_version()} refuses {e}" for e in errors])
        marked = markdown_in_reader_text(out.pharm_variants, PHARM_TABLE)
        if marked:
            raise Refused(marked)
        if not out.counts[f"{PHARM_TABLE} lines"]:
            # every medicine of the table waits or is outside the release: the compiler refuses a table that is
            # present with no line, so none is written, and one an earlier export left is removed
            out.pharm_variants, out.pharm_empty = None, True
    out.quote_sources = quote_sources({**rows, **drows, **prows}, ctx, root, cache)
    # The heritability table is the vocabulary's, and no row is needed to read it: a module whose rows are not
    # written yet still reports which of its sections have a figure. Before this, the export of a module with no row
    # died on an unbound name (RM31's line ran whether or not the block that binds it had), and the one test that
    # exercised a rows-less module is what found it.
    if ctx is not None:
        out.heritability = heritability_table(ctx.vocab, ctx.groups, out)
    elif (folder / "vocab.yaml").is_file():
        vocab, _ = load_vocab(folder / "vocab.yaml", module)
        if vocab is None:
            out.gap(Gap.HERITABILITY_NO_VOCAB, "vocab.yaml cannot be read")
        else:
            out.heritability = heritability_table(
                vocab, _groups_of(yaml.safe_load((folder / "vocab.yaml").read_text(encoding="utf-8"))), out)
    else:
        out.gap(Gap.HERITABILITY_NO_VOCAB, "the module has no vocab.yaml")
    return out


def _groups_of(raw: dict) -> dict[str, dict]:
    """The vocabulary's groups, by name, however it spells them: a map, or a list of names or of maps."""
    groups = raw["groups"] if isinstance(raw.get("groups"), dict) else {
        (g if isinstance(g, str) else g["name"]): ({} if isinstance(g, str) else g) for g in raw.get("groups") or []}
    return {k: v or {} for k, v in groups.items()}


ADDITIONS = "panel_additions"  # modules/<m>/panel_additions/<table>.csv, and SOURCES.md beside them
ADDITION_KEYS = {"haplotypes.csv": ("haplotype_name", "gene", "rsid", "chrom", "start"),
                 "allele_function.csv": ("gene", "allele"),
                 "diplotypes.csv": ("gene", "haplotype_a", "haplotype_b", "drug", "clinical_context")}


def addition_key(table: str, row: dict[str, str]) -> tuple[str, ...]:
    return tuple((row.get(c) or "").strip() for c in ADDITION_KEYS[table])


def with_fills(folder: Path, table: str, carried: bytes, out: Export, genes: set[str] | None = None) -> bytes:
    """The carried table with the cells of `panel_additions/fills/<table>.csv` written into the lines they name.

    A pulled panel can leave a cell empty that it states elsewhere: CYP2C9's reference base is written as a
    reference-allele line at every site and never into `haplotypes.csv`'s `ref` column, which is the column the
    enricher and the checks read. Our value for such a cell belongs with everything else of ours, not typed onto a
    line the panel wrote and silently lost at the next export.

    **A fill writes only where the panel wrote nothing.** A non-empty target is refused, not overwritten, so this
    adds what is missing and never restates or contradicts the panel — the same rule the additions follow. The value
    is then checked by the enricher against the genome, which is a different source from the one it came from.

    **A fill of a gene the release leaves out fills nothing, said aloud.** Where `release_drugs` narrows the release
    to some genes (`genes`), the carried table holds only their lines, so a fill for another gene has no line to
    meet. It is skipped and counted rather than refused: the checked value stays in the file for the release that
    brings its gene back. A fill of a released gene that meets no line is still refused.

    The file carries the key columns of `ADDITION_KEYS[table]` plus the columns it fills, and no others."""
    path = folder / ADDITIONS / "fills" / table
    if not path.is_file():
        return carried
    if table not in ADDITION_KEYS:
        raise Refused([f"{path}: {table} takes no fills"])
    text = carried.decode("utf-8")
    lines = text.splitlines(keepends=True)
    if not lines:
        return carried
    header = next(csv.reader([lines[0]]))
    with path.open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        own = list(reader.fieldnames or [])
        rows = list(reader)
    key_cols = list(ADDITION_KEYS[table])
    filled = [c for c in own if c not in key_cols]
    unknown = sorted(c for c in own if c not in header)
    if unknown:
        raise Refused([f"{path}: {table} has no column {', '.join(unknown)}"])
    if not filled:
        raise Refused([f"{path}: it names only key columns, so it fills nothing"])
    wanted = {addition_key(table, r): r for r in rows}
    if len(wanted) != len(rows):
        raise Refused([f"{path}: two lines fill the same line of {table}"])
    if genes is not None and "gene" in own:
        for k in sorted(k for k, r in wanted.items() if (r.get("gene") or "").strip() not in genes):
            out.gap(Gap.FILL_NOT_RELEASED, f"{table} {(wanted.pop(k).get('gene') or '').strip()}")
    out_lines = [lines[0]]
    seen: set[tuple[str, ...]] = set()
    for line in lines[1:]:
        if not line.strip():
            continue
        values = next(csv.reader([line]))
        row = dict(zip(header, values))
        fill = wanted.get(addition_key(table, row))
        if fill is None:
            out_lines.append(line)
            continue
        seen.add(addition_key(table, row))
        for col in filled:
            # An empty cell in the fills file fills nothing, and so never collides with what the panel wrote: one
            # file fills `ref` on every line of a two-gene panel and `requires_callable` on the gene whose lines
            # lack it, without restating the value the other gene's lines already carry.
            if not (fill.get(col) or "").strip():
                continue
            if (row.get(col) or "").strip():
                raise Refused([f"{path}: {' '.join(addition_key(table, row))} already has {col}="
                               f"{row[col]!r} in {table}; a fill writes only where the panel wrote nothing"])
            values[header.index(col)] = (fill.get(col) or "").strip()
            out.gap(Gap.PANEL_FILL, f"{table} {col}")
        buf = io.StringIO(newline="")
        csv.writer(buf, lineterminator=LINE_END).writerow(values)
        out_lines.append(buf.getvalue())
    missing = sorted(k for k in wanted if k not in seen)
    if missing:
        raise Refused([f"{path}: {' '.join(k)} fills no line of {table}" for k in missing])
    return "".join(out_lines).encode("utf-8")


def with_additions(folder: Path, table: str, carried: bytes, genes: set[str] | None, out: Export) -> bytes:
    """The carried table with `panel_additions/<table>.csv` appended: definitions the pulled panel never had.

    A module cannot grow a definition any other way. The seed is the panel as pulled and nothing edits it, and
    `curate seed --add` adds a table the seed lacks, never a line to a table it has — so an allele a pair names and
    the panel never defined (statin_response's SLCO1B1 `*48`, CYP2C9 `*6`) had nowhere to live. These lines are ours,
    they live in one directory with their sources beside them, and git shows when each arrived.

    The additions carry the seed table's own header, and a line whose key the carried table already holds is refused
    rather than appended: an addition adds what is missing and never restates or overrides what the panel said."""
    path = folder / ADDITIONS / table
    if not path.is_file():
        return carried
    text = carried.decode("utf-8")
    lines = text.splitlines(keepends=True)
    header = next(csv.reader([lines[0]])) if lines else []
    with path.open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        own = list(reader.fieldnames or [])
        added = list(reader)
    if own != header:
        raise Refused([f"{path}: its header is not {table}'s ({', '.join(header)})"])
    if table not in ADDITION_KEYS:
        raise Refused([f"{path}: {table} takes no additions"])
    held = {addition_key(table, dict(zip(header, next(csv.reader([line]))))) for line in lines[1:] if line.strip()}
    clash = sorted(k for k in (addition_key(table, r) for r in added) if k in held)
    if clash:
        raise Refused([f"{path}: {' '.join(k)} is already in {table}; an addition never restates or overrides a "
                       "line the panel carried" for k in clash])
    gi = header.index("gene") if "gene" in header else None
    kept = [r for r in added if genes is None or gi is None or (r.get("gene") or "").strip() in genes]
    for r in kept:
        out.gap(Gap.PANEL_ADDITION, f"{table} {' '.join(addition_key(table, r))}")
    if not kept:
        return carried
    buf = io.StringIO(newline="")
    w = csv.writer(buf, lineterminator=LINE_END)
    w.writerows([[r.get(c, "") for c in header] for r in kept])
    tail = text if text.endswith(("\r\n", "\n")) or not text else text + LINE_END
    return (tail + buf.getvalue()).encode("utf-8")


def release_drugs(folder: Path) -> list[str] | None:
    """vocab.yaml's release_drugs, lower-cased; None when the module has no vocabulary or the vocabulary no list."""
    path = folder / "vocab.yaml"
    if not path.is_file():
        return None
    rd = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("release_drugs")
    return None if rd is None else sorted({str(x).strip().lower() for x in rd})


def waiting_drugs(folder: Path) -> set[str]:
    """vocab.yaml's waiting_drugs: drugs whose rows are checked and left out of this release, said in the counts."""
    path = folder / "vocab.yaml"
    if not path.is_file():
        return set()
    wd = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("waiting_drugs")
    return {str(x).strip().lower() for x in wd or []}


READER_COLUMNS = ("phenotype", "conclusion", "conclusion_lay", "conclusion_concise")
# A report prints these cells as plain text, so Markdown in one reaches a reader as literal marks: "**The study's
# result cannot be lined up**" stood in 62 bones lines and 3 statin lines on 2026-12-23 until a review saw it.
MARKDOWN = re.compile(r"\*\*|__|(?<![\w*])\*(?=\S)[^*\n]+(?<=\S)\*(?![\w*])|`|^#{1,6} |\[[^\]]+\]\([^)]+\)", re.M)


def markdown_in_reader_text(text: str, table: str) -> list[str]:
    """Each column a reader meets that carries Markdown marks, once per column with a count and one example."""
    rows = list(csv.DictReader(io.StringIO(text)))
    out = []
    for col in READER_COLUMNS:
        hit = [r for r in rows if col in r and MARKDOWN.search(r[col] or "")]
        if hit:
            first = hit[0]
            where = first.get("rsid") or " ".join(first.get(c, "") for c in ("gene", "haplotype_a", "haplotype_b"))
            mark = MARKDOWN.search(first[col]).group(0)
            out.append(f"{table} {col}: {len(hit)} line(s) carry Markdown, which a report prints literally "
                       f"(first: {where.strip()}, {mark!r})")
    return out


def released_lines(header: list[str], seed: list[list[str]], drows: dict[str, tuple[Path, dict]], release: list[str],
                   out: Export) -> tuple[list[list[str]], set[str]]:
    """The seed's diplotypes.csv lines a release writes: each line of a listed drug, and each drug-less (phenotype)
    line of a gene a listed drug uses; the genes those are. Each line left out is counted by drug, or by gene for a
    phenotype line. A curated row of a drug in neither list is refused: `curate check rows` already fails
    it. A row of a waiting drug never reaches here: the caller left it out and counted it."""
    stray = sorted(stem for stem, (_, r) in drows.items() if r["verdict"] != "dropped" and str(r["drug"]) not in release)
    if stray:
        raise Refused([f"{s}: its drug is not in vocab.yaml release_drugs ({', '.join(release)})" for s in stray])
    gi, di = header.index("gene"), header.index("drug")
    genes = {line[gi] for line in seed if line[di].strip().lower() in release}
    genes |= {str(r["diplotype"]["gene"]) for _, r in drows.values() if r["verdict"] != "dropped"}
    kept = []
    for line in seed:
        drug = line[di].strip().lower()
        if drug in release or (not drug and line[gi] in genes):
            kept.append(line)
        else:
            out.gap(Gap.NOT_RELEASED, f"diplotypes.csv {drug or line[gi] + ' phenotype'}")
    return kept, genes


def released_pharm_lines(header: list[str], seed: list[list[str]], prows: dict[str, tuple[Path, dict]],
                         release: list[str], out: Export) -> list[list[str]]:
    """The seed's pharm_variants.csv lines a release writes: each line of a listed drug. Each line left out is counted
    by drug. A curated row of a drug in neither list is refused, as `curate check rows` already fails it; a row of a
    waiting drug never reaches here."""
    stray = sorted(stem for stem, (_, r) in prows.items() if r["verdict"] != "dropped" and str(r["drug"]) not in release)
    if stray:
        raise Refused([f"{s}: its drug is not in vocab.yaml release_drugs ({', '.join(release)})" for s in stray])
    di = header.index("drug")
    kept = []
    for line in seed:
        if line[di].strip().lower() in release:
            kept.append(line)
        else:
            out.gap(Gap.NOT_RELEASED, f"{PHARM_TABLE} {line[di].strip().lower()}")
    return kept


def pharm_lines(row: dict, ctx: _Context) -> list[dict[str, str]]:
    """One pharm_variants.csv line per `calls` entry of a pharm-variant row (docs/FORMATS.md). The citation is the
    row's anchor study, else its first: the format's line cites one work."""
    d = row["pharm_variant"]
    trait_id = ctx.trait_ids.get(row.get("trait"), ctx.trait_ids.get(None))
    studies = [s for s in row.get("studies") or [] if isinstance(s, dict) and s.get("note") in ctx.heads]
    cited = next((s for s in studies if s.get("role") == "anchor"), studies[0] if studies else None)
    head = ctx.heads[cited["note"]] if cited else {}
    pmid, doi = head.get("pmid"), head.get("doi")
    lines = []
    for e in row["calls"]:
        callable_ = e.get("requires_callable")
        lines.append({
            "rsid": str(d["rsid"]), "gene": str(d["gene"]), "genotype": str(e["genotype"]), "drug": row["drug"],
            "requires_callable": "" if callable_ is None else "true" if callable_ else "false",
            "phenotype_category": str(e["phenotype_category"]), "annotation_id": str(e.get("annotation_id") or ""),
            "response": " ".join(str(e.get("response") or "").split()),
            "evidence_level": str(e.get("evidence_level") or ""),
            "pmid": str(pmid) if pmid else ("NONE" if doi else ""), "doi": str(doi) if doi else "",
            "trait_efo_id": trait_id or "",
            "conclusion": " ".join(str(e["conclusion"]).split()),
            "conclusion_concise": " ".join(str(e["phenotype"]).split()),
        })
    return lines


def pharm_variants_table(header: list[str], seed: list[list[str]], prows: dict[str, tuple[Path, dict]],
                         ctx: _Context | None, out: Export) -> str:
    """The seed's pharm_variants.csv with each curated (rsid, drug) in place of every seed line for it, whatever its
    genotype, kind of effect or annotation: the row is the whole claim for that place and drug. A place and drug the
    seed lacks goes after the seed, sorted."""
    built: dict[tuple[str, str], list[list[str]]] = {}
    for _stem, (_, row) in sorted(prows.items()):
        k = (str(row["pharm_variant"]["rsid"]), str(row["drug"]).strip().lower())
        if row["verdict"] == "dropped":
            out.counts["dropped"] += 1
            built[k] = []
            continue
        out.counts[row["verdict"]] += row["verdict"] != "added"
        assert ctx is not None
        built[k] = [_as_line(x, header, PHARM_TABLE) for x in pharm_lines(row, ctx)]
    ri, di = header.index("rsid"), header.index("drug")
    lines: list[list[str]] = []
    placed: set[tuple[str, str]] = set()
    for line in seed:
        k = (line[ri].strip(), line[di].strip().lower())
        if k not in built:
            lines.append(line)
            out.counts["seed pharm-variant lines kept"] += 1
        elif k not in placed:
            placed.add(k)
            lines += built[k]
    for k in sorted(set(built) - placed):
        lines += built[k]
        out.counts["added"] += bool(built[k])
    out.counts[f"{PHARM_TABLE} lines"] = len(lines)
    return render(header, lines)


def lines_of_genes(raw: bytes, genes: set[str], table: str, out: Export) -> bytes:
    """A carried table's header and its lines whose gene column a released drug uses, each line's bytes as the seed
    has them."""
    text = raw.decode("utf-8")
    lines = text.splitlines(keepends=True)
    if not lines:
        return raw
    gi = next(csv.reader([lines[0]])).index("gene")
    kept = [lines[0]]
    for line in lines[1:]:
        gene = next(csv.reader([line]))[gi]
        if gene in genes:
            kept.append(line)
        else:
            out.gap(Gap.NOT_RELEASED, f"{table} {gene}")
    return "".join(kept).encode("utf-8")


def diplotype_lines(row: dict, ctx: _Context) -> list[dict[str, str]]:
    """One diplotypes.csv line per context entry of a diplotype row (docs/FORMATS.md)."""
    d = row["diplotype"]
    a, b = sorted((str(d["haplotype_a"]), str(d["haplotype_b"])))
    group = ctx.groups.get(row["group"], {})
    trait_id = ctx.trait_ids.get(row.get("trait"), ctx.trait_ids.get(None))
    lines = []
    for e in row["contexts"]:
        strength = e["recommendation_strength"]
        lines.append({
            "gene": str(d["gene"]), "haplotype_a": a, "haplotype_b": b, "trait_efo_id": trait_id or "",
            "direction": e["state"], "phenotype": row["phenotype_call"]["phenotype"],
            "conclusion": " ".join(str(e["conclusion"]).split()), "conclusion_concise": " ".join(str(e["phenotype"]).split()),
            "drug": row["drug"], "response": " ".join(str(e.get("response") or "").split()),
            "recommendation_strength": "no_recommendation" if strength == "none" else strength,
            "clinical_context": ctx.vocab.clinical_contexts[e["clinical_context"]]["exports"],
            "category": str(group.get("category") or ""),
        })
    return lines


def diplotypes_table(header: list[str], seed: list[list[str]], drows: dict[str, tuple[Path, dict]],
                     ctx: _Context | None, out: Export) -> str:
    """The seed's diplotypes.csv with each curated (gene, pair, drug) in place of every seed line for it, whatever its
    context: the row is the whole claim for that pair and drug. A line naming no drug (the pair's phenotype) is kept;
    a pair and drug the seed lacks goes after the seed, sorted."""
    def key(gene: str, a: str, b: str, drug: str) -> tuple[str, str, str, str]:
        return (gene, *sorted((a, b)), drug.strip().lower())
    built: dict[tuple[str, str, str, str], list[list[str]]] = {}
    for stem, (_, row) in sorted(drows.items()):
        if row["verdict"] == "dropped":
            out.counts["dropped"] += 1
            built[key(str(row["diplotype"]["gene"]), str(row["diplotype"]["haplotype_a"]),
                      str(row["diplotype"]["haplotype_b"]), str(row["drug"]))] = []
            continue
        out.counts[row["verdict"]] += row["verdict"] != "added"
        assert ctx is not None
        new = diplotype_lines(row, ctx)
        built[key(new[0]["gene"], new[0]["haplotype_a"], new[0]["haplotype_b"], new[0]["drug"])] = \
            [_as_line(x, header, "diplotypes.csv") for x in new]
    gi, ai, bi, di = (header.index(c) for c in ("gene", "haplotype_a", "haplotype_b", "drug"))
    lines: list[list[str]] = []
    placed: set[tuple[str, str, str, str]] = set()
    for line in seed:
        k = key(line[gi], line[ai], line[bi], line[di])
        if not line[di].strip() or k not in built:
            lines.append(line)
            out.counts["seed diplotype lines kept"] += 1
        elif k not in placed:
            placed.add(k)
            lines += built[k]
    for k in sorted(set(built) - placed):
        lines += built[k]
        out.counts["added"] += bool(built[k])
    if ctx is not None and ctx.vocab.phenotype_text:
        lay_text(header, lines, ctx, out)
    out.counts["diplotypes.csv lines"] = len(lines)
    return render(header, lines)


def lay_text(header: list[str], lines: list[list[str]], ctx: _Context, out: Export) -> None:
    """The reader's words for every line that names no drug, from the module vocabulary's `phenotypes`.

    Such a line carries the panel's own text (`CYP2C9 *1/*2: Intermediate Metabolizer`): an internal pair code, and a
    technical word where a reader needs a sentence. The panel's text stays in `conclusion`, which is the detailed
    register and what another tool reads; the module's own words go into `conclusion_lay` and `conclusion_concise`,
    which 0.11 defines as the same claim written for a lay reader and for a table cell. Nothing is overwritten.

    A module that writes these words writes them for every phenotype its drug-less lines carry: a half-written set is
    how a reader meets the bare word anyway, so a phenotype without them is refused."""
    di, pi = header.index("drug"), header.index("phenotype")
    lay, concise = header.index("conclusion_lay"), header.index("conclusion_concise")
    missing = sorted({line[pi] for line in lines if not line[di].strip() and line[pi] not in ctx.vocab.phenotype_text})
    if missing:
        raise Refused([f"vocab.yaml phenotypes: {p!r} writes no conclusion for the reader, and {ctx.module}'s "
                       "diplotypes.csv has a line of that phenotype naming no drug" for p in missing])
    gi = header.index("gene")
    genes = {line[gi] for line in lines}
    wrong: Counter[str] = Counter()
    for line in lines:
        if line[di].strip():
            continue
        text = ctx.vocab.phenotype_text.get(f"{line[gi]}\t{line[pi]}") or ctx.vocab.phenotype_text[line[pi]]
        # a label two genes share once put CYP2C9's sentence on 368 SLCO1B1 lines: words that name another gene
        # of this table are refused, and the phenotype's `genes:` map gives each gene its own
        named = sorted(g for g in genes - {line[gi]}
                       if re.search(rf"\b{re.escape(g)}\b", text["conclusion"] + " " + text["headline"]))
        if named:
            wrong[f"{line[pi]!r} on a {line[gi]} line names {', '.join(named)}"] += 1
            continue
        line[lay] = " ".join(text["conclusion"].split())
        line[concise] = " ".join(text["headline"].split())
        out.gap(Gap.PHENOTYPE_TEXT, line[pi])
    if wrong:
        raise Refused([f"vocab.yaml phenotypes: the reader's words for {w} ({n} line(s)): write that gene's own "
                       "under the phenotype's genes:" for w, n in sorted(wrong.items())])


def _fmt_or(x: float) -> str:
    """An odds ratio to three decimals, trailing zeros cut to two (1.10, 1.028, 0.96)."""
    s = f"{x:.3f}".rstrip("0")
    return s if len(s.split(".")[1]) >= 2 else f"{x:.2f}"


def _seed_values(line: list[str], header: list[str], sv: dict, out: Export) -> list[str]:
    """A kept seed line's headline as `<prefix>: k E (x× odds/copy)` (`<prefix>: 0 E copies` with no copy) and, after its conclusion's first sentence, the
    odds ratio per copy, from the line's own effect (vocab.yaml seed_values). No P value: that is in the study details, and
    a reader's text carries none. A line without an odds ratio and its allele keeps its words and is counted."""
    get = {k: line[header.index(k)] for k in ("rsid", "genotype", "effect_allele", "effect_size", "effect_measure")}
    e, m = get["effect_allele"], get["effect_measure"]
    try:
        x = float(get["effect_size"])
    except ValueError:
        x = None
    if m != "OR" or not e or x is None:
        out.gap(Gap.SEED_VALUES_NONE, get["rsid"])
        return line
    k = get["genotype"].split("/").count(e)
    line = list(line)
    line[header.index("phenotype")] = (f"{sv['prefix']}: 0 {e} copies" if k == 0 else  # the estimate stays in the text
                                       f"{sv.get('higher' if x > 1 else 'lower', sv['prefix'])}: {k} {e} ({_fmt_or(x)}× odds/copy)")
    ci = header.index("conclusion")
    text = line[ci]
    sentence = f" In the study, each copy of {e} went with {_fmt_or(x)} times the odds of {sv['outcome']}."
    cut = text.find(". ")
    line[ci] = text[:cut + 1] + sentence + text[cut + 1:] if cut >= 0 else text + sentence
    out.counts["seed values written"] += 1
    return line


def write(result: Export, out_dir: Path, sources_dir: Path) -> None:
    """The two tables into `out_dir`; quote_sources.csv and heritability.csv into `sources_dir` (the module folder,
    outside spec/, which the compiler reads)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    if result.variants is not None and result.studies is not None:
        (out_dir / "variants.csv").write_text(result.variants, encoding="utf-8", newline="")
        (out_dir / "studies.csv").write_text(result.studies, encoding="utf-8", newline="")
    if result.diplotypes is not None:
        (out_dir / "diplotypes.csv").write_text(result.diplotypes, encoding="utf-8", newline="")
    if result.pharm_variants is not None:
        (out_dir / PHARM_TABLE).write_text(result.pharm_variants, encoding="utf-8", newline="")
    elif result.pharm_empty:
        (out_dir / PHARM_TABLE).unlink(missing_ok=True)
    for name, text in sorted(result.carried.items()):
        (out_dir / name).write_bytes(text)
    sources_dir.mkdir(parents=True, exist_ok=True)
    (sources_dir / QUOTE_SOURCES).write_text(result.quote_sources, encoding="utf-8", newline="")
    (sources_dir / HERITABILITY).write_text(result.heritability, encoding="utf-8", newline="")
