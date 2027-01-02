"""`curate check alleles`: each row's alleles held against the variant's GRCh38 record and its 1000 Genomes European
frequencies (ROADMAP RM18), the check the curator scripted by hand for every new source table.

A row's effect allele is its effect's, else its anchor study's. Failures: an allele the record does not hold, on either
strand (`rule`); an effect allele whose complement alone is in the record (`rule`); an A/T or C/G
pair at a European frequency between 0.4 and 0.6 without `strand_unconfirmed` (`rule`). A record that could not be read
(no network, an rsid Ensembl does not know) is unknown, never a pass (`no_record`). Each record is read once and kept, trimmed, at
<cache>/ensembl-curate/<rsid>.json; <cache>/ensembl/ is another tool's folder, read where it already holds a record
and never written to."""

from __future__ import annotations

import csv
import json
import re
import urllib.error
from pathlib import Path
from typing import Callable

import yaml

from .assembly import (Build, assemblies_root, bases_in_one_pass, builds, chromosome_of, contig_names, held_as, left_aligned,
                       stretches)
from .check import RSID, Finding, Kind, module_names

ENSEMBL = "https://rest.ensembl.org/variation/human/{rsid}?pops=1;content-type=application/json"
ENSEMBL_BATCH = "https://rest.ensembl.org/variation/homo_sapiens?pops=1"  # POST {"ids": [...]}, at most 200
DBSNP = "https://api.ncbi.nlm.nih.gov/variation/v0/refsnp/{number}"
GNOMAD = "https://gnomad.broadinstitute.org/api"  # POST a GraphQL query, one variant each
EUR = "1000GENOMES:phase_3:EUR"
COMPLEMENT = str.maketrans("ACGT", "TGCA")
PALINDROMES = ({"A", "T"}, {"C", "G"})


def _trim(raw: dict) -> dict | None:
    maps = [m for m in raw.get("mappings") or [] if m.get("assembly_name") == "GRCh38"]
    if not maps:
        return None
    return {"alleles": maps[0]["allele_string"].split("/"),
            "eur": {p["allele"]: p["frequency"] for p in raw.get("populations") or [] if p.get("population") == EUR}}


def _ours(cache: Path, rsid: str) -> Path:
    """Where this command keeps a record. Its own folder, because `<cache>/ensembl/` is shared: another tool keeps
    Ensembl's whole answer there under the same names, and we keep a trimmed one. Reading both shapes was the first
    half of the fix; not writing into the other tool's folder is the second, since our trimmed file in a name it
    expects to hold a whole answer breaks it exactly as its whole answer broke us (RM30)."""
    return cache / "ensembl-curate" / f"{rsid}.json"


def _shared(cache: Path, rsid: str) -> Path:
    """The shared folder, read only. Whatever is already there stays useful, so this costs no re-fetching."""
    return cache / "ensembl" / f"{rsid}.json"


def prefetch(rsids: list[str], cache: Path, post: Callable[[str, bytes], bytes] | None) -> None:
    """The records not yet kept, read 200 at a time from Ensembl's batch endpoint; a failed batch leaves its records
    unread, for record() to try one by one (and report unknown if that fails too)."""
    if post is None:
        return
    todo = sorted({r for r in rsids if not _ours(cache, r).is_file() and not _shared(cache, r).is_file()})
    for i in range(0, len(todo), 200):
        try:
            got = json.loads(post(ENSEMBL_BATCH, json.dumps({"ids": todo[i:i + 200]}).encode()))
        except (urllib.error.URLError, TimeoutError, OSError, ValueError):
            continue
        for rsid, raw in sorted(got.items()):
            rec = _trim(raw)
            if rec is not None:
                path = _ours(cache, rsid)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(json.dumps(rec, sort_keys=True))


def record(rsid: str, cache: Path, get: Callable[[str], bytes]) -> dict | None:
    """The variant's GRCh38 alleles and 1000 Genomes European allele frequencies, {"alleles": [...], "eur": {...}}; None
    when it cannot be read (the network, or an rsid the record does not hold)."""
    path = _ours(cache, rsid)
    kept_path = path if path.is_file() else _shared(cache, rsid)
    if kept_path.is_file():
        kept = json.loads(kept_path.read_text())
        if "alleles" in kept:
            return kept
        # The cache is shared, and another tool keeps Ensembl's whole answer under the same name. Read it as what
        # it is rather than crash on a missing key (66 of statin_response's 113 panel records were of that shape):
        # the same record, untrimmed. A record with no GRCh38 mapping stays unknown, never a pass.
        return _trim(kept) if "mappings" in kept else None
    try:
        raw = json.loads(get(ENSEMBL.format(rsid=rsid)))
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        return None
    rec = _trim(raw)
    if rec is None:
        return None
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rec, sort_keys=True))
    return rec


def dbsnp_letters(rsid: str, cache: Path, get: Callable[[str], bytes]) -> dict | None:
    """The single-letter versions dbSNP lists for a place on GRCh38, {"ref": "G", "alleles": ["A", "G", "T"]}; None when it
    cannot be read or the place is not one single letter. Kept at <cache>/dbsnp-curate/<rsid>.json.

    Ensembl's record can lack a rare version that dbSNP lists: at rs1216169538 and rs761033063, which define CYP2C9 *23
    and *38, Ensembl read G/T on 2027-01-02 where dbSNP listed G/A/T and G/A/C/T."""
    path = cache / "dbsnp-curate" / f"{rsid}.json"
    if path.is_file():
        return json.loads(path.read_text())
    try:
        raw = json.loads(get(DBSNP.format(number=rsid.removeprefix("rs"))))
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        return None
    for place in (raw.get("primary_snapshot_data") or {}).get("placements_with_allele") or []:
        traits = (place.get("placement_annot") or {}).get("seq_id_traits_by_assembly") or []
        if not any(str(t.get("assembly_name", "")).startswith("GRCh38") and t.get("is_chromosome") for t in traits):
            continue
        spdi = [a["allele"]["spdi"] for a in place.get("alleles") or [] if "spdi" in (a.get("allele") or {})]
        refs = {x["deleted_sequence"] for x in spdi}
        letters = {x["inserted_sequence"] for x in spdi}
        if len(refs) != 1 or not all(x in {"A", "C", "G", "T"} for x in refs | letters):
            return None
        kept = {"ref": refs.pop(), "alleles": sorted(letters)}
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(kept, sort_keys=True))
        return kept
    return None


