"""`curate seed` on the repository's real coronary spec tables, copied into a temporary tree."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest
from typer.testing import CliRunner

from just_dna_curation.cli import app
from just_dna_curation.seed import SEED_TABLES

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
