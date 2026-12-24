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


# ---------------------------------------------------------------------------------------------------------------
# the build a module's positions are read on (RM48): a dog module scaffolded before this said GRCh38

def test_a_module_of_another_species_carries_its_own_assembly(tmp_path: Path) -> None:
    target = new_module_folder(tmp_path, "dog_test", "Dog test", "", "CanFam3.1")
    spec = yaml.safe_load((target / "spec" / "module_spec.yaml").read_text())
    assert spec["genome_build"] == "CanFam3.1"


def test_the_build_is_human_only_because_nothing_said_otherwise(tmp_path: Path) -> None:
    target = new_module_folder(tmp_path, "my_trait", "My trait", "")
    assert yaml.safe_load((target / "spec" / "module_spec.yaml").read_text())["genome_build"] == "GRCh38"


def test_an_assembly_the_library_does_not_name_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    import just_dna_curation.cli as cli
    monkeypatch.setattr(cli, "known_assemblies", lambda: frozenset({"GRCh38", "CanFam3.1"}))
    with pytest.raises(typer.BadParameter):
        new_module_folder(tmp_path, "dog_test", "Dog test", "", "CanFam9.9")
    assert not (tmp_path / "modules").exists()


def test_where_the_library_names_no_assembly_the_build_is_unknown_rather_than_refused(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # the pinned 0.13 library holds the human contigs alone and no assembly table; refusing every non-human
    # build there would be this repository deciding what the format has not yet said
    import just_dna_curation.cli as cli
    monkeypatch.setattr(cli, "known_assemblies", lambda: None)
    target = new_module_folder(tmp_path, "dog_test", "Dog test", "", "CanFam3.1")
    assert yaml.safe_load((target / "spec" / "module_spec.yaml").read_text())["genome_build"] == "CanFam3.1"


# the species a non-human module states (RM48): the library states the taxon, the spec declares the field,
# and on the pinned 0.13.x the key is forbidden outright rather than ignored

def _scaffold(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, taxon: int | None, takes: bool,
              build: str = "CanFam3.1") -> dict:
    import just_dna_curation.cli as cli
    monkeypatch.setattr(cli, "assembly_taxon", lambda _build: taxon)
    monkeypatch.setattr(cli, "spec_takes_species", lambda: takes)
    target = new_module_folder(tmp_path, "dog_test", "Dog test", "", build)
    return yaml.safe_load((target / "spec" / "module_spec.yaml").read_text())


def test_a_non_human_module_states_the_taxon_the_library_gives(tmp_path: Path,
                                                               monkeypatch: pytest.MonkeyPatch) -> None:
    spec = _scaffold(tmp_path, monkeypatch, taxon=9615, takes=True)
    assert spec["species"] == 9615
    assert spec["genome_build"] == "CanFam3.1"
    assert "species_name" not in spec  # the library states a taxon and no binomial; one invented here is ours


def test_a_human_module_states_no_species(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    spec = _scaffold(tmp_path, monkeypatch, taxon=9606, takes=True, build="GRCh38")
    assert "species" not in spec


def test_the_species_is_withheld_where_the_spec_forbids_the_key(tmp_path: Path,
                                                                monkeypatch: pytest.MonkeyPatch) -> None:
    # the pinned 0.13.x: ModuleSpecConfig forbids extras, so a species line refuses the whole spec
    spec = _scaffold(tmp_path, monkeypatch, taxon=9615, takes=False)
    assert "species" not in spec


def test_no_species_where_the_library_states_no_taxon(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    spec = _scaffold(tmp_path, monkeypatch, taxon=None, takes=True)
    assert "species" not in spec


def test_the_pinned_library_decides_this_rather_than_the_test(tmp_path: Path) -> None:
    # no monkeypatching: whatever is installed, a scaffolded spec validates against it
    import just_dna_curation.cli as cli
    from just_dna_format.spec import ModuleSpecConfig
    build = "CanFam3.1" if (cli.known_assemblies() or set()) >= {"CanFam3.1"} else "GRCh38"
    target = new_module_folder(tmp_path, "dog_test", "Dog test", "One line", build)
    ModuleSpecConfig(**yaml.safe_load((target / "spec" / "module_spec.yaml").read_text()))