def _effect_allele(row: dict) -> str | None:
    e = row.get("effect") if isinstance(row.get("effect"), dict) else {}
    if e.get("effect_allele"):
        return str(e["effect_allele"])
    anchor = next((s for s in row.get("studies") or [] if isinstance(s, dict) and s.get("role") == "anchor"), {})
    return str(anchor["effect_allele"]) if anchor.get("effect_allele") else None


def _flags(row: dict) -> set[str]:
    return {str(f.get("token", "")) for f in row.get("flags") or [] if isinstance(f, dict)}


def _trim_pair(a: str, b: str) -> frozenset[str]:
    """Two alleles with their shared leading, then trailing, bases taken off, '-' for nothing left: the VCF form
    (A/AC) and Ensembl's (-/C, or a repeat run) of one indel trim to the same pair."""
    a, b = a.replace("-", ""), b.replace("-", "")
    while a and b and a[0] == b[0]:
        a, b = a[1:], b[1:]
    while a and b and a[-1] == b[-1]:
        a, b = a[:-1], b[:-1]
    return frozenset({a or "-", b or "-"})


def _is_indel(gt: list[str]) -> bool:
    """The row's own pair names an indel (a base string longer than one, or '-'). Judged on the row alone: a SNP row at
    a site whose record also holds an indel allele keeps its strand and palindrome checks."""
    return len(set(gt)) == 2 and any(len(x) > 1 or x == "-" for x in gt)


def _indel_matches(gt: list[str], record_alleles: list[str]) -> bool:
    """The row's pair, trimmed, equals some pair of the record's alleles, trimmed. Strand is not judged for an indel:
    a repeat run reads the same either way often enough that a mismatch here means a different variant."""
    want = _trim_pair(*sorted(set(gt)))
    rec = sorted(set(record_alleles))
    return any(_same_indel(_trim_pair(x, y), want) for i, x in enumerate(rec) for y in rec[i + 1:])


def _same_indel(p: frozenset[str], q: frozenset[str]) -> bool:
    """The same pair, or the same insertion within a repeat written at another offset: one inserted sequence a
    rotation of the other (ATTTA and TAATT in ...ATTTAATT...)."""
    if p == q:
        return True
    if "-" not in p or "-" not in q:
        return False
    (x,), (y,) = p - {"-"}, q - {"-"}
    return len(x) == len(y) and y in x + x


COMMON = 0.01  # a European allele frequency above which a row must list the allele


def row_findings(row: dict, rec: dict | None, module: str, path: Path) -> list[Finding]:
    """The findings for one row, given its record (None: unknown)."""
    rsid = str(row.get("rsid", path.stem))
    if rec is None:
        return [Finding(Kind.NO_RECORD, module, path, "rsid", f"{rsid}: no GRCh38 record could be read: unknown")]
    alleles = set(rec["alleles"])
    out = [Finding(Kind.ROW, module, path)]
    gt = sorted({a for g in row.get("genotypes") or [] for a in str(g.get("genotype", "")).split("/") if a})
    if _is_indel(gt):
        if not _indel_matches(gt, rec["alleles"]):
            out.append(Finding(Kind.RULE, module, path, "genotypes",
                               f"indel {'/'.join(gt)} is in no pair of the record ({'/'.join(rec['alleles'])}), its shared "
                               f"bases trimmed"))
        return out
    for a in gt:
        if a not in alleles:
            strand = (f", its complement {a.translate(COMPLEMENT)} is: printed on the reverse strand, or a version the record lacks"
                      if len(a) == 1 and a.translate(COMPLEMENT) in alleles else "")
            out.append(Finding(Kind.RULE, module, path, "genotypes",
                               f"allele {a} is not in the record ({'/'.join(rec['alleles'])}){strand}"))
    eur = {a: f for a, f in (rec.get("eur") or {}).items() if len(a) == 1}
    top = sorted(eur, key=lambda a: (-eur[a], a))[:2]  # a third allele no study tested rightly gets no result
    common = sorted(a for a in top if eur[a] > COMMON and a not in gt)
    if gt and common:  # a European genome carrying it gets no result from this row (module seat, 47f03588, 650672557)
        out.append(Finding(Kind.RULE, module, path, "genotypes",
                           f"{', '.join(f'{a} at {rec['eur'][a]:.2f}' for a in common)} in 1000 Genomes Europeans is in no "
                           f"genotype of the row ({'/'.join(gt)})"))
    e = _effect_allele(row)
    if e is not None and e not in alleles:
        if len(e) == 1 and e.translate(COMPLEMENT) in alleles:
            out.append(Finding(Kind.RULE, module, path, "effect.effect_allele",
                               f"{e} is not in the record ({'/'.join(rec['alleles'])}), its complement {e.translate(COMPLEMENT)} is: "
                               f"printed on the reverse strand, or a version the record lacks"))
        else:
            out.append(Finding(Kind.RULE, module, path, "effect.effect_allele", f"{e} is not in the record ({'/'.join(rec['alleles'])})"))
    pair = set(gt)
    if e is not None and pair in PALINDROMES and e in rec["eur"] and 0.4 <= rec["eur"][e] <= 0.6 \
            and "strand_unconfirmed" not in _flags(row):
        out.append(Finding(Kind.RULE, module, path, "flags",
                           f"{'/'.join(sorted(pair))} reads the same on either strand and {e} is at {rec['eur'][e]:.2f} in "
                           f"1000 Genomes Europeans: flag strand_unconfirmed"))
    return out


