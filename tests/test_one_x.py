"""`curate check rows` at a place on the X chromosome: two of one letter is one copy in most men, and the row says so."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from just_dna_curation.check import Kind, check_rows, named_places, one_x_findings

ROOT = Path(__file__).parents[1]
BEFORE = yaml.safe_load((Path(__file__).parent / "fixtures" / "one_x_rs12388118.yaml").read_text())  # before 6c2f5b06f
PLACES = named_places(ROOT / "modules" / "thrombophilia")


def _kinds(row: dict, name: str = "rs12388118", places: dict | None = None) -> set[Kind]:
    return {f.kind for f in one_x_findings(Path(f"{name}.yaml"), "m", row, PLACES if places is None else places)}


def test_the_clot_row_failed_before_its_sentence_for_men_and_passes_now() -> None:
    assert PLACES["rs12388118"][0] == "X"
    assert _kinds(BEFORE) == {Kind.RULE}
    assert _kinds(yaml.safe_load((ROOT / "modules/thrombophilia/rows/rs12388118.yaml").read_text())) == set()


@pytest.mark.parametrize("place, kinds", [
    (("X", 50_000_000), {Kind.RULE}),
    (("7", 50_000_000), set()),
    (("X", 1_000_000), set()),  # shared with Y: a man has two copies there too
    (("X", 155_900_000), set()),
    (None, {Kind.UNVERIFIED}),
])
def test_the_place_decides(place: tuple | None, kinds: set) -> None:
    assert _kinds(BEFORE, places={"rs12388118": place} if place else {}) == kinds


def test_a_row_named_by_its_position_needs_no_table() -> None:
    row = {k: v for k, v in BEFORE.items() if k != "rsid"}
    assert _kinds(row, "X-50000000-A-G", {}) == {Kind.RULE} and _kinds(row, "7-50000000-A-G", {}) == set()


def test_a_word_on_men_elsewhere_in_the_text_is_not_the_sentence() -> None:
    row = {"rsid": "rs1", "genotypes": [{"genotype": "A/A", "conclusion": "You carry two copies of A. Hernia is commoner in men."}]}
    assert _kinds(row, places={"rs1": ("X", 50_000_000)}) == {Kind.RULE}
    row["genotypes"][0]["conclusion"] = "Your file shows A and A: with two X chromosomes that is two copies; with one X, one copy."
    assert _kinds(row, places={"rs1": ("X", 50_000_000)}) == set()
    row["genotypes"][0]["phenotype"] = "Clots: 2 A"
    assert _kinds(row, places={"rs1": ("X", 50_000_000)}) == {Kind.RULE}


def test_the_check_reads_it_on_the_real_rows() -> None:
    found = [f for f in check_rows(ROOT, ["thrombophilia", "coronary"]) if "X chromosome" in f.detail]
    assert found == []
