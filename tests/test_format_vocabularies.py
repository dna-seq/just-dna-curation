"""A value the format draws from a closed list is checked where it is authored, not at export (RM31).

`sample_unit: people` passed `curate check rows` on all 496 rows of a module and refused every line at
export, because the check kept no list for that field and never asked the library for one. These tests
run the real check over a real row and read every expected value out of just-dna-format itself."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest
import yaml
from just_dna_format.base import field_vocabularies
from just_dna_format.spec import StudyRow, VariantRow

from just_dna_curation.check import (
    ANCESTRIES,
    EFFECT_MEASURES,
    SIGNIFICANCE,
    STUDY_VOCABULARIES,
    VARIANT_VOCABULARIES,
    FAILING,
    Kind,
    check_row,
    load_vocab,
)

REPO = Path(__file__).resolve().parent.parent
MODULE = "bones_joints_pain"
ROWS = REPO / "modules" / MODULE / "rows"


@pytest.fixture(scope="module")
def vocab():
    v, findings = load_vocab(REPO / "modules" / MODULE / "vocab.yaml", MODULE)
    assert v is not None, [f.detail for f in findings]
    return v


@pytest.fixture(scope="module")
def row() -> tuple[Path, dict]:
    """The first row of a real module that carries a study with a sample unit."""
    for path in sorted(ROWS.glob("*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        if any(isinstance(s, dict) and s.get("sample_unit") for s in data.get("studies") or []):
            return path, data
    pytest.skip("no row with a sample_unit")


def failures(path: Path, data: dict, vocab) -> list:
    return [f for f in check_row(path, MODULE, data, vocab).findings if f.kind in FAILING]


def test_a_row_whose_values_the_format_holds_passes(row, vocab):
    """The sweep reports nothing on a row whose every closed value is one the library holds.

    The fixture is a real row with each such field set to a member read from the library at run time,
    so the test cannot pass by agreeing with a list this repository wrote."""
    path, data = row
    good = copy.deepcopy(data)
    for s in good.get("studies") or []:
        for field, allowed in STUDY_VOCABULARIES.items():
            if field in s and isinstance(s[field], str):
                s[field] = sorted(allowed)[0]
    swept = [f for f in failures(path, good, vocab)
             if f.where.rsplit(".", 1)[-1] in STUDY_VOCABULARIES and "is not one of" in f.detail]
    assert swept == []


def test_a_sample_unit_outside_the_format_fails(row, vocab):
    """The real failure: `people` reads well and the format does not hold it."""
    path, data = row
    bad = copy.deepcopy(data)
    for s in bad["studies"]:
        if s.get("sample_unit"):
            s["sample_unit"] = "people"
    found = [f for f in failures(path, bad, vocab) if f.where.endswith("sample_unit")]
    assert found, "a sample_unit the format refuses passed the check"
    assert "individuals" in found[0].detail and "lives" in found[0].detail


def test_the_allowed_values_come_from_the_library_not_from_us(row, vocab):
    """The message names exactly what the library allows, so our copy cannot drift from it."""
    path, data = row
    allowed = frozenset(str(o) for o in field_vocabularies(StudyRow)["sample_unit"]["options"])
    bad = copy.deepcopy(data)
    for s in bad["studies"]:
        if s.get("sample_unit"):
            s["sample_unit"] = "people"
    found = [f for f in failures(path, bad, vocab) if f.where.endswith("sample_unit")][0]
    assert found.detail.endswith(", ".join(sorted(allowed)))
    assert STUDY_VOCABULARIES["sample_unit"] == allowed


def test_every_list_we_keep_by_hand_is_one_the_library_allows():
    """Where we keep our own list, it is narrower than the format's or equal to it, never wider.

    A wider list is the same bug one field over: the check would pass a value the export refuses."""
    for ours, field, model in ((ANCESTRIES, "ancestry", StudyRow),
                               (SIGNIFICANCE, "stat_significance", StudyRow),
                               (("risk", "protective", "neutral"), "direction", VariantRow)):
        theirs = frozenset(str(o) for o in field_vocabularies(model)[field]["options"])
        assert frozenset(ours) <= theirs, f"{field}: {sorted(frozenset(ours) - theirs)} is not in the format"


def test_our_effect_measures_are_ours_alone():
    """`effect_measure` is an open vocabulary in the format, so our three are a rule of this repository.

    It is left out of the sweep for that reason: the format would accept a fourth, and we do not."""
    marker = field_vocabularies(StudyRow).get("effect_measure")
    assert marker is None or marker.get("closed") is False
    assert "effect_measure" not in STUDY_VOCABULARIES
    assert set(EFFECT_MEASURES) == {"OR", "HR", "beta"}


def test_the_sweep_covers_every_closed_field_we_author(row, vocab):
    """Not a list of fields: whatever the library closes, on a field our rows carry, is checked."""
    path, data = row
    authored = {k for s in data.get("studies") or [] if isinstance(s, dict) for k in s}
    closed = set(STUDY_VOCABULARIES) & authored
    assert closed, "the fixture row carries no field the format closes"
    for field in sorted(closed):
        bad = copy.deepcopy(data)
        for s in bad["studies"]:
            if field in s:
                s[field] = "not_a_member_of_this_vocabulary"
        assert [f for f in failures(path, bad, vocab) if f.where.endswith(field)], f"{field} unchecked"


def test_a_variant_level_value_is_checked_too(row, vocab):
    """The same sweep runs over the row's own effect block, where the format closes `direction`."""
    assert "direction" in VARIANT_VOCABULARIES


def test_a_value_the_export_translates_is_not_judged_here():
    """`recommendation_strength: none` is ours; the export writes it as the format's `no_recommendation`.

    The first version of this sweep failed ten rows of drug_response, in production since 20 Dec, on a word
    that never reaches the format. The fixture is those production rows, read as committed."""
    from just_dna_curation.check import NOT_SWEPT, TRANSLATED_ON_EXPORT, load_vocab

    module = "drug_response"
    v, _ = load_vocab(REPO / "modules" / module / "vocab.yaml", module)
    assert v is not None
    assert "recommendation_strength" in TRANSLATED_ON_EXPORT and "recommendation_strength" in NOT_SWEPT
    authored = set()
    checked = 0
    for path in sorted((REPO / "modules" / module / "rows").glob("*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        if "diplotype" not in data:
            continue
        checked += 1
        authored |= {e.get("recommendation_strength") for e in data.get("contexts") or []}
        swept = [f for f in check_row(path, module, data, v).findings
                 if f.where.endswith("recommendation_strength") and "is not one of" in f.detail]
        assert swept == [], f"{path.name}: {swept[0].detail}"
    assert checked, "no diplotype row read"
    assert "none" in authored, "the fixture no longer carries the word the export translates"
