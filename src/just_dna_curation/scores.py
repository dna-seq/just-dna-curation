"""`curate check scores`: each polygenic score a module carries, against just-prs's own grades (RM53, D45).

Anton, 2026-12-25: "we trust what we made in our parquets so if things are bad quality and excluded we do not use", and
"I actually trust PRS scores with hundreds of thousands params little". So a score fails when just-prs excludes it,
grades it Low, does not hold it, or when it reads 100,000 variants or more. Coronary had published two excluded scores
and nothing had compared them. The grades are `index/prs_grades.csv`, written by `scripts/prs_index.py`.
"""

from __future__ import annotations

import csv
from pathlib import Path

from .check import Finding, Kind, module_names

GRADES = Path("index") / "prs_grades.csv"
USED = frozenset({"High", "Normal", "Moderate"})
MOST_VARIANTS = 100_000   # the lead's reading of "hundreds of thousands" (D45)


def fault(score: str, grades: dict[str, dict[str, str]]) -> str | None:
    """Why this score may not be in a module, or None."""
    known = grades.get(score)
    if known is None:
        return "just-prs's catalogue does not hold this score"
    if known["excluded"] == "yes":
        return "just-prs excludes this score as unreliable"
    if known["grade"] not in USED:
        return f"just-prs grades this score {known['grade']}"
    if not known["n_variants"].isdigit():
        return "how many variants this score reads is not known"
    if int(known["n_variants"]) >= MOST_VARIANTS:
        return f"it reads {int(known['n_variants']):,} variants, where a module takes fewer than {MOST_VARIANTS:,}"
    return None


def score_findings(root: Path, modules: list[str] | None) -> list[Finding]:
    """Every score of the named modules' `spec/pgs.csv`; without the grades file the answer is unknown."""
    if not (root / "modules").is_dir():
        raise FileNotFoundError(f"no modules directory: {root / 'modules'}")
    grades: dict[str, dict[str, str]] = {}
    if (root / GRADES).is_file():
        with (root / GRADES).open(encoding="utf-8", newline="") as fh:
            grades = {r["pgs_id"]: r for r in csv.DictReader(fh)}
    out: list[Finding] = []
    for name in sorted(set(modules)) if modules else module_names(root):
        folder = root / "modules" / name
        path = folder / "spec" / "pgs.csv"
        if not folder.is_dir():
            out.append(Finding(Kind.NO_MODULE, name, folder, "", "no such module"))
            continue
        if not path.is_file():
            continue
        with path.open(encoding="utf-8", newline="") as fh:
            ids = [str(r.get("pgs_id") or "") for r in csv.DictReader(fh)]
        if not grades:
            out.append(Finding(Kind.NO_REFERENCE, name, path, "pgs_id",
                               f"{GRADES} is missing or empty, so {len(ids)} score(s) were not checked: unknown"))
            continue
        for score in ids:
            out.append(Finding(Kind.ROW, name, path, score))
            if why := fault(score, grades):
                out.append(Finding(Kind.RULE, name, path, score, why))
    return out
