"""The third heritability kind, `of_heritable` (D41).

A share of *what is inherited* has a different denominator from a share of the differences between people, and
before this kind existed such a figure had to be written as `snp`: Dupuytren's disease carried 0.67 as
`common_variants` while its note said the 67 % was of everything inherited, and the 85 variants the paper reports
explain up to 38.1 %. A bar drawn from `kind`, `low` and `high` would have printed the larger number against the
wrong denominator, and the sentence that corrected it is prose no chart reads.
"""

from __future__ import annotations

import csv
import io
from pathlib import Path

import pytest
import yaml

from just_dna_curation.check import HERITABILITY_KINDS, Kind, load_vocab
from just_dna_curation.export import Export, heritability_table

REPO = Path(__file__).resolve().parent.parent
MODULE = "bones_joints_pain"


@pytest.fixture()
def vocab_path(tmp_path: Path) -> Path:
    p = tmp_path / "vocab.yaml"
    p.write_text((REPO / "modules" / MODULE / "vocab.yaml").read_text(encoding="utf-8"), encoding="utf-8")
    return p


def entry(raw: dict, trait_contains: str, value: str) -> dict:
    """The one heritability entry for that trait at that value. Keyed on both rather than on its kind, because the
    kind is what these tests move and the module's own file may already hold either."""
    hits = [h for h in raw["heritability"] if trait_contains.lower() in str(h.get("trait", "")).lower()
            and str(h.get("value")).strip() == value]
    assert len(hits) == 1, f"{trait_contains} at {value}: {len(hits)} entries"
    return hits[0]