def panel_lines(module_dir: Path) -> list[tuple[str, str, str, str, Path]]:
    """Every (gene, haplotype, rsid, file) a panel's haplotype table defines, for the alleles a diplotype row names.

    A diplotype row carries no rsid, so `check_alleles` had nothing to look up and answered `no_record` for every one
    of them — correctly unknown, and useless (curator, 653157777). The sites are in the panel's own `haplotypes.csv`:
    each line names the haplotype, the site by rsid, and the base that defines it there. Those are checkable against
    the same Ensembl records every variant row is checked against."""
    for d in ("seed", "spec"):
        hap = module_dir / d / "haplotypes.csv"
        if hap.is_file():
            with hap.open(encoding="utf-8", newline="") as fh:
                return [((r.get("gene") or "").strip(), (r.get("haplotype_name") or "").strip(),
                         (r.get("rsid") or "").strip(), (r.get("allele") or "").strip(), hap)
                        for r in csv.DictReader(fh) if (r.get("rsid") or "").strip()]
    return []


def fill_findings(folder: Path, module: str) -> list[tuple[str, Finding | tuple[str, str, str]]]:
    """Every reference base `panel_additions/fills/haplotypes.csv` writes, as (rsid, (where, gene, base)) to check.

    A fill is a value we authored into a cell the pulled panel left empty, and the rule that makes it honest is that
    a different source checks it. The source it comes from is CPIC's reference-allele line; the source that checks it
    is the genome. **Agreement among the panel's own lines is not a safety property**: at rs3758581 all four
    haplotype lines carry `G` and GRCh38 carries `A`, so a rule reading only the panel would have written the wrong
    base with every line agreeing (curator, 653501158; module seat, 653500833)."""
    path = folder / "panel_additions" / "fills" / "haplotypes.csv"
    if not path.is_file():
        return []
    out: list[tuple[str, tuple[str, str, str]]] = []
    with path.open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            rsid, ref = (r.get("rsid") or "").strip(), (r.get("ref") or "").strip()
            if rsid and ref:
                out.append((rsid, (f"{(r.get('gene') or '').strip()} {(r.get('haplotype_name') or '').strip()} {rsid}",
                                   (r.get("gene") or "").strip(), ref)))
    return out


def _deleted_sequences(alleles: list[str]) -> set[str]:
    """The bases each deletion in the record removes: for a record spelled as the whole reference against a shorter
    allele sharing its start (`AA/A`, `AATGGAAAGAAATGGAA/AATGGAA`), what is left after the shared prefix.

    A panel writes the deleted bases, which is what VCF and PharmVar write; Ensembl writes the whole reference. Both
    describe the same event, and holding one against the other as if they were plain bases calls a correct fill
    contradicted (RM30: it did, on CYP2C9's two deletion anchors, until 2026-12-23). The match stays exact — one
    letter out and the fill still fails — so this reads the record's own spelling rather than loosening the check."""
    if not alleles:
        return set()
    reference = alleles[0]
    return {reference[len(alt):] for alt in alleles[1:]
            if 0 < len(alt) < len(reference) and reference.startswith(alt)}


