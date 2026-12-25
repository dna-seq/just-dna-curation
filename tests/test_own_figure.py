"""A genotype's own `effect_size`: two copies of factor V Leiden carry 11.45 where the row's figure, 4.22, is for one.
On the repository's own thrombophilia module; every expected value is read from its rows at run time."""

import csv
import io
import shutil
from pathlib import Path

import pytest
import yaml

from just_dna_curation.check import FAILING, Kind, check_rows
from just_dna_curation.export import export_module

REPO = Path(__file__).resolve().parent.parent
MODULE, ROW = "thrombophilia", "rs6025"


@pytest.fixture()
def tree(tmp_path: Path) -> Path:
    for d in sorted((REPO / "modules").iterdir()):
        if (d / "seed").is_dir():
            shutil.copytree(d / "seed", tmp_path / "modules" / d.name / "seed")
    shutil.copytree(REPO / "modules" / MODULE, tmp_path / "modules" / MODULE, dirs_exist_ok=True)
    shutil.copytree(REPO / "corpus", tmp_path / "corpus")
    return tmp_path


def _change(tree: Path, change) -> dict:
    path = tree / "modules" / MODULE / "rows" / f"{ROW}.yaml"
    row = yaml.safe_load(path.read_text())
    for g in row["genotypes"]:
        g.pop("effect_size", None)
    change(row)
    path.write_text(yaml.safe_dump(row, sort_keys=False, allow_unicode=True))
    return row


def _of(row: dict, genotype: str) -> dict:
    return next(g for g in row["genotypes"] if g["genotype"] == genotype)


def _two_copies(row: dict) -> float:
    return next(s["effect_size"] for s in row["studies"] if "two copies" in (s.get("effect_unit") or ""))


def _faults(tree: Path) -> list[str]:
    return [f.detail for f in check_rows(tree, [MODULE])
            if f.kind in FAILING and f.path.stem == ROW and f.where.endswith("effect_size")]


def _sizes(tree: Path) -> dict[str, float]:
    text = export_module(tree, MODULE).variants or ""
    return {r["genotype"]: float(r["effect_size"]) for r in csv.DictReader(io.StringIO(text)) if r["rsid"] == ROW}


def test_the_figure_is_written_on_its_own_line_and_nowhere_else(tree: Path) -> None:
    row = _change(tree, lambda r: None)
    one, two = row["effect"]["effect_size"], _two_copies(row)
    assert one != two and set(_sizes(tree).values()) == {one}
    _change(tree, lambda r: _of(r, "T/T").update(effect_size=two))
    assert _faults(tree) == [] and _sizes(tree) == {"C/C": one, "C/T": one, "T/T": two}


def test_a_figure_no_study_of_the_row_states_is_refused(tree: Path) -> None:
    _change(tree, lambda r: _of(r, "T/T").update(effect_size=_two_copies(r) + 1))
    assert len(_faults(tree)) == 1 and "no study" in _faults(tree)[0]
    _change(tree, lambda r: _of(r, "T/T").update(effect_size="eleven"))
    assert "is not a number" in _faults(tree)[0]


def test_a_genotype_without_the_effect_allele_has_no_figure_of_its_own(tree: Path) -> None:
    _change(tree, lambda r: _of(r, "C/C").update(effect_size=_two_copies(r)))
    assert any("carries no T" in d for d in _faults(tree))


def test_a_weighted_row_may_not_have_one() -> None:
    from just_dna_curation.check import own_figure_problems
    row = yaml.safe_load((REPO / "modules" / MODULE / "rows" / f"{ROW}.yaml").read_text())
    g = {"genotype": "T/T", "effect_size": _two_copies(row)}
    assert own_figure_problems(g, row, unweighted=True) == []
    assert len(own_figure_problems(g, row, unweighted=False)) == 1


def test_a_genotype_no_study_measured_carries_no_figure(tree: Path) -> None:
    """The curator, 2026-12-25: 72 rows of the rare deficiencies printed the one-copy figure for two copies, beside a text
    saying two copies were not studied. A headline that says so passes without a multiple, and its line has no figure."""
    row = _change(tree, lambda r: None)
    two = _of(row, "T/T")
    assert any(ch.isdigit() for ch in two["phenotype"].split(":", 1)[1].replace("2 T", ""))  # it prints a multiple now

    def lines() -> dict[str, str]:
        text = export_module(tree, MODULE).variants or ""
        return {r["genotype"]: r["effect_size"] for r in csv.DictReader(io.StringIO(text)) if r["rsid"] == ROW}

    def headline_faults() -> list[str]:
        return [f.detail for f in check_rows(tree, [MODULE])
                if f.kind in FAILING and f.path.stem == ROW and f.where.endswith("phenotype")]

    _change(tree, lambda r: _of(r, "T/T").update(phenotype="Blood clots: 2 T"))
    assert headline_faults(), "a carrier's headline with no multiple and no reason fails"
    _change(tree, lambda r: _of(r, "T/T").update(phenotype="Blood clots: 2 T, not studied"))
    assert headline_faults() == []
    got = lines()
    assert got["T/T"] == "" and got["C/T"] == str(row["effect"]["effect_size"])
