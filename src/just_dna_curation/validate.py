"""Each curated row held against the GWAS Catalog, a source that never filled one of its values: whether EBI's curators
list the same variant for the row's anchor paper, with the same allele, direction and p-value (ROADMAP RM17).

A study is one paper a row cites. A variant the Catalog does not list for the paper is unknown, never wrong: the Catalog keeps a paper's reported
top associations, and a row may rest on a supplementary table it does not copy."""

from __future__ import annotations

import csv
import json
import math
import re
import urllib.error
from collections import Counter
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from typing import Callable

import yaml

CATALOG = "https://www.ebi.ac.uk/gwas/rest/api/v2/associations"
COMPLEMENT = str.maketrans("ACGT", "TGCA")


class Status(StrEnum):
    AGREES = "agrees"  # listed for the paper, allele and direction agree (p within a factor of 10 or unchecked)
    P_DIFFERS = "p_differs"  # allele and direction agree, the p-values differ by more than a factor of 10
    DIRECTION_DIFFERS = "direction_differs"  # listed, the same allele, the opposite direction: a fault until shown not
    ALLELE_UNMATCHED = "allele_unmatched"  # listed, its allele is neither of the row's alleles (strand, or a fault)
    NO_SIZE = "no_size"  # listed, alleles agree, one side gives no effect size: direction unknown
    CATALOG_ALLELE_UNKNOWN = "catalog_allele_unknown"  # listed, the Catalog's effect allele is "?": unknown
    NOT_LISTED = "not_listed"  # the Catalog lists no association of this variant for this paper: unknown
    NO_PMID = "no_pmid"  # the row's anchor note is not a PubMed paper: not checkable here


@dataclass(frozen=True)
class RowResult:
    rsid: str
    pmid: str
    status: Status
    our_allele: str
    catalog_allele: str
    our_direction: str  # "+" raises the trait or risk per copy of our allele, "-" lowers it, "" unknown
    catalog_direction: str
    our_p: str
    catalog_p: str


def wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    """The 95 % Wilson interval of k successes in n; (0, 1) when n is 0, since nothing is known."""
    if n == 0:
        return 0.0, 1.0
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return max(0.0, centre - half), min(1.0, centre + half)


def catalog_associations(pmid: str, cache: Path, get: Callable[[str], bytes], refresh: bool = False) -> list[dict]:
    """Every association the Catalog holds for the paper, read once and kept at <cache>/gwas-catalog/pmid-<PMID>.json."""
    path = cache / "gwas-catalog" / f"pmid-{pmid}.json"
    if path.is_file() and not refresh:
        return json.loads(path.read_text())
    found: list[dict] = []
    page = 0
    while True:
        reply = json.loads(get(f"{CATALOG}?pubmed_id={pmid}&size=500&page={page}"))
        found += (reply.get("_embedded") or {}).get("associations") or []
        pages = (reply.get("page") or {}).get("totalPages", 1)
        page += 1
        if page >= pages:
            break
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(found, sort_keys=True))
    return found


def _sign(measure: str | None, size) -> str:
    try:
        x = float(size)
    except (TypeError, ValueError):
        return ""
    if measure == "OR":
        return "+" if x > 1 else "-" if x < 1 else ""
    return "+" if x > 0 else "-" if x < 0 else ""


def catalog_direction(a: dict) -> str:
    """The direction per copy of the Catalog's effect allele: its OR against 1, or its beta's stated increase or decrease."""
    if a.get("or_per_copy_num") not in (None, "", "-"):
        return _sign("OR", a["or_per_copy_num"])
    beta = str(a.get("beta") or "")
    if re.search(r"\bincrease\b", beta):
        return "+"
    if re.search(r"\bdecrease\b", beta):
        return "-"
    return ""


def _anchor(row: dict) -> dict | None:
    return next((s for s in row.get("studies") or [] if isinstance(s, dict) and s.get("role") == "anchor"), None)


def _row_alleles(row: dict) -> set[str]:
    return {a for g in row.get("genotypes") or [] for a in str(g.get("genotype", "")).split("/") if a}


Z_FOR = re.compile(r"\bZ\s*([+\-−]?\d+(?:\.\d+)?)\s+for\s+([ACGT]+)\b")
WORD_SIGN = {"higher": "+", "risk": "+", "lower": "-", "protective": "-"}


