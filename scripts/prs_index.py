"""Writes index/prs_grades.csv: every polygenic score just-prs holds, with its grade, size, whether it is excluded,
and the trait of the test its grade comes from.

Run in just-prs's own environment, never this repository's, so the grade is theirs and not a copy of it:

    <just-prs>/.venv/bin/python scripts/prs_index.py <just-prs cache folder> index/prs_grades.csv
"""

import csv
import sys
from pathlib import Path

from just_prs.prs_catalog import PRSCatalog
from just_prs.quality import classify_synthetic_quality, synthetic_quality_score

cache, out = Path(sys.argv[1]), Path(sys.argv[2])
catalog = PRSCatalog(cache_dir=cache)
excluded = set(catalog.excluded_catalog_pgs_ids())
best = {r["pgs_id"]: r for r in catalog.best_performance().collect().iter_rows(named=True)}
rows = []
for r in catalog.scores(include_excluded=True).collect().sort("pgs_id").iter_rows(named=True):
    p = best.get(r["pgs_id"]) or {}
    grade = synthetic_quality_score(auroc=p.get("auroc_estimate"), cindex=p.get("cindex_estimate"),
                                    or_estimate=p.get("or_estimate"), hr_estimate=p.get("hr_estimate"),
                                    beta_estimate=p.get("beta_estimate"), n_individuals=p.get("n_individuals"))
    rows.append([r["pgs_id"], r["trait_reported"], r["n_variants"], classify_synthetic_quality(grade)[0],
                 round(grade, 1), "yes" if r["pgs_id"] in excluded else "no", p.get("trait_reported") or ""])
if not rows or not excluded:
    sys.exit("the catalogue or its excluded list came back empty: nothing written")
with out.open("w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["pgs_id", "trait", "n_variants", "grade", "synthetic_score", "excluded", "tested_on"])
    w.writerows(rows)
print(f"{len(rows)} scores, {len(excluded)} excluded")
