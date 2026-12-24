"""`curate check reader`: the fields the report prints, read for a curator's words in a reader's place (RM49).

Each test states which rule it guards and why that rule has the shape it has, because three earlier shapes of
these rules were wrong in ways that only a measurement showed.
"""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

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


def test_a_dose_after_the_units_comma_is_not_a_fault(tmp_path: Path) -> None:
    """It looked like one on 1,672 rows: the key beside the bar keeps only the first clause. The template's
    builder answered that the collapsed row also carries *How it was measured*, which reads the whole unit, and
    that the bar's own words count the copies. So the rule was deleted rather than promoted (654791838)."""
    _module(tmp_path, {"rs1": {"effect": {"effect_unit": "standard deviations of lean mass, per copy"}}})
    assert [f.kind for f in reader_findings(tmp_path, ["m"]) if f.kind is not Kind.ROW] == []


def test_a_field_the_template_prints_nowhere_is_not_read(tmp_path: Path) -> None:
    _module(tmp_path, {"rs1": {"provenance_quote": "Supplementary Table 9 of the paper, as quoted"}})
    assert _rules(tmp_path) == []


def test_every_row_is_counted_as_read(tmp_path: Path) -> None:
    _module(tmp_path, {"rs1": {}, "rs2": {}})
    assert len([f for f in reader_findings(tmp_path, ["m"]) if f.kind is Kind.ROW]) == 2


# ---------------------------------------------------------------------------------------------------------------
# the export's side of the same rule (RM49)

def test_the_studies_table_does_not_print_a_cite_to_a_reader() -> None:
    """A cite marker in `population` or `statistical_test` reached the reader, where the same marker in a unit has
    been stripped since the unit rule was written. Measured across the modules: 1,310 such cells."""
    from just_dna_curation.export import _reader_cell
    assert _reader_cell("EUR adults (pmid-42686911#q4)") == "EUR adults"
    assert _reader_cell("meta-analysis; SE 0.0017 (pmid-1#q1)") == "meta-analysis; SE 0.0017"
    assert _reader_cell("adults, no cite here") == "adults, no cite here"   # untouched
    assert _reader_cell(None) is None                                      # an empty cell stays empty


# ---------------------------------------------------------------------------------------------------------------
# carrying a position onto the build a module publishes on (D44)

def _lines(header: list[str], rows: list[dict]) -> list[list[str]]:
    return [[r.get(h, "") for h in header] for r in rows]


