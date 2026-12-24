"""`curate check reader`: the fields the report prints, read for a curator's words in a reader's place (RM49).

Each test states which rule it guards and why that rule has the shape it has, because three earlier shapes of
these rules were wrong in ways that only a measurement showed.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from just_dna_curation.check import Kind
from just_dna_curation.reader import reader_findings


def _module(root: Path, rows: dict[str, dict]) -> Path:
    d = root / "modules" / "m"
    (d / "rows").mkdir(parents=True)
    for stem, row in rows.items():
        (d / "rows" / f"{stem}.yaml").write_text(yaml.safe_dump(row, sort_keys=False, allow_unicode=True))
    return d


def _rules(root: Path) -> list:
    return [f for f in reader_findings(root, ["m"]) if f.kind is Kind.RULE]


def test_a_citation_in_a_studies_column_is_a_failure(tmp_path: Path) -> None:
    _module(tmp_path, {"rs1": {"studies": [{"statistical_test": "meta-analysis; Supplementary Table 9"}]}})
    found = _rules(tmp_path)
    assert len(found) == 1 and "Supplementary Table" in found[0].detail


def test_the_analysis_column_may_name_its_analysis(tmp_path: Path) -> None:
    # the first shape of this check flagged 751 things in one module, most of them the word "meta-analysis" in the
    # column that exists to say what analysis was done
    _module(tmp_path, {"rs1": {"studies": [{"statistical_test": "inverse-variance weighted meta-analysis"}]}})
    assert _rules(tmp_path) == []


def test_a_method_word_outside_the_analysis_column_is_a_failure(tmp_path: Path) -> None:
    _module(tmp_path, {"rs1": {"studies": [{"population": "adults, residuals of the fitted model"}]}})
    found = _rules(tmp_path)
    assert len(found) == 1 and "residual" in found[0].detail.lower()


def test_a_unit_may_name_the_method_after_its_first_comma(tmp_path: Path) -> None:
    # the template prints the short form beside the bar and the whole unit under *How it was measured*, where
    # naming the method is the point; flagging the long form gave 128 findings in one module
    _module(tmp_path, {"rs1": {"effect": {"effect_unit": "Odds of acne per copy; fixed-effect meta-analysis"}}})
    assert _rules(tmp_path) == []


def test_a_method_word_in_the_words_beside_the_figure_is_a_failure(tmp_path: Path) -> None:
    _module(tmp_path, {"rs1": {"effect": {"effect_unit": "transformed score per copy"}}})
    found = _rules(tmp_path)
    assert len(found) == 1 and "transformed" in found[0].detail


def test_a_unit_keeps_its_own_cites_without_being_called_faulty(tmp_path: Path) -> None:
    # the export strips these before a reader sees them; reading the raw field called 1,248 rows faulty for
    # carrying their own provenance
    _module(tmp_path, {"rs1": {"effect": {"effect_unit": "Odds per copy of T (pmid-12345678#q1)"}}})
    assert _rules(tmp_path) == []


def test_a_unit_saying_two_copies_is_a_failure_where_the_figure_is_per_copy(tmp_path: Path) -> None:
    _module(tmp_path, {"rs1": {"effect": {"effect_unit": "Odds for a carrier; the study does not say what two "
                                                         "copies do"}}})
    found = _rules(tmp_path)
    assert len(found) == 1 and "two copies" in found[0].detail


def test_a_dose_lost_to_the_cut_is_a_warning_rather_than_a_failure(tmp_path: Path) -> None:
    # it fires on 1,672 rows and rests on a question the template's builder has not answered: whether the reader
    # is shown the dose elsewhere beside the figure. A failure on that scale, if wrong, is a sweep for nothing.
    _module(tmp_path, {"rs1": {"effect": {"effect_unit": "standard deviations of lean mass, per copy"}}})
    found = reader_findings(tmp_path, ["m"])
    assert [f.kind for f in found if f.kind is not Kind.ROW] == [Kind.UNVERIFIED]


def test_a_field_the_template_prints_nowhere_is_not_read(tmp_path: Path) -> None:
    _module(tmp_path, {"rs1": {"provenance_quote": "Supplementary Table 9 of the paper, as quoted"}})
    assert _rules(tmp_path) == []


def test_every_row_is_counted_as_read(tmp_path: Path) -> None:
    _module(tmp_path, {"rs1": {}, "rs2": {}})
    assert len([f for f in reader_findings(tmp_path, ["m"]) if f.kind is Kind.ROW]) == 2
