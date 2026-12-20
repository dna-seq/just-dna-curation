"""A module's seed: its spec tables as they were before any curated row, frozen in `modules/<m>/seed/`.

The export (RM3) writes `spec/variants.csv` and `spec/studies.csv` from the rows and this seed, never from the
tables it writes, so a second export reads the same input as the first. The seed is copied once and never edited."""

from __future__ import annotations

import shutil
from pathlib import Path

SEED_TABLES = ("variants.csv", "studies.csv")
# a star-allele panel's tables (format 0.11 pgx): seeded where the spec has them; diplotypes.csv is what diplotype rows
# replace lines of, the other two are carried to the export unchanged
PANEL_TABLES = ("diplotypes.csv", "haplotypes.csv", "allele_function.csv")


class SeedExists(Exception):
    """The module already has a seed: it is copied once."""


def seed_tables(spec: Path) -> list[str]:
    """The tables a spec directory seeds: variants.csv and studies.csv together, and a panel's tables where it has
    diplotypes.csv. Raises FileNotFoundError when it has neither, or one of the variant pair without the other."""
    have = {t for t in (*SEED_TABLES, *PANEL_TABLES) if (spec / t).is_file()}
    pair = [t for t in SEED_TABLES if t in have]
    if len(pair) == 1:
        raise FileNotFoundError(f"{spec} has {pair[0]} without {next(t for t in SEED_TABLES if t not in have)}: "
                                "nothing to seed from")
    if not pair and "diplotypes.csv" not in have:
        raise FileNotFoundError(f"{spec} lacks variants.csv and studies.csv, and diplotypes.csv: nothing to seed from")
    return [t for t in (*SEED_TABLES, *PANEL_TABLES) if t in have and (pair or t in PANEL_TABLES)]


def seed_module(module_dir: Path) -> Path:
    """Copy the spec's tables (`seed_tables`) byte for byte into `seed/`. Raises FileNotFoundError when there is
    nothing to seed from (nothing written), SeedExists when `seed/` exists (nothing touched)."""
    seed = module_dir / "seed"
    if seed.exists():
        raise SeedExists(f"{seed} exists; a module's seed is copied once and never edited")
    tables = seed_tables(module_dir / "spec")
    seed.mkdir()
    for t in tables:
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
