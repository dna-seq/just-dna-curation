"""`curate check alleles`: each row's alleles held against the variant's GRCh38 record and its 1000 Genomes European
frequencies (ROADMAP RM18), the check the curator scripted by hand for every new source table.

A row's effect allele is its effect's, else its anchor study's. Failures: an allele the record does not hold, on either
strand (`rule`); an effect allele printed on the reverse strand, its complement in the record (`rule`); an A/T or C/G
pair at a European frequency between 0.4 and 0.6 without `strand_unconfirmed` (`rule`). A record that could not be read
(no network, an rsid Ensembl does not know) is unknown, never a pass (`no_record`). Each record is read once and kept,
trimmed, at <cache>/ensembl/<rsid>.json."""

from __future__ import annotations

import json
import urllib.error
from pathlib import Path
from typing import Callable

import yaml

from .check import Finding, Kind, module_names

ENSEMBL = "https://rest.ensembl.org/variation/human/{rsid}?pops=1;content-type=application/json"
ENSEMBL_BATCH = "https://rest.ensembl.org/variation/homo_sapiens?pops=1"  # POST {"ids": [...]}, at most 200
EUR = "1000GENOMES:phase_3:EUR"
COMPLEMENT = str.maketrans("ACGT", "TGCA")
PALINDROMES = ({"A", "T"}, {"C", "G"})


def _trim(raw: dict) -> dict | None:
    maps = [m for m in raw.get("mappings") or [] if m.get("assembly_name") == "GRCh38"]
    if not maps:
        return None
    return {"alleles": maps[0]["allele_string"].split("/"),
            "eur": {p["allele"]: p["frequency"] for p in raw.get("populations") or [] if p.get("population") == EUR}}


def prefetch(rsids: list[str], cache: Path, post: Callable[[str, bytes], bytes] | None) -> None:
    """The records not yet kept, read 200 at a time from Ensembl's batch endpoint; a failed batch leaves its records
    unread, for record() to try one by one (and report unknown if that fails too)."""
    if post is None:
        return
    todo = sorted({r for r in rsids if not (cache / "ensembl" / f"{r}.json").is_file()})
    for i in range(0, len(todo), 200):
        try:
            got = json.loads(post(ENSEMBL_BATCH, json.dumps({"ids": todo[i:i + 200]}).encode()))
        except (urllib.error.URLError, TimeoutError, OSError, ValueError):
            continue
        for rsid, raw in sorted(got.items()):
            rec = _trim(raw)
            if rec is not None:
                (cache / "ensembl").mkdir(parents=True, exist_ok=True)
                (cache / "ensembl" / f"{rsid}.json").write_text(json.dumps(rec, sort_keys=True))


def record(rsid: str, cache: Path, get: Callable[[str], bytes]) -> dict | None:
    """The variant's GRCh38 alleles and 1000 Genomes European allele frequencies, {"alleles": [...], "eur": {...}}; None
    when it cannot be read (the network, or an rsid the record does not hold)."""
    path = cache / "ensembl" / f"{rsid}.json"
    if path.is_file():
        return json.loads(path.read_text())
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


def _effect_allele(row: dict) -> str | None:
    e = row.get("effect") if isinstance(row.get("effect"), dict) else {}
    if e.get("effect_allele"):
        return str(e["effect_allele"])
    anchor = next((s for s in row.get("studies") or [] if isinstance(s, dict) and s.get("role") == "anchor"), {})
    return str(anchor["effect_allele"]) if anchor.get("effect_allele") else None


def _flags(row: dict) -> set[str]:
    return {str(f.get("token", "")) for f in row.get("flags") or [] if isinstance(f, dict)}


def row_findings(row: dict, rec: dict | None, module: str, path: Path) -> list[Finding]:
    """The findings for one row, given its record (None: unknown)."""
    rsid = str(row.get("rsid", path.stem))
    if rec is None:
        return [Finding(Kind.NO_RECORD, module, path, "rsid", f"{rsid}: no GRCh38 record could be read: unknown")]
    alleles = set(rec["alleles"])
    out = [Finding(Kind.ROW, module, path)]
    gt = sorted({a for g in row.get("genotypes") or [] for a in str(g.get("genotype", "")).split("/") if a})
    for a in gt:
        if a not in alleles:
            where = "the reverse strand of" if a.translate(COMPLEMENT) in alleles and len(a) == 1 else "not in"
            out.append(Finding(Kind.RULE, module, path, "genotypes", f"allele {a} is {where} the record ({'/'.join(rec['alleles'])})"))
    e = _effect_allele(row)
    if e is not None and e not in alleles:
        if len(e) == 1 and e.translate(COMPLEMENT) in alleles:
            out.append(Finding(Kind.RULE, module, path, "effect.effect_allele",
                               f"{e} is printed on the reverse strand: the record holds {e.translate(COMPLEMENT)} "
                               f"({'/'.join(rec['alleles'])})"))
        else:
            out.append(Finding(Kind.RULE, module, path, "effect.effect_allele", f"{e} is not in the record ({'/'.join(rec['alleles'])})"))
    pair = set(gt)
    if e is not None and pair in PALINDROMES and e in rec["eur"] and 0.4 <= rec["eur"][e] <= 0.6 \
            and "strand_unconfirmed" not in _flags(row):
        out.append(Finding(Kind.RULE, module, path, "flags",
                           f"{'/'.join(sorted(pair))} reads the same on either strand and {e} is at {rec['eur'][e]:.2f} in "
                           f"1000 Genomes Europeans: flag strand_unconfirmed"))
    return out


def check_alleles(root: Path, modules: list[str] | None, cache: Path, get: Callable[[str], bytes],
                  post: Callable[[str, bytes], bytes] | None = None) -> list[Finding]:
    """Every row of the named modules (every module with a vocabulary or a row when none is named)."""
    modules_dir = root / "modules"
    if not modules_dir.is_dir():
        raise FileNotFoundError(f"no modules directory: {modules_dir}")
    findings: list[Finding] = []
    names = sorted(set(modules)) if modules else module_names(root)
    prefetch([p.stem for n in names for p in (modules_dir / n / "rows").glob("*.yaml")], cache, post)
    for name in names:
        d = modules_dir / name
        if not d.is_dir():
            findings.append(Finding(Kind.NO_MODULE, name, d, "", "no such module"))
            continue
        for path in sorted((d / "rows").glob("*.yaml")):
            row = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
            findings += row_findings(row, record(str(row.get("rsid", path.stem)), cache, get), name, path)
    return findings
