"""Run with `uv run --no-project --python 3.13 --with numpy --with pytest pytest scripts/score_check/test_read.py`: the project's
environment holds no numpy, so this file is not under tests/.

The rules and the arithmetic of scripts/score_check/read.py, held against docs/SCORES_VALIDATION.md. The answers
used are ones people typed into openSNP's table, as the document lists them; no genotype and no score is read here."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import read as sc  # noqa: E402


@pytest.mark.parametrize(("answer", "k"), [
    ("High school", 1), ("got GED", 1), ("tech/trade school", 1), ("some university", 2),
    ("Multiple AAS degrees", None), ("associate of applied science", 2), ("Associates degree", 2),
    ("Bachelors", 3), ("bachelor's, some graduate school", 3), ("BA cum laude", 3), ("some graduate school", 3),
    ("MA", 4), ("masters degree", 4), ("JD", 4), ("MD", 4), ("PhD", 5), ("DD", 5),
    ("college", None), ("multiple", None), ("still in college", None), ("gymnasium, degree", None),
])
def test_schooling_is_classed_by_the_table_and_an_unforeseen_answer_is_left_out(answer: str, k: int | None) -> None:
    assert sc.schooling_class(answer) == k


def test_the_classes_do_not_overlap() -> None:
    said = [a for group in sc.CLASS.values() for a in group]
    assert len(said) == len(set(said))


@pytest.mark.parametrize(("answer", "v"), [
    ("138", 138.0), ("160 (wechsler. 4 sd=15)", 160.0), ("160 sd 15", 160.0), ("130 wais-iv (usa version)", 130.0),
    ("120 (stanford-binet v)", 120.0), ("120-160 depending on environment", None), ("don´t know", None),
    ("rs2301718(a;g)", None), ("short legs", None), ("20", None), ("250", None),
])
def test_a_typed_iq_is_one_number_in_range_or_nothing(answer: str, v: float | None) -> None:
    assert sc.typed_iq(answer) == v


def test_a_height_is_read_in_three_units_and_only_in_range() -> None:
    assert sc.height_cm("178 cm") == sc.height_cm("178") == 178.0
    assert sc.height_cm("1.78 m") == pytest.approx(178.0)
    assert sc.height_cm("5'10\"") == pytest.approx(5 * 30.48 + 10 * 2.54)
    assert sc.height_cm("5 ft") == pytest.approx(152.4)
    for answer in ("tall", "100", "250 cm", "above average", "5-6 feet"):
        assert sc.height_cm(answer) is None


def test_the_rank_correlation_is_one_for_any_rising_pair_and_reverses_with_the_order() -> None:
    rng = np.random.default_rng(1)
    x = rng.normal(size=40)
    assert sc.spearman(x, np.exp(x)) == pytest.approx(1.0)
    assert sc.spearman(x, -x ** 3) == pytest.approx(-1.0)
    y = rng.normal(size=40)
    assert sc.spearman(x, y) == pytest.approx(sc.spearman(y, x))
    assert np.isnan(sc.spearman(x, np.ones(40)))


def test_tied_values_take_their_mean_rank() -> None:
    assert sc.ranks(np.array([3.0, 1.0, 3.0, 2.0])).tolist() == [2.5, 0.0, 2.5, 1.0]


def test_what_is_left_over_is_unrelated_to_what_was_adjusted_for_and_a_gap_gets_its_own_marker() -> None:
    rng = np.random.default_rng(2)
    a, b = rng.normal(size=200), rng.normal(size=200)
    y = 3 * a - 2 * b + rng.normal(size=200)
    b_gappy = b.copy()
    b_gappy[:20] = np.nan
    left = sc.left_over(y, [a, b_gappy])
    assert abs(np.corrcoef(left, a)[0, 1]) < 1e-9
    assert abs(left[:20].mean()) < 1e-9  # the people with the gap are centred by their marker
    assert sc.left_over(y, [np.full(200, np.nan)]) == pytest.approx(y - y.mean())  # a column nobody answered adjusts nothing


def test_the_verdict_has_three_answers() -> None:
    assert sc.verdict(0.01, 0.3) == "points the right way"
    assert sc.verdict(-0.3, -0.01) == "points the wrong way"
    assert sc.verdict(-0.1, 0.2) == "we could not tell"


def test_the_family_interval_keeps_families_whole_and_holds_a_strong_link_above_zero() -> None:
    rng = np.random.default_rng(3)
    x = rng.normal(size=120)
    y = x + rng.normal(scale=0.5, size=120)
    family = np.repeat(np.arange(60), 2)
    lo, hi, _ = sc.family_interval(x, y, family, np.random.default_rng(4))
    assert 0 < lo < sc.spearman(x, y) < hi <= 1