def _our_side(row: dict, study: dict) -> tuple[str, str]:
    """The allele the study's effect is stated for and its direction per copy: the study's own size, else (a study that
    reports a Z or a direction only) the row's effect direction, turned for the study's allele when it is the other one."""
    effect = row.get("effect") if isinstance(row.get("effect"), dict) else {}
    allele = str(study.get("effect_allele") or effect.get("effect_allele") or "")
    sign = _sign(study.get("effect_measure"), study.get("effect_size"))
    if sign:
        return allele, sign
    # the curator's note first: `statistical_test` is a reader's cell, and a Z in one is a figure nobody can read
    z = Z_FOR.search(str(study.get("analysis_note") or "")) or Z_FOR.search(str(study.get("statistical_test") or ""))
    if z:  # a study that reports a Z only: its sign, for the allele it names
        return z.group(2), "-" if z.group(1)[0] in "-−" else "+"
    word = WORD_SIGN.get(str(effect.get("direction") or ""), "")
    if not word:
        return allele, ""
    effect_allele = str(effect.get("effect_allele") or "")
    if allele and effect_allele and allele != effect_allele:
        word = {"+": "-", "-": "+"}[word] if allele in _row_alleles(row) else ""
    return allele, word


def compare_study(row: dict, study: dict, associations: list[dict]) -> RowResult:
    """One study a row cites against the Catalog's associations of the same variant for the same paper."""
    rsid = str(row.get("rsid", ""))
    note = str(study.get("note", ""))
    pmid = note[5:] if note.startswith("pmid-") else ""
    allele, ours = _our_side(row, study)
    our_p = str(study.get("p_value_num") or study.get("p_value") or "")
    if not pmid:
        return RowResult(rsid, "", Status.NO_PMID, allele, "", ours, "", our_p, "")
    listed = [a for a in associations if any(s.get("rs_id") == rsid for s in a.get("snp_allele") or [])]
    if not listed:
        return RowResult(rsid, pmid, Status.NOT_LISTED, allele, "", ours, "", our_p, "")
    # the Catalog's lowest p for the variant in the paper, when it lists it more than once (several traits or ancestries)
    best = min(listed, key=lambda a: float(a.get("p_value") or 1))
    theirs_allele = next((s.get("effect_allele", "") for s in best.get("snp_allele") or [] if s.get("rs_id") == rsid), "")
    theirs = catalog_direction(best)
    cat_p = str(best.get("p_value") or "")
    alleles = _row_alleles(row)
    if theirs_allele in ("", "?"):
        return RowResult(rsid, pmid, Status.CATALOG_ALLELE_UNKNOWN, allele, theirs_allele, ours, theirs, our_p, cat_p)
    if theirs_allele == allele:
        flip = False
    elif theirs_allele in alleles:
        flip = True
    elif theirs_allele.translate(COMPLEMENT) == allele:
        flip = False
    elif theirs_allele.translate(COMPLEMENT) in alleles:
        flip = True
    else:
        return RowResult(rsid, pmid, Status.ALLELE_UNMATCHED, allele, theirs_allele, ours, theirs, our_p, cat_p)
    if not ours or not theirs:
        return RowResult(rsid, pmid, Status.NO_SIZE, allele, theirs_allele, ours, theirs, our_p, cat_p)
    expected = {"+": "-", "-": "+"}[theirs] if flip else theirs
    if expected != ours:
        return RowResult(rsid, pmid, Status.DIRECTION_DIFFERS, allele, theirs_allele, ours, theirs, our_p, cat_p)
    try:
        apart = abs(math.log10(float(our_p)) - math.log10(float(cat_p))) > 1
    except (ValueError, ZeroDivisionError):
        apart = False
    status = Status.P_DIFFERS if apart else Status.AGREES
    return RowResult(rsid, pmid, status, allele, theirs_allele, ours, theirs, our_p, cat_p)


