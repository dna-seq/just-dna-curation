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
