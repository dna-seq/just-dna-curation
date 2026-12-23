"""`curate seed` on the repository's real coronary spec tables, copied into a temporary tree."""

from __future__ import annotations

import shutil
import json
from pathlib import Path

import pytest
from typer.testing import CliRunner

from just_dna_curation.cli import app
from just_dna_curation.seed import PANEL_TABLES, SEED_TABLES

REPO = Path(__file__).resolve().parent.parent


@pytest.fixture()
def tree(tmp_path: Path) -> Path:
    spec = tmp_path / "modules" / "coronary" / "spec"
    spec.mkdir(parents=True)
    for t in SEED_TABLES:
        shutil.copy(REPO / "modules" / "coronary" / "spec" / t, spec / t)
    return tmp_path


def run(tree: Path, module: str = "coronary"):
    return CliRunner().invoke(app, ["seed", module, "--root", str(tree)])


def test_seed_copies_the_spec_tables_byte_for_byte(tree: Path) -> None:
    result = run(tree)
    assert result.exit_code == 0, result.output
    folder = tree / "modules" / "coronary"
    for t in SEED_TABLES:
        assert (folder / "seed" / t).read_bytes() == (folder / "spec" / t).read_bytes()


def test_seed_is_copied_once(tree: Path) -> None:
    assert run(tree).exit_code == 0
    seed = tree / "modules" / "coronary" / "seed" / "variants.csv"
    seed.write_bytes(b"edited")
    result = run(tree)
    assert result.exit_code == 1 and isinstance(result.exception, SystemExit), result.exception
    assert "copied once" in result.output
    assert seed.read_bytes() == b"edited"  # nothing touched


def test_seed_refuses_a_missing_table_and_writes_nothing(tree: Path) -> None:
    (tree / "modules" / "coronary" / "spec" / "studies.csv").unlink()
    assert run(tree).exit_code == 2
    assert not (tree / "modules" / "coronary" / "seed").exists()


def test_seed_refuses_a_missing_module(tree: Path) -> None:
    assert run(tree, "nosuch").exit_code == 2


def test_the_committed_seeds_are_the_pulled_tables() -> None:
    """Every module's seed is its spec table as pulled (polygon 2.0.1, e6f7d0a), which RM5 left unchanged."""
    import subprocess

    pulled_modules = set(subprocess.run(["git", "ls-tree", "--name-only", "e6f7d0a", "modules/"], cwd=REPO,
                                        capture_output=True, text=True, check=True).stdout.split())
    for folder in sorted(p for p in (REPO / "modules").iterdir()
                         if (p / "seed").is_dir() and f"modules/{p.name}" in pulled_modules):
        for t in SEED_TABLES:
            pulled = subprocess.run(["git", "show", f"e6f7d0a:modules/{folder.name}/spec/{t}"], cwd=REPO,
                                    capture_output=True, check=True).stdout
            assert (folder / "seed" / t).read_bytes() == pulled, f"{folder.name}/seed/{t}"


def test_a_new_module_gets_an_empty_seed_with_the_published_modules_headers(tmp_path: Path) -> None:
    # A new module's seed carries the installed just-dna-format's authored columns. Coronary's seed was frozen
    # under an older format, so its header is those columns minus the ones added since, in the same order.
    from just_dna_curation.cli import new_module_folder
    from just_dna_curation.seed import authored_headers
    target = new_module_folder(tmp_path, "sleep_test", "Sleep test", "")
    for name, header in authored_headers().items():
        assert (target / "seed" / name).read_bytes() == ",".join(header).encode() + b"\r\n"
        published = (REPO / "modules" / "coronary" / "seed" / name).read_bytes().split(b"\r\n")[0].decode().split(",")
        assert [c for c in header if c in published] == published, name


# ---- `curate seed --add`: a seed grows, and never rewrites what it holds

PANEL = REPO / "modules" / "drug_response" / "panels" / "cyp2c19"


