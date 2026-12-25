"""`curate check scores`: each polygenic score a module carries, against just-prs's own filtered tables (RM53, D45).

Anton, 2026-12-25: scores come from his tables and not from the PGS Catalog, which nobody has filtered. Coronary had
published two scores those tables exclude, each putting all seven test genomes at the 100th percentile, and nothing
compared the two. `$PRS_TABLES` names the folder holding `catalog_scoring_flags.parquet` and
`pgs_quality_scores.parquet`; it is set on the machine and never written here. Without it the answer is unknown.
"""

from __future__ import annotations

import csv
import os
from pathlib import Path

from .check import Finding, Kind, module_names

FLAGS, QUALITY = "catalog_scoring_flags.parquet", "pgs_quality_scores.parquet"
SHIPPED = ("High", "Moderate")


def tables(folder: Path | None) -> tuple[dict[str, str], dict[str, str]] | None:
    """(excluded score -> why, score -> quality label), or None where either table cannot be read."""
    import polars as pl
    if folder is None or not all((folder / f).is_file() for f in (FLAGS, QUALITY)):
        return None
    flags = pl.read_parquet(folder / FLAGS).filter(pl.col("exclude_from_catalog"))
    labels = pl.read_parquet(folder / QUALITY)
    return (dict(zip(flags["pgs_id"], flags["reason"])), dict(zip(labels["pgs_id"], labels["quality_label"])))


def score_findings(root: Path, modules: list[str] | None) -> list[Finding]:
    """An excluded score is a failure; one with no label, or a low one, is a warning: unlabelled is unknown."""
    if not (root / "modules").is_dir():
        raise FileNotFoundError(f"no modules directory: {root / 'modules'}")
    value = os.environ.get("PRS_TABLES", "")
    known = tables(Path(value) if value else None)
    out: list[Finding] = []
    for name in sorted(set(modules)) if modules else module_names(root):
        folder = root / "modules" / name
        if not folder.is_dir():
            out.append(Finding(Kind.NO_MODULE, name, folder, "", "no such module"))
            continue
        path = folder / "spec" / "pgs.csv"
        if not path.is_file():
            continue
        with path.open(encoding="utf-8", newline="") as fh:
            ids = [str(r.get("pgs_id") or "") for r in csv.DictReader(fh)]
        if known is None:
            out.append(Finding(Kind.NO_REFERENCE, name, path, "pgs_id",
                               f"PRS_TABLES names no folder holding {FLAGS} and {QUALITY}, so {len(ids)} score(s) "
                               f"were not checked: unknown"))
            continue
        excluded, labels = known
        for score in ids:
            out.append(Finding(Kind.ROW, name, path, score))
            if score in excluded:
                out.append(Finding(Kind.RULE, name, path, score, f"just-prs excludes this score: {excluded[score]}"))
            elif labels.get(score) not in SHIPPED:
                out.append(Finding(Kind.UNVERIFIED, name, path, score,
                                   f"just-prs labels it {labels.get(score) or 'nothing'}, where D45 ships High and "
                                   f"Moderate"))
    return out
