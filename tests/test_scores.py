"""`curate check scores` (RM53): a grades file written by the test, and the repository's own."""

import csv
from pathlib import Path

from just_dna_curation import check as c
from just_dna_curation.check import Kind
from just_dna_curation.scores import GRADES, MOST_VARIANTS, fault, same_trait, score_findings

ROWS = {"PGS1": (3000, "High", "no"), "PGS2": (3000, "High", "yes"), "PGS3": (3000, "Low", "no"),
        "PGS4": (MOST_VARIANTS, "High", "no"), "PGS5": (MOST_VARIANTS - 1, "Moderate", "no"), "PGS6": ("", "High", "no")}


def _world(tmp_path: Path, ids: list[str], grades: bool = True) -> None:
    spec = tmp_path / "modules" / "m" / "spec"
    spec.mkdir(parents=True)
    (spec / "pgs.csv").write_text("pgs_id,note\n" + "".join(f"{i},x\n" for i in ids))
    if grades:
        (tmp_path / GRADES).parent.mkdir()
        (tmp_path / GRADES).write_text("pgs_id,trait,n_variants,grade,synthetic_score,excluded,tested_on\n" + "".join(
            f"{k},tanning,{n},{g},50,{x},Skin tanning\n" for k, (n, g, x) in ROWS.items()))


def test_only_a_small_well_graded_score_that_is_not_excluded_passes(tmp_path: Path) -> None:
    _world(tmp_path, [*ROWS, "PGS9"])
    found = score_findings(tmp_path, ["m"])
    assert [f.where for f in found if f.kind is Kind.RULE] == ["PGS2", "PGS3", "PGS4", "PGS6", "PGS9"]
    assert len([f for f in found if f.kind is Kind.ROW]) == len(ROWS) + 1


def test_without_the_grades_the_answer_is_unknown(tmp_path: Path) -> None:
    _world(tmp_path, ["PGS1"], grades=False)
    found = score_findings(tmp_path, ["m"])
    assert [f.kind for f in found] == [Kind.NO_REFERENCE] and c.exit_code(found) == 4


def test_every_kind_of_finding_has_a_class() -> None:
    """`no_reference` was in none, so an allele or indel check that could read nothing exited 0, a pass."""
    classed = c.FAILING | c.INPUT_MISSING | c.UNKNOWN | c.WARNING | c.INFO | c.PASSING
    assert set(Kind) - classed == set()


def test_the_committed_grades_know_the_scores_coronary_had_to_drop() -> None:
    with (Path(__file__).parents[1] / GRADES).open(encoding="utf-8", newline="") as fh:
        grades = {r["pgs_id"]: r for r in csv.DictReader(fh)}
    assert "excludes" in (fault("PGS000018", grades) or "") and "excludes" in (fault("PGS003725", grades) or "")
    assert fault("PGS004309", grades) is None


def test_a_score_tested_on_another_trait_fails_whatever_its_grade() -> None:
    """The committed index: lean mass was tested on heart failure, and the dementia score's test is named by initials."""
    with (Path(__file__).parents[1] / GRADES).open(encoding="utf-8", newline="") as fh:
        grades = {r["pgs_id"]: r for r in csv.DictReader(fh)}
    assert "heart failure" in (fault("PGS005315", grades) or "")
    for score in ("PGS004008", "PGS002955", "PGS000115", "PGS001098", "PGS001022"):
        assert fault(score, grades) is None, score


def test_a_common_word_does_not_make_two_traits_one() -> None:
    assert not same_trait("Coronary heart disease", "Incident heart failure")
    assert same_trait("HDL cholesterol", "HDL")
    assert same_trait("Triglycerides", "Serum triglyceride (TG) levels")
    assert same_trait("AD", "ad")


def test_a_score_nobody_tested_fails() -> None:
    row = {"trait": "Height", "n_variants": "10", "grade": "High", "excluded": "no", "tested_on": ""}
    assert "no test" in (fault("PGS1", {"PGS1": row}) or "")


def test_a_line_with_a_field_too_many_or_too_few_fails(tmp_path: Path) -> None:
    _world(tmp_path, ["PGS1", "PGS5"])
    path = tmp_path / "modules" / "m" / "spec" / "pgs.csv"
    assert not [f for f in score_findings(tmp_path, ["m"]) if f.kind is Kind.RULE]
    path.write_text('pgs_id,note\nPGS1,"one, quoted"\nPGS5,one, unquoted\nPGS1\n')
    assert [f.where for f in score_findings(tmp_path, ["m"]) if f.kind is Kind.RULE] == ["line 3", "line 4"]


def test_a_low_score_is_carried_only_where_declared_and_research_only(tmp_path: Path) -> None:
    """D46: the declaration covers the grade Low, never an exclusion, a size or a missing mark."""
    _world(tmp_path, ["PGS3"])
    folder = tmp_path / "modules" / "m"
    rules = lambda: [f.where for f in score_findings(tmp_path, ["m"]) if f.kind is Kind.RULE]  # noqa: E731
    (folder / "low_scores.csv").write_text("pgs_id,reason\nPGS3,asked for\nPGS2,asked for\nPGS4,asked for\n")
    assert rules() == ["PGS3"]  # no research_tier column
    (folder / "spec" / "pgs.csv").write_text("pgs_id,research_tier\n" + "".join(f"PGS{i},research_only\n" for i in (2, 3, 4)))
    assert rules() == ["PGS2", "PGS4"]
    assert [f.where for f in score_findings(tmp_path, ["m"]) if f.kind is Kind.UNVERIFIED] == ["PGS3"]
    (folder / "low_scores.csv").write_text("pgs_id,reason\nPGS3,\nPGS9,gone\n")  # no reason given is no declaration
    assert "PGS3" in rules()
    assert [f.where for f in score_findings(tmp_path, ["m"]) if f.kind is Kind.STALE_DECLARATION] == ["PGS9"]
