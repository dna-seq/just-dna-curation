"""A module's seed: its spec tables as they were before any curated row, frozen in `modules/<m>/seed/`.

The export (RM3) writes `spec/variants.csv` and `spec/studies.csv` from the rows and this seed, never from the
tables it writes, so a second export reads the same input as the first. The seed is copied once and never edited."""

from __future__ import annotations

import json
import shutil
from datetime import UTC, datetime
from pathlib import Path

SEED_TABLES = ("variants.csv", "studies.csv")
# a star-allele panel's tables (format 0.11 pgx): seeded where the spec has them; diplotypes.csv is what diplotype rows
# replace lines of, the other two are carried to the export unchanged
PANEL_TABLES = ("diplotypes.csv", "haplotypes.csv", "allele_function.csv")
# a result read at one place of a gene, per medicine (just-dna-format's pharm-variant table): seeded where the spec
# has it, alone or beside the others; pharm-variant rows replace lines of it
PHARM_TABLE = "pharm_variants.csv"


PULL_RECORD = "PULL.json"  # seed/PULL.json: where the module was pulled from, read by `curate check seed` (RM33)


def write_pull_record(module_dir: Path, registry: str, namespace: str, name: str, version: str) -> Path:
    """Record where this module was pulled from, beside the seed the pull froze (RM33).

    The whole worth of a frozen seed is that a reader can take it for the panel's own words, and twice now it has
    held ours instead: once a callability flag, once 3,705 lines of prose written for a reader. Neither was a lie
    anybody told; both are what happens when a file says nothing about where its contents came from.

    `commit` is left empty on purpose and is not guessed. A pull cannot know the commit it will land in, and a
    provenance invented from a git search is worse than a stated absence, because it reads as checked. The commit
    that added this file is the pull's commit, which is a fact git holds and nobody has to remember.
    """
    seed = module_dir / "seed"
    seed.mkdir(parents=True, exist_ok=True)
    record = {"registry": registry.rstrip("/"), "namespace": namespace, "name": name, "version": version,
              "commit": "", "pulled_at": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
              "note": "written by `curate pull`; commit empty until this pull is committed, and it is the commit "
                      "that added this file"}
    path = seed / PULL_RECORD
    path.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return path


class SeedExists(Exception):
    """The module already has a seed: it is copied once."""


class SeedTableExists(Exception):
    """A table the seed already holds: a seed grows, and what it holds is never rewritten."""


def seed_tables(spec: Path) -> list[str]:
    """The tables a spec directory seeds: variants.csv and studies.csv together, and a panel's tables where it has
    diplotypes.csv. Raises FileNotFoundError when it has neither, or one of the variant pair without the other."""
    have = {t for t in (*SEED_TABLES, *PANEL_TABLES, PHARM_TABLE) if (spec / t).is_file()}
    pair = [t for t in SEED_TABLES if t in have]
    if len(pair) == 1:
        raise FileNotFoundError(f"{spec} has {pair[0]} without {next(t for t in SEED_TABLES if t not in have)}: "
                                "nothing to seed from")
    if not pair and "diplotypes.csv" not in have and PHARM_TABLE not in have:
        raise FileNotFoundError(f"{spec} lacks variants.csv and studies.csv, diplotypes.csv and {PHARM_TABLE}: "
                                "nothing to seed from")
    return [t for t in (*SEED_TABLES, *PANEL_TABLES, PHARM_TABLE) if t in have and (pair or t not in SEED_TABLES)]


def add_to_seed(module_dir: Path) -> list[str]:
    """The spec tables the seed does not yet hold, copied into it; the names added, in order.

    A module whose evidence grows a kind of table it did not have (statin_response, seeded before the panel tables
    existed, adding a gene whose claims are keyed on an allele pair) cannot be seeded again: `seed_module` refuses a
    seed that exists, and that refusal is what makes a seed worth trusting. So a seed **grows**: a table it lacks is
    copied in, a table it holds is never rewritten, and git says when each arrived.

    Raises FileNotFoundError when there is no seed to add to (run `curate seed` first) or the spec has no table the
    seed lacks, and SeedTableExists never — a table already there is simply not among the ones added."""
    seed = module_dir / "seed"
    if not seed.is_dir():
        raise FileNotFoundError(f"{seed} does not exist: `curate seed` freezes a module's first tables")
    have = {p.name for p in seed.iterdir()}
    missing = [t for t in (*SEED_TABLES, *PANEL_TABLES, PHARM_TABLE)
               if (module_dir / "spec" / t).is_file() and t not in have]
    pair = [t for t in SEED_TABLES if t in missing]
    if len(pair) == 1:
        other = next(t for t in SEED_TABLES if t != pair[0])
        raise FileNotFoundError(f"{module_dir / 'spec'} would add {pair[0]} without {other}: the two are seeded together")
    if not missing:
        raise FileNotFoundError(f"{seed} already holds every table {module_dir / 'spec'} has: nothing to add")
    for t in missing:
        shutil.copyfile(module_dir / "spec" / t, seed / t)
    return missing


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