def retyped(path: Path, trait_contains: str, kind: str, value: str = "0.67") -> dict:
    """The module's own vocabulary with that entry's kind set, written back."""
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    entry(raw, trait_contains, value)["kind"] = kind
    path.write_text(yaml.safe_dump(raw, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return raw


def table(path: Path) -> list[dict[str, str]]:
    vocab, bad = load_vocab(path, MODULE)
    assert vocab is not None
    assert [f for f in bad if f.kind is Kind.RULE and "heritability" in f.where] == []
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    written = heritability_table(vocab, raw.get("groups") or {}, Export(module=MODULE))
    return list(csv.DictReader(io.StringIO(written)))


def test_the_vocabulary_admits_the_third_kind() -> None:
    assert "of_heritable" in HERITABILITY_KINDS


def test_a_share_of_what_is_inherited_is_not_written_as_a_share_of_the_differences(vocab_path: Path) -> None:
    retyped(vocab_path, "Dupuytren", "snp")  # as it was written before the kind existed, whatever the file says now
    before = {(r["category"], r["kind"]): (r["low"], r["high"]) for r in table(vocab_path)}
    retyped(vocab_path, "Dupuytren", "of_heritable")
    after = table(vocab_path)

    moved = [r for r in after if r["kind"] == "share_of_heritable"]
    assert len(moved) == 1, [r["kind"] for r in after]
    assert (moved[0]["low"], moved[0]["high"]) == ("0.67", "0.67")

    # the same figure no longer claims to be a share of the differences between people, and nothing else moved
    section = moved[0]["category"]
    assert all(r["kind"] != "common_variants" or r["low"] != "0.67" for r in after if r["category"] == section)
    assert {(r["category"], r["kind"]): (r["low"], r["high"]) for r in after if r["kind"] != "share_of_heritable"} \
        == {k: v for k, v in before.items() if v != ("0.67", "0.67") or k[1] != "common_variants"}


def test_a_kind_the_vocabulary_does_not_name_is_still_refused(vocab_path: Path) -> None:
    retyped(vocab_path, "Dupuytren", "of_what_is_inherited")
    _, bad = load_vocab(vocab_path, MODULE)
    assert [f for f in bad if f.kind is Kind.RULE and f.where.endswith(".kind")], "an unknown kind must be refused"


# ---------------------------------------------------------------------------------------------------------------
# `short`: the reader's cell beside the bar (the curator, 654535336)

def with_short(path: Path, trait_contains: str, short: str, value: str = "0.67") -> None:
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    entry(raw, trait_contains, value)["short"] = short
    path.write_text(yaml.safe_dump(raw, allow_unicode=True, sort_keys=False), encoding="utf-8")


def rules(path: Path) -> list[str]:
    _, bad = load_vocab(path, MODULE)
    return [f"{f.where}: {f.detail}" for f in bad if f.kind is Kind.RULE]


def test_the_reader_s_cell_is_written_out_beside_the_figure(vocab_path: Path) -> None:
    # the cell this test writes is found by its text, never by being the only one in the module: every figure
    # carries a cell since f2607f68, and counting them was an assumption about the data rather than about the code
    cell = "twins, everything inherited"
    with_short(vocab_path, "Dupuytren", cell)
    assert rules(vocab_path) == []
    written = [r for r in table(vocab_path) if r["short"] == cell]
    assert len(written) == 1
    assert written[0]["note"] != written[0]["short"], "the curator's record is not the reader's cell"


def test_a_cell_with_no_number_passes_and_a_cell_inventing_one_is_refused(vocab_path: Path) -> None:
    # Dupuytren's own note states 38.1 %, which is a real figure from the paper and not this entry's value
    with_short(vocab_path, "Dupuytren", "common spots explain 38.1 %")
    assert any(".short" in r for r in rules(vocab_path)), "a share the value does not state must be refused"


def test_a_share_the_entry_states_is_allowed_in_the_cell(vocab_path: Path) -> None:
    raw = yaml.safe_load(vocab_path.read_text(encoding="utf-8"))
    figure = float(str(entry(raw, "Dupuytren", "0.67")["value"]).split("-")[0]) * 100
    with_short(vocab_path, "Dupuytren", f"{figure:g} % of what is inherited")
    assert rules(vocab_path) == []


# ---------------------------------------------------------------------------------------------------------------
# `region`: one stretch of the genome, not everything inherited (D42)

def test_one_region_is_not_written_as_a_twin_estimate(vocab_path: Path) -> None:
    retyped(vocab_path, "Dupuytren", "region", value="0.80")  # the entry that is a true twin figure today
    written = [r for r in table(vocab_path) if r["low"] == "0.80"]
    assert len(written) == 1
    assert written[0]["kind"] == "one_region"
    assert all(r["kind"] != "twin_or_family" or r["low"] != "0.80" for r in table(vocab_path))


# ---------------------------------------------------------------------------------------------------------------
# two bars in one section never read the same (just-dna-lite/report-ui-builder, 654595170)

def test_two_figures_in_one_section_may_not_carry_the_same_cell(vocab_path: Path) -> None:
    # Dupuytren's section carries two figures, so the report draws two bars one under the other
    with_short(vocab_path, "Dupuytren", "twin study", value="0.67")
    with_short(vocab_path, "Dupuytren", "twin study", value="0.80")
    assert any(".short" in r for r in rules(vocab_path)), "two bars reading the same tell a reader nothing"


def test_two_figures_in_one_section_with_their_own_cells_are_fine(vocab_path: Path) -> None:
    with_short(vocab_path, "Dupuytren", "of what is inherited, common spots", value="0.67")
    with_short(vocab_path, "Dupuytren", "twins, everything inherited", value="0.80")
    assert rules(vocab_path) == []


# ---------------------------------------------------------------------------------------------------------------
# `bound`: a figure the study states as a limit (the curator on bones_joints_pain, 654664334)

def with_key(path: Path, trait_contains: str, key: str, value, at: str = "0.67") -> None:
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    entry(raw, trait_contains, at)[key] = value
    path.write_text(yaml.safe_dump(raw, allow_unicode=True, sort_keys=False), encoding="utf-8")


def test_a_ceiling_is_carried_as_a_bound_rather_than_as_an_estimate(vocab_path: Path) -> None:
    # "under 20 %" is neither 20 % nor the range 0 to 20 %: zero appears in no quote, so the lower end would be
    # invented, and a bar drawn from the figure alone reads as a measurement
    with_key(vocab_path, "Dupuytren", "bound", "at_most")
    assert rules(vocab_path) == []
    rows = [r for r in table(vocab_path) if r["bound"]]
    assert len(rows) == 1 and rows[0]["bound"] == "at_most"
    assert (rows[0]["low"], rows[0]["high"]) == ("0.67", "0.67"), "the figure itself is unchanged by the bound"
    assert all(r["bound"] == "" for r in table(vocab_path) if r is not rows[0] and r["low"] != "0.67"), \
        "an estimate carries no bound"


def test_a_bound_the_vocabulary_does_not_name_is_refused(vocab_path: Path) -> None:
    with_key(vocab_path, "Dupuytren", "bound", "under")
    assert any(".bound" in r for r in rules(vocab_path))


def test_a_range_cannot_be_a_bound(vocab_path: Path) -> None:
    # a study that reported an interval reported an estimate; "at most 0.3 to 0.5" names no single thing
    raw = yaml.safe_load(vocab_path.read_text(encoding="utf-8"))
    e = entry(raw, "Dupuytren", "0.67")
    e["value"], e["bound"] = "0.60-0.67", "at_most"
    vocab_path.write_text(yaml.safe_dump(raw, allow_unicode=True, sort_keys=False), encoding="utf-8")
    assert any(".bound" in r for r in rules(vocab_path))
