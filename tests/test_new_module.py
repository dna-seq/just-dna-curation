from pathlib import Path

import pytest
import typer
import yaml

from just_dna_curation.cli import new_module_folder


def test_new_module_writes_a_spec_that_names_the_module(tmp_path: Path) -> None:
    target = new_module_folder(tmp_path, "my_trait", "My trait", "One line")
    spec = yaml.safe_load((target / "spec" / "module_spec.yaml").read_text())
    assert spec["module"]["name"] == target.name == "my_trait"
    assert spec["module"]["title"] == "My trait"
    assert {p.name for p in target.iterdir()} == {"spec", "seed", "rows", "REQUIREMENTS.md", "PROGRESS.md"}
    assert "My trait" in (target / "REQUIREMENTS.md").read_text()


def test_a_module_is_added_once(tmp_path: Path) -> None:
    new_module_folder(tmp_path, "my_trait", "My trait", "")
    before = (tmp_path / "modules" / "my_trait" / "REQUIREMENTS.md").read_text()
    with pytest.raises(typer.BadParameter):
        new_module_folder(tmp_path, "my_trait", "Other", "")
    assert (tmp_path / "modules" / "my_trait" / "REQUIREMENTS.md").read_text() == before


@pytest.mark.parametrize("name", ["", "My_Trait", "9lives", "trait-x", "ünï", "../escape"])
def test_a_malformed_name_is_refused(tmp_path: Path, name: str) -> None:
    with pytest.raises(typer.BadParameter):
        new_module_folder(tmp_path, name, "T", "")
    assert not (tmp_path / "modules").exists()


def test_a_new_modules_spec_fails_strict_validation_only_for_having_no_table_yet(tmp_path: Path) -> None:
    import subprocess
    import sys
    target = new_module_folder(tmp_path, "my_trait", "My trait", "One line")
    out = subprocess.run([str(Path(sys.executable).parent / "just-dna-compiler"), "validate", "--strict",
                          str(target / "spec")], capture_output=True, text=True)
    out = out.stdout + out.stderr
    errors = [line.strip() for line in out.splitlines() if line.strip().startswith("error:")]
    assert errors == ["error: module has no recognized table: add variants.csv or a 0.4 table (e.g. "
                      "pharm_variants.csv, diplotypes.csv, pgs.csv)."]
