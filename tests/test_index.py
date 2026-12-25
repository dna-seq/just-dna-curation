"""The joint index, built from copies of the repository's real modules and corpus; expectations computed from them."""

import csv
import shutil
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from just_dna_curation import index
from just_dna_curation.cli import app

REPO = Path(__file__).resolve().parents[1]


@pytest.fixture
def tree(tmp_path: Path) -> Path:
    for part in ("modules", "corpus"):
        shutil.copytree(REPO / part, tmp_path / part)
    return tmp_path


def table(text: str) -> list[dict]:
    return list(csv.DictReader(text.splitlines()))


def real_rows(root: Path) -> dict[tuple[str, str], dict]:
    """Keyed as the index keys them: the row's rsid, else (a row named by its position) its file name."""
    out = {}
    for p in sorted((root / "modules").glob("*/rows/*.yaml")):
        row = yaml.safe_load(p.read_text())
        out[(p.parent.parent.name, row["rsid"] if isinstance(row.get("rsid"), str) else p.stem)] = row
    return out


def test_every_seed_variant_and_every_row_is_listed_once_per_module(tree: Path) -> None:
    variants = table(index.build(tree)["variants.csv"])
    listed = {(v["module"], v["rsid"]) for v in variants}
    seeds = {(p.parent.parent.name, r["rsid"]) for p in (tree / "modules").glob("*/seed/variants.csv")
             for r in csv.DictReader(p.open(newline="")) if r["rsid"]}
    rows = real_rows(tree)
    assert listed == seeds | set(rows)
    assert len(variants) == len(listed)
    for v in variants:
        assert (v["curated"] == "yes") == ((v["module"], v["rsid"]) in rows)
        if v["curated"] == "yes":
            row = rows[(v["module"], v["rsid"])]
            assert "tier" in row or row["verdict"] == "dropped"  # a dropped row may have none (docs/FORMATS.md)
            assert (v["verdict"], v["tier"]) == (row["verdict"], row["tier"]["value"] if "tier" in row else "")


def test_every_cited_note_names_the_modules_that_curated_it(tree: Path) -> None:
    studies = {s["key"]: s for s in table(index.build(tree)["studies.csv"])}
    for (module, rsid), row in real_rows(tree).items():
        for study in row.get("studies") or []:
            entry = studies[study["note"]]
            assert module in entry["curated_in"].split("|") and rsid in entry["rsids"].split("|")


def test_a_seed_citation_is_listed_though_no_note_exists(tree: Path) -> None:
    studies = {s["key"]: s for s in table(index.build(tree)["studies.csv"])}
    for p in sorted((tree / "modules").glob("*/seed/studies.csv")):
        for r in csv.DictReader(p.open(newline="")):
            if r["pmid"].strip().isdigit():
                assert p.parent.parent.name in studies[f"pmid-{r['pmid'].strip()}"]["seed_cites_in"].split("|")


def test_two_builds_give_the_same_bytes(tree: Path) -> None:
    assert index.build(tree) == index.build(tree)


def test_check_says_stale_until_written_and_after_a_row_changes(tree: Path) -> None:
    runner = CliRunner()
    assert runner.invoke(app, ["index", "--check", "--root", str(tree)]).exit_code == 1  # nothing written yet
    assert runner.invoke(app, ["index", "--root", str(tree)]).exit_code == 0
    assert runner.invoke(app, ["index", "--check", "--root", str(tree)]).exit_code == 0
    row_path = sorted((tree / "modules").glob("*/rows/*.yaml"))[0]
    row = yaml.safe_load(row_path.read_text())
    row["verdict"], row["verdict_reason"] = "dropped", "a test"
    row_path.write_text(yaml.safe_dump(row, sort_keys=False))
    result = runner.invoke(app, ["index", "--check", "--root", str(tree)])
    assert result.exit_code == 1 and "variants.csv" in result.output
