"""A module's seed: its spec tables as they were before any curated row, frozen in `modules/<m>/seed/`.

The export (RM3) writes `spec/variants.csv` and `spec/studies.csv` from the rows and this seed, never from the
tables it writes, so a second export reads the same input as the first. The seed is copied once and never edited."""

from __future__ import annotations

import shutil
from pathlib import Path

SEED_TABLES = ("variants.csv", "studies.csv")


class SeedExists(Exception):
    """The module already has a seed: it is copied once."""


def seed_module(module_dir: Path) -> Path:
    """Copy `spec/variants.csv` and `spec/studies.csv` byte for byte into `seed/`. Raises FileNotFoundError when a
    table is missing (nothing written), SeedExists when `seed/` exists (nothing touched)."""
    seed = module_dir / "seed"
    if seed.exists():
        raise SeedExists(f"{seed} exists; a module's seed is copied once and never edited")
    missing = [t for t in SEED_TABLES if not (module_dir / "spec" / t).is_file()]
    if missing:
        raise FileNotFoundError(f"{module_dir / 'spec'} lacks {', '.join(missing)}: nothing to seed from")
    seed.mkdir()
    for t in SEED_TABLES:
        shutil.copyfile(module_dir / "spec" / t, seed / t)
    return seed


# Fields just-dna-format stamps when it loads a variant line, never authored, so never a column of variants.csv.
STAMPED_VARIANT_FIELDS = frozenset({"variant_key", "authored_ident", "locus_index", "locus_count"})


def authored_headers() -> dict[str, list[str]]:
    """The authored columns of variants.csv and studies.csv, in just-dna-format 0.11's own field order."""
    from just_dna_format.spec import StudyRow, VariantRow
    return {"variants.csv": [f for f in VariantRow.model_fields if f not in STAMPED_VARIANT_FIELDS],
            "studies.csv": list(StudyRow.model_fields)}


def empty_seed(module_dir: Path) -> Path:
    """A new module's seed: the two tables with their headers and no line, so its every row is curated. Raises
    SeedExists when `seed/` exists."""
    seed = module_dir / "seed"
    if seed.exists():
        raise SeedExists(f"{seed} exists; a module's seed is copied once and never edited")
    seed.mkdir(parents=True)
    for name, header in authored_headers().items():
        (seed / name).write_text(",".join(header) + "\r\n", encoding="utf-8")
    return seed
