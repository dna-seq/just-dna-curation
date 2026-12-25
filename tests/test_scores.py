"""`curate check scores` (RM53), over real parquet tables written by the test."""

from pathlib import Path

import polars as pl
import pytest

from just_dna_curation.check import Kind
from just_dna_curation.scores import FLAGS, QUALITY, score_findings


def _world(tmp_path: Path, ids: list[str]) -> Path:
    spec = tmp_path / "modules" / "m" / "spec"
    spec.mkdir(parents=True)
    (spec / "pgs.csv").write_text("pgs_id,note\n" + "".join(f"{i},x\n" for i in ids))
    t = tmp_path / "tables"
    t.mkdir()
    pl.DataFrame({"pgs_id": ["PGS1", "PGS2"], "exclude_from_catalog": [True, False],
                  "reason": ["all seven at the 100th percentile", "minor"]}).write_parquet(t / FLAGS)
    pl.DataFrame({"pgs_id": ["PGS1", "PGS2", "PGS3"], "quality_label": ["High", "Moderate", "Low"]}).write_parquet(t / QUALITY)
    return t


def _by_kind(root: Path) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for f in score_findings(root, ["m"]):
        out.setdefault(f.kind.value, []).append(f.where)
    return out


def test_an_excluded_score_fails_whatever_its_label(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PRS_TABLES", str(_world(tmp_path, ["PGS1", "PGS2", "PGS3", "PGS4"])))
    got = _by_kind(tmp_path)
    assert got[Kind.RULE.value] == ["PGS1"]
    assert got[Kind.UNVERIFIED.value] == ["PGS3", "PGS4"]      # low, and one the table does not hold
    assert len(got[Kind.ROW.value]) == 4


def test_without_the_tables_the_answer_is_unknown(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    t = _world(tmp_path, ["PGS1"])
    monkeypatch.delenv("PRS_TABLES", raising=False)
    assert list(_by_kind(tmp_path)) == [Kind.NO_REFERENCE.value]
    (t / FLAGS).unlink()                                        # one table of the two is not enough
    monkeypatch.setenv("PRS_TABLES", str(t))
    assert list(_by_kind(tmp_path)) == [Kind.NO_REFERENCE.value]


def test_every_kind_of_finding_has_a_class_and_an_unread_table_exits_4(tmp_path: Path,
                                                                       monkeypatch: pytest.MonkeyPatch) -> None:
    """`no_reference` was in no class, so an allele or indel check that could read nothing exited 0, a pass."""
    from just_dna_curation import check as c
    classed = c.FAILING | c.INPUT_MISSING | c.UNKNOWN | c.WARNING | c.INFO | c.PASSING
    assert set(Kind) - classed == set()
    _world(tmp_path, ["PGS1"])
    monkeypatch.delenv("PRS_TABLES", raising=False)
    assert c.exit_code(score_findings(tmp_path, ["m"])) == 4