def test_a_position_is_carried_and_every_line_follows(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    from just_dna_curation.export import Export, recompute_positions
    header = ["rsid", "chrom", "start", "ref"]
    v = _lines(header, [{"rsid": "rs1", "chrom": "3", "start": "100", "ref": "G"}])
    s = _lines(header, [{"rsid": "rs1", "chrom": "3", "start": "100", "ref": "G"}])
    import just_dna_curation.assembly as asm, just_dna_curation.species as sp
    monkeypatch.setattr(asm, "assemblies_root", lambda: tmp_path)
    fake = SimpleNamespace(report=tmp_path / "r.txt", sequence=tmp_path / "s.fna.gz")
    monkeypatch.setattr(asm, "builds", lambda _root: {"NewAsm": fake})
    monkeypatch.setattr(sp, "chain_for", lambda root, a, b: tmp_path / "c.chain")
    monkeypatch.setattr(sp, "lift", lambda chain, chrom, pos: ("3", 250))
    monkeypatch.setattr(asm, "contig_accession", lambda report, chrom: "NC_1")
    monkeypatch.setattr(asm, "bases_at", lambda seq, acc, places: {250: "G"})
    out = Export("m")
    assert recompute_positions(header, v, header, s, "OldAsm", "NewAsm", out) == []
    assert v[0][2] == "250" and s[0][2] == "250"           # both tables follow the row
    assert out.counts["positions carried from OldAsm to NewAsm"] == 1


def test_a_carried_position_whose_base_disagrees_is_refused(monkeypatch: pytest.MonkeyPatch,
                                                            tmp_path: Path) -> None:
    # the lift of 2026-12-24 that landed in another dog assembly returned one clean mapping and no warning
    from just_dna_curation.export import Export, recompute_positions
    import just_dna_curation.assembly as asm, just_dna_curation.species as sp
    monkeypatch.setattr(asm, "assemblies_root", lambda: tmp_path)
    fake = SimpleNamespace(report=tmp_path / "r.txt", sequence=tmp_path / "s.fna.gz")
    monkeypatch.setattr(asm, "builds", lambda _root: {"NewAsm": fake})
    monkeypatch.setattr(sp, "chain_for", lambda root, a, b: tmp_path / "c.chain")
    monkeypatch.setattr(sp, "lift", lambda chain, chrom, pos: ("3", 250))
    monkeypatch.setattr(asm, "contig_accession", lambda report, chrom: "NC_1")
    monkeypatch.setattr(asm, "bases_at", lambda seq, acc, places: {250: "C"})   # the row says G
    header = ["rsid", "chrom", "start", "ref"]
    v = _lines(header, [{"rsid": "rs1", "chrom": "3", "start": "100", "ref": "G"}])
    refusals = recompute_positions(header, v, header, [], "OldAsm", "NewAsm", Export("m"))
    assert len(refusals) == 1 and "neither the row's reference G" in refusals[0]
    assert v[0][2] == "100"                                 # nothing was rewritten


def test_without_the_assemblies_nothing_is_carried_and_the_export_is_refused(monkeypatch: pytest.MonkeyPatch,
                                                                             tmp_path: Path) -> None:
    from just_dna_curation.export import Export, recompute_positions
    import just_dna_curation.assembly as asm
    monkeypatch.setattr(asm, "assemblies_root", lambda: None)
    header = ["rsid", "chrom", "start", "ref"]
    v = _lines(header, [{"rsid": "rs1", "chrom": "3", "start": "100", "ref": "G"}])
    refusals = recompute_positions(header, v, header, [], "OldAsm", "NewAsm", Export("m"))
    assert len(refusals) == 1 and "CURATION_ASSEMBLIES" in refusals[0]
    assert v[0][2] == "100"


def test_a_reference_swap_is_re_expressed_rather_than_refused(monkeypatch: pytest.MonkeyPatch,
                                                              tmp_path: Path) -> None:
    """Two assemblies are two individuals, so at some sites the newer one carries what the older called the
    variant — about a third of a real dog file's carried rows. Refusing those keeps a third of a module off the
    build it publishes on, so the two letters trade places instead."""
    from just_dna_curation.export import Export, recompute_positions
    import just_dna_curation.assembly as asm, just_dna_curation.species as sp
    fake = SimpleNamespace(report=tmp_path / "r.txt", sequence=tmp_path / "s.fna.gz")
    monkeypatch.setattr(asm, "assemblies_root", lambda: tmp_path)
    monkeypatch.setattr(asm, "builds", lambda _root: {"NewAsm": fake})
    monkeypatch.setattr(sp, "chain_for", lambda root, a, b: tmp_path / "c.chain")
    monkeypatch.setattr(sp, "lift", lambda chain, chrom, pos: ("3", 250))
    monkeypatch.setattr(asm, "contig_accession", lambda report, chrom: "NC_1")
    monkeypatch.setattr(asm, "bases_at", lambda seq, acc, places: {250: "T"})   # the row's alternative
    header = ["rsid", "chrom", "start", "ref", "alts", "effect_allele", "direction"]
    v = _lines(header, [{"rsid": "rs1", "chrom": "3", "start": "100", "ref": "G", "alts": "T",
                         "effect_allele": "T", "direction": "risk"}])
    out = Export("m")
    assert recompute_positions(header, v, header, [], "OldAsm", "NewAsm", out) == []
    assert v[0][3] == "T" and v[0][4] == "G"            # the two letters traded places
    assert v[0][5] == "T" and v[0][6] == "risk"         # and the finding did not move
    assert v[0][2] == "250"
    assert out.counts["of those, re-expressed because NewAsm carries the other allele"] == 1


def test_a_site_reading_a_third_letter_is_still_refused(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    from just_dna_curation.export import Export, recompute_positions
    import just_dna_curation.assembly as asm, just_dna_curation.species as sp
    fake = SimpleNamespace(report=tmp_path / "r.txt", sequence=tmp_path / "s.fna.gz")
    monkeypatch.setattr(asm, "assemblies_root", lambda: tmp_path)
    monkeypatch.setattr(asm, "builds", lambda _root: {"NewAsm": fake})
    monkeypatch.setattr(sp, "chain_for", lambda root, a, b: tmp_path / "c.chain")
    monkeypatch.setattr(sp, "lift", lambda chain, chrom, pos: ("3", 250))
    monkeypatch.setattr(asm, "contig_accession", lambda report, chrom: "NC_1")
    monkeypatch.setattr(asm, "bases_at", lambda seq, acc, places: {250: "C"})   # neither G nor T
    header = ["rsid", "chrom", "start", "ref", "alts"]
    v = _lines(header, [{"rsid": "rs1", "chrom": "3", "start": "100", "ref": "G", "alts": "T"}])
    refusals = recompute_positions(header, v, header, [], "OldAsm", "NewAsm", Export("m"))
    assert len(refusals) == 1 and "neither" in refusals[0]
    assert v[0][2] == "100" and v[0][3] == "G"
