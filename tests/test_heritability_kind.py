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


def retyped(path: Path, trait_contains: str, kind: str) -> dict:
    """The module's own vocabulary with one heritability entry's kind changed, written back."""
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    hits = [h for h in raw["heritability"] if trait_contains.lower() in str(h.get("trait", "")).lower()
            and h.get("kind") == "snp"]
    assert hits, f"no snp entry whose trait names {trait_contains}"
    hits[0]["kind"] = kind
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