def panel_into(tree: Path, *tables: str) -> None:
    for t in tables:
        shutil.copy(PANEL / t, tree / "modules" / "coronary" / "spec" / t)


def seed_dir(tree: Path) -> Path:
    return tree / "modules" / "coronary" / "seed"


def test_add_copies_the_tables_the_seed_lacks_and_rewrites_none(tree: Path) -> None:
    runner = CliRunner()
    assert runner.invoke(app, ["seed", "coronary", "--root", str(tree)]).exit_code == 0
    before = {p.name: p.read_bytes() for p in seed_dir(tree).iterdir()}
    panel_into(tree, *PANEL_TABLES)
    r = runner.invoke(app, ["seed", "coronary", "--root", str(tree), "--add"])
    assert r.exit_code == 0, r.output
    assert all(t in r.output for t in PANEL_TABLES)
    after = {p.name: p.read_bytes() for p in seed_dir(tree).iterdir()}
    assert set(after) == set(before) | set(PANEL_TABLES)
    assert {k: after[k] for k in before} == before  # every table already seeded is byte for byte what it was
    for t in PANEL_TABLES:
        assert after[t] == (PANEL / t).read_bytes()


def test_add_leaves_a_changed_spec_table_alone(tree: Path) -> None:
    runner = CliRunner()
    runner.invoke(app, ["seed", "coronary", "--root", str(tree)])
    frozen = (seed_dir(tree) / "variants.csv").read_bytes()
    spec = tree / "modules" / "coronary" / "spec" / "variants.csv"
    spec.write_bytes(spec.read_bytes() + b"\r\n")  # the spec moves on, as it does after an export
    panel_into(tree, "diplotypes.csv")
    assert runner.invoke(app, ["seed", "coronary", "--root", str(tree), "--add"]).exit_code == 0
    assert (seed_dir(tree) / "variants.csv").read_bytes() == frozen


def test_add_without_a_seed_or_with_nothing_to_add_exits_2(tree: Path) -> None:
    runner = CliRunner()
    r = runner.invoke(app, ["seed", "coronary", "--root", str(tree), "--add"])
    assert r.exit_code == 2 and "does not exist" in r.output
    runner.invoke(app, ["seed", "coronary", "--root", str(tree)])
    r = runner.invoke(app, ["seed", "coronary", "--root", str(tree), "--add"])
    assert r.exit_code == 2 and "nothing to add" in r.output


def test_add_refuses_half_a_variant_pair(tree: Path) -> None:
    runner = CliRunner()
    m = tree / "modules" / "coronary"
    (m / "seed").mkdir()
    shutil.copy(PANEL / "diplotypes.csv", m / "seed" / "diplotypes.csv")
    (m / "spec" / "studies.csv").unlink()
    r = runner.invoke(app, ["seed", "coronary", "--root", str(tree), "--add"])
    assert r.exit_code == 2 and "without studies.csv" in r.output
    assert sorted(p.name for p in (m / "seed").iterdir()) == ["diplotypes.csv"]


def test_a_pull_records_where_it_came_from_and_states_rather_than_guesses_its_commit(tmp_path: Path) -> None:
    """RM33. A frozen seed is worth having because a reader can take it for the panel's own words, and twice it
    has held ours instead; neither time did the file say anything about where its contents came from."""
    from just_dna_curation.seed import PULL_RECORD, write_pull_record
    path = write_pull_record(tmp_path / "m", "https://registry.invalid/", "ns", "mod", "1.2.3")
    assert path == tmp_path / "m" / "seed" / PULL_RECORD
    record = json.loads(path.read_text())
    assert (record["registry"], record["namespace"], record["name"], record["version"]) == \
        ("https://registry.invalid", "ns", "mod", "1.2.3")
    assert record["commit"] == "" and "commit" in record["note"]
    assert record["pulled_at"].endswith("Z") and record["pulled_at"][:2] == "20"