def cited_studies(row: dict) -> list[dict]:
    """The PubMed studies a row cites, one per paper (the first entry naming it), the anchor first."""
    seen, out = set(), []
    studies = [s for s in row.get("studies") or [] if isinstance(s, dict)]
    for s in sorted(studies, key=lambda s: s.get("role") != "anchor"):
        note = str(s.get("note", ""))
        if note.startswith("pmid-") and note not in seen:
            seen.add(note)
            out.append(s)
    return out


@dataclass
class ModuleResult:
    module: str
    rows: list[RowResult]
    catalog_rsids: dict[str, set[str]]  # pmid -> the variants the Catalog lists for it
    unreachable: list[str]  # PMIDs the Catalog could not be read for: their rows are unknown

    def counts(self) -> Counter:
        return Counter(r.status for r in self.rows)

    def recall(self) -> tuple[int, int]:
        """Of the variants the Catalog lists for the module's anchor papers, how many the module holds a row for."""
        ours = {r.rsid for r in self.rows}
        listed = set().union(*self.catalog_rsids.values()) if self.catalog_rsids else set()
        return len(listed & ours), len(listed)


def validate_module(root: Path, module: str, cache: Path, get: Callable[[str], bytes], refresh: bool = False) -> ModuleResult:
    """Every PubMed study every row of the module cites, held against the Catalog's entries for that paper."""
    folder = root / "modules" / module / "rows"
    if not folder.is_dir():
        raise FileNotFoundError(f"no rows folder: {folder}")
    rows = [yaml.safe_load(p.read_text()) for p in sorted(folder.glob("*.yaml"))]
    pairs = [(r, s) for r in rows for s in cited_studies(r)]
    pmids = sorted({str(s["note"])[5:] for _, s in pairs})
    by_pmid: dict[str, list[dict]] = {}
    unreachable: list[str] = []
    for pmid in pmids:
        try:
            by_pmid[pmid] = catalog_associations(pmid, cache, get, refresh)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
            unreachable.append(pmid)
    results = [compare_study(r, s, by_pmid.get(str(s["note"])[5:], [])) for r, s in pairs]
    results += [RowResult(str(r.get("rsid", "")), "", Status.NO_PMID, "", "", "", "", "", "")
                for r in rows if not cited_studies(r)]
    anchors = {str((_anchor(r) or {}).get("note", ""))[5:] for r in rows} & set(by_pmid)
    rsids = {p: {s.get("rs_id", "") for a in by_pmid[p] for s in a.get("snp_allele") or [] if s.get("rs_id")}
             for p in sorted(anchors)}
    return ModuleResult(module, sorted(results, key=lambda r: (r.rsid, r.pmid)), rsids, unreachable)


def write_rows(result: ModuleResult, path: Path) -> None:
    """One line per row, sorted by rsid: what the Catalog was compared on and what it said."""
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["rsid", "pmid", "status", "our_allele", "catalog_allele", "our_direction", "catalog_direction",
                    "our_p", "catalog_p"])
        for r in result.rows:
            w.writerow([r.rsid, r.pmid, r.status.value, r.our_allele, r.catalog_allele, r.our_direction,
                        r.catalog_direction, r.our_p, r.catalog_p])


def summary(result: ModuleResult) -> list[str]:
    """The module's lines: the listed studies' agreement with its 95 % interval, every status counted, recall."""
    c = result.counts()
    checked = c[Status.AGREES] + c[Status.P_DIFFERS] + c[Status.DIRECTION_DIFFERS]
    agree = c[Status.AGREES] + c[Status.P_DIFFERS]
    lo, hi = wilson(agree, checked)
    held, listed = result.recall()
    rlo, rhi = wilson(held, listed)
    lines = [f"{result.module}: {len(result.rows)} cited studies; direction agrees with the GWAS Catalog in {agree} of {checked} "
             f"compared ({(agree / checked if checked else 0):.1%}, 95 % CI {lo:.1%}-{hi:.1%})",
             "  " + ", ".join(f"{s.value} {c[s]}" for s in Status),
             f"  the Catalog's variants for the anchor papers held by a row: {held} of {listed} "
             f"({(held / listed if listed else 0):.1%}, 95 % CI {rlo:.1%}-{rhi:.1%})"]
    if result.unreachable:
        lines.append(f"  unknown: the Catalog was unreachable for {len(result.unreachable)} paper(s): "
                     + ", ".join(result.unreachable))
    return lines