def _repeated_sequences(alleles: list[str]) -> set[str]:
    """The stretch each insertion in the record repeats: for a record spelled as the reference against a longer
    allele that is the reference plus whole copies of a stretch the reference itself ends with (`CAC/CACAC`,
    `CC/CCC`), that stretch (`AC`, `C`).

    The mirror of `_deleted_sequences`. A panel's reference line at such a place writes the stretch that a rare
    version repeats; Ensembl writes the place with its neighbouring letters. Five frozen `*1` lines of CYP2D6 failed
    for that alone (the curator, 2026-12-27). The match stays exact: the stretch must end the reference and the
    added letters must be whole copies of it, so one letter out still fails."""
    if not alleles:
        return set()
    reference = alleles[0]
    out: set[str] = set()
    for alt in alleles[1:]:
        if len(alt) <= len(reference) or not alt.startswith(reference):
            continue
        added = alt[len(reference):]
        for size in range(1, len(added) + 1):
            unit = added[:size]
            if len(added) % size == 0 and unit * (len(added) // size) == added and reference.endswith(unit):
                out.add(unit)
    return out


def filled_ref_findings(where: str, ref: str, rec: dict | None, module: str, path: Path) -> list[Finding]:
    """One filled reference base against its site's GRCh38 record (None: unknown, never a pass)."""
    if rec is None:
        return [Finding(Kind.NO_RECORD, module, path, where,
                        f"the filled reference base {ref} could not be checked: no GRCh38 record: unknown")]
    actual = rec["alleles"][0] if rec["alleles"] else ""
    if ref == actual or ref in _deleted_sequences(rec["alleles"]) or ref in _repeated_sequences(rec["alleles"]):
        return [Finding(Kind.ROW, module, path, where)]
    return [Finding(Kind.RULE, module, path, where,
                    f"the filled reference base {ref} is not GRCh38's at that site ({actual}; the record reads "
                    f"{'/'.join(rec['alleles'])}): a fill is checked by the genome, never by the panel agreeing "
                    "with itself")]


def panel_references(module_dir: Path) -> dict[tuple[str, str, str], str]:
    """The reference base of each (gene, haplotype, rsid): the panel line's own where it has one, else the one its fill
    writes, which `filled_ref_findings` holds against the genome."""
    out: dict[tuple[str, str, str], str] = {}
    for path in (module_dir / "panel_additions" / "fills" / "haplotypes.csv",
                 *[module_dir / d / "haplotypes.csv" for d in ("seed", "spec") if (module_dir / d / "haplotypes.csv").is_file()][:1]):
        if path.is_file():
            with path.open(encoding="utf-8", newline="") as fh:
                for r in csv.DictReader(fh):
                    key = tuple((r.get(k) or "").strip() for k in ("gene", "haplotype_name", "rsid"))
                    if key[2] and (r.get("ref") or "").strip():
                        out[key] = r["ref"].strip()
    return out


def haplotype_findings(gene: str, name: str, rsid: str, allele: str, rec: dict | None, module: str, path: Path,
                       ref: str = "", second: Callable[[], dict | None] = lambda: None) -> list[Finding]:
    """One haplotype line against its site's GRCh38 record (None: unknown). A letter Ensembl's record lacks is looked
    for in dbSNP (`second`) too, and passes there only when the line's reference base `ref` is the one dbSNP reads on
    the forward strand: where a place has all four letters, the letter alone would pass on either strand."""
    where = f"{gene} {name} {rsid}"
    if rec is None:
        return [Finding(Kind.NO_RECORD, module, path, where, f"no GRCh38 record could be read: unknown")]
    out = [Finding(Kind.ROW, module, path, where)]
    if not allele:
        return out  # a line naming no base claims nothing about the site; the panel check reads its reference
    if allele in set(rec["alleles"]) or allele in _deleted_sequences(rec["alleles"]):
        return out  # a deletion: the panel writes the bases removed, the record the whole reference (RM30)
    if allele in _repeated_sequences(rec["alleles"]):
        return out  # an insertion: the panel writes the stretch that repeats, the record its neighbours too
    said = f"the defining base {allele} is not in the record ({'/'.join(rec['alleles'])})"
    if len(allele) == 1:
        if allele.translate(COMPLEMENT) in set(rec["alleles"]):
            said += (f", its complement {allele.translate(COMPLEMENT)} is: printed on the reverse strand, or a version the "
                     "record lacks")
        if not ref:
            said += "; dbSNP was not asked, since the line has no reference base to settle the strand"
        else:
            other = second()
            if other is None:
                said += "; dbSNP could not be read"
            elif allele in other["alleles"] and ref == other["ref"]:
                return out
            else:
                said += f"; dbSNP reads {'/'.join(other['alleles'])} with reference {other['ref']}, the line {ref}"
    out.append(Finding(Kind.RULE, module, path, where, said))
    return out


def seed_rows(module_dir: Path, curated: set[str]) -> list[tuple[dict, Path]]:
    """The frozen seed's variants no row replaces, each as the fields the check reads: its genotypes, its effect allele,
    and its flags (the seed's `strand_ambiguous` read as `strand_unconfirmed`). The path names the seed line's rsid."""
    path = module_dir / "seed" / "variants.csv"
    if not path.is_file():
        return []
    by: dict[str, dict] = {}
    with path.open(newline="", encoding="utf-8") as f:
        for line in csv.DictReader(f):
            rsid = line.get("rsid") or ""
            if not rsid.startswith("rs") or rsid in curated:
                continue
            row = by.setdefault(rsid, {"rsid": rsid, "genotypes": [], "flags": [], "effect": {}})
            if line.get("genotype"):
                row["genotypes"].append({"genotype": line["genotype"]})
            if line.get("effect_allele") and not row["effect"]:
                row["effect"] = {"effect_allele": line["effect_allele"]}
            for token in (line.get("flags") or "").split("|"):
                token = "strand_unconfirmed" if token == "strand_ambiguous" else token
                if token and {"token": token} not in row["flags"]:
                    row["flags"].append({"token": token})
    return [(by[r], path.with_name(f"variants.csv#{r}")) for r in sorted(by)]


def check_alleles(root: Path, modules: list[str] | None, cache: Path, get: Callable[[str], bytes],
                  post: Callable[[str, bytes], bytes] | None = None, seed: bool = False) -> list[Finding]:
    """Every row of the named modules (every module with a vocabulary or a row when none is named); with `seed`, also
    every variant of the frozen seed that no row replaces."""
    modules_dir = root / "modules"
    if not modules_dir.is_dir():
        raise FileNotFoundError(f"no modules directory: {modules_dir}")
    findings: list[Finding] = []
    names = sorted(set(modules)) if modules else module_names(root)
    seeds = {n: seed_rows(modules_dir / n, {p.stem for p in (modules_dir / n / "rows").glob("*.yaml")})
             for n in names if seed and (modules_dir / n).is_dir()}
    # a panel module's sites: the alleles its diplotype rows name, read from haplotypes.csv rather than from the rows,
    # which carry no rsid of their own
    panels = {n: panel_lines(modules_dir / n) for n in names if (modules_dir / n).is_dir()}
    prefetch([p.stem for n in names for p in (modules_dir / n / "rows").glob("*.yaml") if RSID.match(p.stem)]
             + [r["rsid"] for rows in seeds.values() for r, _ in rows]
             + sorted({r[2] for lines in panels.values() for r in lines})
             + sorted({rsid for n in names if (modules_dir / n).is_dir()
                       for rsid, _ in fill_findings(modules_dir / n, n)}), cache, post)
    root_assemblies = assemblies_root()
    for name in names:
        d = modules_dir / name
        if not d.is_dir():
            findings.append(Finding(Kind.NO_MODULE, name, d, "", "no such module"))
            continue
        build = rows_build(d)
        if build is not None and build not in HUMAN_BUILDS:
            # a human record says nothing about a dog's position, so the question is asked of the assembly instead
            findings += non_human_findings(d, name, build, root_assemblies, cache, get)
            continue
        wanted: set[tuple[str, str]] = set()  # (gene, haplotype) a diplotype row of this module names
        for path in sorted((d / "rows").glob("*.yaml")):
            row = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
            dip = row.get("diplotype")
            if isinstance(dip, dict):  # a diplotype row is checked through its alleles' sites, below
                gene = str(dip.get("gene") or "")
                wanted |= {(gene, str(dip.get(k) or "")) for k in ("haplotype_a", "haplotype_b")}
                findings.append(Finding(Kind.ROW, name, path))
                continue
            pv = row.get("pharm_variant")
            if isinstance(pv, dict):  # a pharm-variant row: its calls' genotypes, at the place it names
                at = {"rsid": str(pv.get("rsid") or ""), "genotypes": row.get("calls"), "flags": row.get("flags")}
                findings += row_findings(at, record(at["rsid"], cache, get), name, path)
                continue
            findings += row_findings(row, record(str(row.get("rsid", path.stem)), cache, get), name, path)
        fills = fill_findings(d, name)
        fill_path = d / "panel_additions" / "fills" / "haplotypes.csv"
        for rsid, (where, _gene, ref) in fills:
            findings += filled_ref_findings(where, ref, record(rsid, cache, get), name, fill_path)
        seen: set[tuple[str, str, str]] = set()
        refs = panel_references(d)
        for gene, hap, rsid, allele, hap_path in panels.get(name, []):
            if (gene, hap) not in wanted or (gene, hap, rsid) in seen:
                continue
            seen.add((gene, hap, rsid))
            findings += haplotype_findings(gene, hap, rsid, allele, record(rsid, cache, get), name, hap_path,
                                           refs.get((gene, hap, rsid), ""), lambda: dbsnp_letters(rsid, cache, get))
        for row, path in seeds.get(name, []):
            findings += row_findings(row, record(row["rsid"], cache, get), name, path)
    return findings


# ---------------------------------------------------------------------------------------------------------------
# a row of another species: the reference base read from the assembly on this machine, rather than a human record
# that does not exist for a dog (RM48)

HUMAN_BUILDS = frozenset({"GRCh38", "GRCh37", "T2T-CHM13"})
SITE = re.compile(r"^(?:chr)?(?P<chrom>[0-9A-Za-z]+)-(?P<pos>\d+)-(?P<ref>[ACGTN]+)-(?P<alt>[ACGTN]+)$")


def module_build(module_dir: Path) -> str | None:
    """The assembly a module's spec says its positions are read on, or None where it says none."""
    spec = module_dir / "spec" / "module_spec.yaml"
    if not spec.is_file():
        return None
    try:
        loaded = yaml.safe_load(spec.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError:
        return None
    build = loaded.get("genome_build")
    return str(build) if build else None


def rows_build(module_dir: Path) -> str | None:
    """The assembly a module's rows stand on: its vocabulary's `rows_genome_build` where it names one, else the
    assembly its spec publishes on (D44). A row keeps the position its paper states, so a row is held against this
    one; held against the assembly the spec publishes on, every row of a module that publishes elsewhere reads
    the wrong base, or none."""
    vocab = module_dir / "vocab.yaml"
    if vocab.is_file():
        try:
            loaded = yaml.safe_load(vocab.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError:
            loaded = {}
        value = loaded.get("rows_genome_build") if isinstance(loaded, dict) else None
        if value:
            return str(value)
    return module_build(module_dir)


def reference_findings(ref: str, found: str | None, where: str, module: str, path: Path) -> list[Finding]:
    """One row's reference base against the assembly (None: unknown, never a pass)."""
    if found is None:
        return [Finding(Kind.NO_REFERENCE, module, path, "rsid",
                        f"{where}: the assembly holds no base to read there: unknown")]
    if found != ref.upper():
        return [Finding(Kind.RULE, module, path, "rsid",
                        f"{where}: the row calls the reference {ref.upper()} and the assembly reads {found}")]
    return []


def non_human_findings(module_dir: Path, module: str, build: str, root: Path | None,
                       cache: Path | None = None,
                       get: Callable[[str], bytes] | None = None) -> list[Finding]:
    """Every position-keyed row of a module on another species' assembly, checked against that assembly's sequence.

    Each row is counted as read, as the human route counts one, so a dog module does not report "nothing checked".
    Where the assembly cannot be reached — no folder configured, no such build, no such contig — the answer is
    unknown for every row of it, said once per reason rather than per row."""
    rows = sorted((module_dir / "rows").glob("*.yaml"))
    sites: list[tuple[Path, str, int, str]] = []
    out: list[Finding] = []
    for path in rows:
        out.append(Finding(Kind.ROW, module, path))
        m = SITE.match(path.stem)
        if m:
            sites.append((path, m["chrom"], int(m["pos"]), m["ref"]))
    if not sites:
        return out
    if root is None:
        return out + [Finding(Kind.NO_REFERENCE, module, module_dir, "genome_build",
                              f"{build}: CURATION_ASSEMBLIES names no folder of assemblies, so no reference base "
                              f"was read for {len(sites)} row(s): unknown")]
    known = builds(root)
    held = held_as(known, build)
    if held is None:
        return out + [Finding(Kind.NO_REFERENCE, module, module_dir, "genome_build",
                              f"{build}: no assembly of that name is held ({', '.join(sorted(known)) or 'none'}), so "
                              f"no reference base was read for {len(sites)} row(s): unknown")]
    unplaced = {chrom for _path, chrom, _pos, _ref in sites if not contig_names(held.report, chrom)}
    reads = stretches(held, {(chrom, pos, len(ref)) for _path, chrom, pos, ref in sites if chrom not in unplaced})
    for chrom in sorted(unplaced):
        out.append(Finding(Kind.NO_REFERENCE, module, module_dir, "genome_build",
                           f"{build} places no chromosome {chrom}, so its rows' bases were not read: unknown"))
    for path, chrom, pos, ref in sites:
        if chrom in unplaced:
            continue
        found = reads.get((chrom, pos, len(ref)))  # every letter of a deletion, not its first
        out += reference_findings(ref, found, f"{build} {chrom}:{pos}", module, path)
        if found == ref.upper():  # only a row whose base is the assembly's is worth an identity
            out += identity_findings(module_dir, module, path, build, chrom, pos, ref, known, root,
                                     cache, get)
    return _folded(out, module, module_dir)


def _folded(findings: list[Finding], module: str, module_dir: Path) -> list[Finding]:
    """One line per reason for the unknowns that are the module's setup rather than one row's: a reader told the
    same thing once per row stops reading it."""
    kept = [f for f in findings if not (f.kind is Kind.NO_REFERENCE and f.where == "identity")]
    reasons: dict[str, int] = {}
    for f in findings:
        if f.kind is Kind.NO_REFERENCE and f.where == "identity":
            reasons[f.detail] = reasons.get(f.detail, 0) + 1
    for reason, count in sorted(reasons.items()):
        kept.append(Finding(Kind.NO_REFERENCE, module, module_dir, "identity",
                            f"{reason} ({count} row(s) got no record)"))
    return kept


def identity_findings(module_dir: Path, module: str, path: Path, build: str, chrom: str, pos: int, ref: str,
                      known: dict, root: Path, cache: Path | None,
                      get: Callable[[str], bytes] | None) -> list[Finding]:
    """The species' own record for one row's site, where the species has one and the site can be reached on the
    assembly its records are keyed on (RM48; Anton, 2026-12-24: a dog is searched in dog databases).

    Every step that cannot be taken is said as unknown and none is guessed past: a species Ensembl is not asked
    about, no chain to its assembly, a lift that does not map or maps twice, a destination whose base is not the
    row's, a lookup that could not be made."""
    from .species import chain_for, ensembl_of, lift, matching, neighbours, records_at
    alt = str(path.stem).rsplit("-", 1)[-1]
    taxon = module_taxon(module_dir, build)
    named = ensembl_of(taxon)
    if named is None or get is None or cache is None:
        return []  # a species with no such database is not a finding; it is the ordinary case
    species, target = named
    where = f"{species} {build} {chrom}:{pos}"
    if build == target:
        at: tuple[str, int] = (chrom, pos)
    else:
        chain = chain_for(root, build, target)
        if chain is None:
            return [Finding(Kind.NO_REFERENCE, module, path, "identity",
                            f"{species} keeps its records on {target}, and no chain to it is on this machine: "
                            f"unknown")]
        site = lift(chain, chrom, pos)
        if site is None:
            return [Finding(Kind.NO_REFERENCE, module, path, "rsid",
                            f"{where}: the site does not map to {target} once and only once, so no record was "
                            f"looked for: unknown")]  # row-specific: this site, not the module's setup
        held = held_as(known, target)
        place = chromosome_of(held.report, site[0]) if held else None
        read = stretches(held, {(place, site[1], len(ref))}).get((place, site[1], len(ref))) if place else None
        if read != ref.upper() or site[2] != "+":
            # a lift returns a clean mapping into the wrong assembly without complaining; the letters are the guard
            why = (f"the assembly reads {read or 'nothing'} where the row reads {ref.upper()}" if read != ref.upper()
                   else "the assembly runs the other way there, so the letters are not comparable as written")
            return [Finding(Kind.NO_REFERENCE, module, path, "rsid",
                            f"{where}: lifted to {target} {place or site[0]}:{site[1]}, {why}, so the lift is not "
                            f"used and no record was looked for: unknown")]
        at = (place, site[1])
    records = records_at(species, at[0], at[1], cache, get, len(ref))
    if records is None:
        return [Finding(Kind.NO_REFERENCE, module, path, "identity",
                        f"{species} records could not be read: unknown")]
    hit = matching(records, at[1], ref, alt)
    said = (f"{hit['id']} in {hit.get('source') or 'Ensembl'} is this change"
            + (f", {hit['consequence']}" if hit.get("consequence") else "")) if hit else "no record is this change"
    out = [Finding(Kind.COMPUTED, module, path, "rsid", f"{where}: {said}")]
    if near := neighbours(records, at[1], ref, alt):
        names = ", ".join(f"{r['id']} at {target} {at[0]}:{r['start']}" for r in near)
        out.append(Finding(Kind.UNVERIFIED, module, path, "rsid",
                           f"{where}: {names} carries the same letters within a codon of this row, so the reference "
                           f"base cannot say which one the paper means: read its codon or its coding position"))
    return out


def module_taxon(module_dir: Path, build: str) -> int | None:
    """Which species a module is for: the taxon its spec states, else the one the installed library gives that
    assembly. None is unknown, and nothing infers a species from a module's name or its build's spelling."""
    spec = module_dir / "spec" / "module_spec.yaml"
    if spec.is_file():
        try:
            stated = (yaml.safe_load(spec.read_text(encoding="utf-8")) or {}).get("species")
        except yaml.YAMLError:
            stated = None
        if isinstance(stated, int):
            return stated
    from .cli import assembly_taxon
    from .species import BUILD_TAXON
    # the library first, since it is the one that will also write the spec's species line; our own table only
    # decides which database to ask, and that answer is checked by the base and by the record's alleles
    return assembly_taxon(build) or BUILD_TAXON.get(build)


# ---------------------------------------------------------------------------------------------------------------
# an indel row in its canonical spelling (RM51): a row written anywhere but leftmost matches no file ever produced

SHIFT_WINDOW = 60   # how far left a row may be carried; a repeat longer than this is reported as unknown


SEEN = 0.01        # a European frequency from which a version is one people carry


def _row_alleles(path: Path) -> set[str]:
    """Every allele the row's genotypes name, upper-cased."""
    try:
        row = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return set()
    cells = [str(g.get("genotype") or "") for g in (row or {}).get("genotypes") or [] if isinstance(g, dict)]
    return {a.upper() for c in cells for a in re.split(r"[/|]", c) if re.fullmatch(r"[ACGTNacgtn]+", a)}


def _named_places(folder: Path) -> dict[str, set[tuple[str, int, str, str]]]:
    """Each rsid's places in the module's enriched `spec/resolution.csv`, one per alternative."""
    path, out = folder / "spec" / "resolution.csv", {}
    if path.is_file():
        with path.open(encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                if (r.get("start") or "").isdigit() and r.get("ref"):
                    for alt in filter(None, re.split(r"[,/|]", (r.get("alts") or "").upper())):
                        out.setdefault(r["rsid"], set()).add((r["chrom"], int(r["start"]), r["ref"].upper(), alt))
    return out


def _carried(ref: str, alt: str, records: list[dict]) -> tuple[float, float]:
    """How common this insertion or deletion is in Europeans, and how common its reverse is, over these records.

    The same letters gained and lost are told apart by which of the two the record calls its reference."""
    want, gains, mine, reverse = _trim_pair(ref, alt), len(alt) > len(ref), 0.0, 0.0
    for rec in records:
        base = rec["alleles"][0].replace("-", "")
        for allele, share in rec["eur"].items():
            other = allele.replace("-", "")
            if len(other) == len(base) or not _same_indel(_trim_pair(base, other), want):
                continue
            if (len(other) > len(base)) == gains:
                mine = max(mine, share)
            else:
                reverse = max(reverse, share)
    return mine, reverse


def _gnomad_share(chrom: str, pos: int, ref: str, alt: str, cache: Path,
                  post: Callable[[str, bytes], bytes] | None) -> float | None:
    """The share of non-Finnish European copies in gnomAD v4's genomes (its exomes where no genome was counted) that
    carry this change; 0.0 when gnomAD does not hold it, None when gnomAD could not be read, which is not an absence.
    An answer is kept at <cache>/gnomad-curate/."""
    name = f"{chrom}-{pos}-{ref}-{alt}"
    kept = cache / "gnomad-curate" / f"{name}.json"
    if kept.is_file():
        return json.loads(kept.read_text())["nfe"]
    if post is None:
        return None
    counts = "{populations{id ac an}}"
    query = f'{{variant(variantId:"{name}",dataset:gnomad_r4){{genome{counts} exome{counts}}}}}'
    try:
        raw = json.loads(post(GNOMAD, json.dumps({"query": query}).encode()))
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        return None
    held = (raw.get("data") or {}).get("variant")
    if held is None:
        if [e.get("message") for e in raw.get("errors") or []] != ["Variant not found"]:
            return None
        share = 0.0
    else:
        nfe = [p for part in ("genome", "exome") for p in (held.get(part) or {}).get("populations") or []
               if p["id"] == "nfe" and p["an"]]
        if not nfe:
            return None
        share = nfe[0]["ac"] / nfe[0]["an"]
    kept.parent.mkdir(parents=True, exist_ok=True)
    kept.write_text(json.dumps({"nfe": share}))
    return share


def _direction_findings(name: str, folder: Path, rows: list[tuple], cache: Path | None,
                        get: Callable[[str], bytes] | None,
                        post: Callable[[str, bytes], bytes] | None) -> list[Finding]:
    """Whether people carry the change a row names, or its reverse.

    **The reference letters cannot tell the two apart.** `AT>A` and `A>AT` both read A at that place, and in a run of
    T both read AT, so four reversed rows passed every check and reached production, where the ordinary version was
    given the other version's result (the module seat, 2026-12-25). A frequency can: the version people carry is the
    one the 1000 Genomes counts. Where the 1000 Genomes holds neither, gnomAD is asked for both: three reversed
    insertions of vo2max were in no 1000 Genomes record and reached production as "unknown" (2026-12-25)."""
    from .species import records_at
    if cache is None or get is None:
        return [Finding(Kind.NO_RECORD, name, folder, "rsid", f"without $CURATION_CACHE, {len(rows)} indel change(s) "
                        "were not held against how common they are: unknown")]
    out: list[Finding] = []
    ids: dict[tuple, list[str] | None] = {}
    for row in rows:
        path, chrom, pos, ref, alt = row
        if RSID.match(path.stem):
            ids[row] = [path.stem]
            continue
        near = records_at("human", chrom, pos, cache, get, len(ref))
        ids[row] = None if near is None else sorted({str(r["id"]) for r in near if RSID.match(str(r.get("id") or ""))
                                                     and len({len(str(a).replace("-", "")) for a in r.get("alleles") or []}) > 1})
    prefetch([i for found in ids.values() for i in found or []], cache, post)
    for row in rows:
        path, chrom, pos, ref, alt = row
        found = ids[row]
        records = [record(i, cache, get) for i in found or []]
        if found is None or (records and all(x is None for x in records)):
            out.append(Finding(Kind.NO_RECORD, name, path, "rsid", f"Ensembl's record at {chrom}:{pos} could not be read: "
                               f"whether people carry {ref}>{alt} is unknown"))
            continue
        mine, reverse = _carried(ref, alt, [x for x in records if x])
        source, unread = "the 1000 Genomes", False
        if mine < SEEN and reverse < SEEN:
            both = [_gnomad_share(chrom, pos, a, b, cache, post) for a, b in ((ref, alt), (alt, ref))]
            unread = None in both
            if not unread:
                source, (mine, reverse) = "gnomAD", both
        if mine >= SEEN:
            continue
        if reverse >= SEEN:
            out.append(Finding(Kind.RULE, name, path, "rsid", f"reversed: {chrom}:{pos} {ref}>{alt} is seen in "
                               f"{mine:.1%} of European copies and the opposite change in {reverse:.1%} ({source}), so "
                               f"the row names the ordinary version as the changed one"))
        else:
            out.append(Finding(Kind.UNVERIFIED, name, path, "rsid", f"{chrom}:{pos} {ref}>{alt} is not seen in 1 % of "
                               f"European copies and neither is its reverse, so no frequency says which way it goes"
                               + (" (the 1000 Genomes alone: gnomAD could not be read)" if unread else "")))
    return out


def _around(where: Build, rows: list[tuple]) -> tuple[dict[tuple[str, int], str], set[str]]:
    """The letters around every one of these rows, and the chromosomes this build does not place."""
    by_contig: dict[str, set[int]] = {}
    for _path, chrom, pos, ref, _alt in rows:
        by_contig.setdefault(chrom, set()).update(range(max(1, pos - SHIFT_WINDOW), pos + len(ref) + 1))
    names = {chrom: contig_names(where.report, chrom) for chrom in by_contig}
    asks = {chrom: (names[chrom], places) for chrom, places in by_contig.items() if names[chrom]}
    return bases_in_one_pass(where.sequence, asks), {chrom for chrom in by_contig if not names[chrom]}


def indel_findings(root: Path, modules: list[str] | None, cache: Path | None = None,
                   get: Callable[[str], bytes] | None = None,
                   post: Callable[[str, bytes], bytes] | None = None) -> list[Finding]:
    """Every indel row of the named modules, held against its own build's reference in canonical spelling, and a human
    one against how common it and its reverse are. A row named by rsid is read at its place in `spec/resolution.csv`.

    A row that is already leftmost passes. One that is not is named with the key it should carry. A row whose
    assembly is not on this machine is unknown, never a pass: the question cannot be answered from the row."""
    modules_dir = root / "modules"
    if not modules_dir.is_dir():
        raise FileNotFoundError(f"no modules directory: {modules_dir}")
    held = builds(assemblies_root()) if assemblies_root() is not None else {}
    out: list[Finding] = []
    found: list[tuple[str, Path, str, list[tuple]]] = []
    for name in (sorted(set(modules)) if modules else module_names(root)):
        folder = modules_dir / name
        if not folder.is_dir():
            out.append(Finding(Kind.NO_MODULE, name, folder, "", "no such module"))
            continue
        build = rows_build(folder) or "GRCh38"
        rows = []
        for path in sorted((folder / "rows").glob("*.yaml")):
            m = SITE.match(path.stem)
            if m and (len(m["ref"]) > 1 or len(m["alt"]) > 1):
                rows.append((path, m["chrom"], int(m["pos"]), m["ref"], m["alt"]))
        places = _named_places(folder)
        for path in sorted((folder / "rows").glob("*.yaml")):
            named = _row_alleles(path) if RSID.match(path.stem) else set()
            if len({len(a) for a in named}) < 2:
                continue
            held_here = {p for p in places.get(path.stem, ()) if len(p[2]) != len(p[3])}
            its_own = {p for p in held_here if {p[2], p[3]} <= named}
            if not its_own:
                out.append(Finding(Kind.NO_REFERENCE, name, path, "rsid", "an insertion or deletion whose place with the "
                                   "row's own letters is not in spec/resolution.csv: not checked"))
                out.append(Finding(Kind.ROW, name, path))
                continue
            if any((c, p, a, r) in its_own for c, p, r, a in its_own):
                said = ", ".join(sorted(f"{r}>{a}" for _, _, r, a in its_own))
                out.append(Finding(Kind.RULE, name, path, "rsid", f"spec/resolution.csv lists the change both ways "
                                   f"({said}), so the ordinary version can be read as two copies of it"))
            rows += [(path, *p) for p in sorted(its_own)]
        for path in sorted({r[0] for r in rows}):
            out.append(Finding(Kind.ROW, name, path))
        if rows and build.split(".p")[0] == "GRCh38":
            out += _direction_findings(name, folder, rows, cache, get, post)
        if rows:
            found.append((name, folder, build, rows))
    read = {build: _around(held_as(held, build), [r for _, _, b, rows in found if b == build for r in rows])
            for build in sorted({b for _, _, b, _ in found}) if held_as(held, build) is not None}
    for name, folder, build, rows in found:
        where = held_as(held, build)
        if where is None:
            out.append(Finding(Kind.NO_REFERENCE, name, folder, "genome_build",
                               f"{build} is not held on this machine, so {len(rows)} indel row(s) could not be "
                               f"held against it: unknown"))
            continue
        reference, nowhere = read[build]
        unplaced = nowhere & {r[1] for r in rows}
        for chrom in sorted(unplaced):
            out.append(Finding(Kind.NO_REFERENCE, name, folder, "genome_build",
                               f"{build} places no chromosome {chrom}: unknown"))
        for path, chrom, pos, ref, alt in rows:
            if chrom in unplaced:
                continue
            def window(start: int, end: int, _c: str = chrom) -> str:
                return "".join(reference.get((_c, p), "") for p in range(start, end + 1))
            if window(pos, pos + len(ref) - 1) != ref.upper():
                out.append(Finding(Kind.RULE, name, path, "rsid",
                                   f"{build} {chrom}:{pos} does not read {ref}, so this row cannot be held "
                                   f"against the assembly at all"))
                continue
            at, canonical_ref, canonical_alt = left_aligned(window, pos, ref, alt)
            if (at, canonical_ref, canonical_alt) != (pos, ref.upper(), alt.upper()):
                out.append(Finding(Kind.RULE, name, path, "rsid",
                                   f"not leftmost: a caller writes this as {chrom}-{at}-{canonical_ref}-"
                                   f"{canonical_alt}, so this row matches no file"))
    return out
