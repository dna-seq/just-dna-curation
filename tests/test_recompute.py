"""Carrying a module's positions onto the build it publishes on (D44).

Nothing here fakes the lift or the read: a real chain file is parsed by the real lifter and a real gzipped sequence
is read. The first tests of this code replaced the lift with a function that answered `("3", 250)`, and passed while
the real one wrote `NC_051807.1` into the chromosome cell, dropped the strand, and checked one letter of a deletion.
"""

from __future__ import annotations

import gzip
from pathlib import Path

import pytest

from just_dna_curation.alleles import check_alleles
from just_dna_curation.check import Kind
from just_dna_curation.export import Export, recompute_positions
from test_assembly import SEQ3, _module, _write_build

SHIFT = 7                                  # the new assembly carries this many letters before the old one's first
NEW = "GATTACA" + SEQ3
OLD_BUILD, NEW_BUILD = "CanFam3.1", "ROS_Cfam_1.0"
ACC = "NC_051807.1"
V = ["rsid", "chrom", "start", "ref", "alts", "genotype", "effect_allele", "direction"]
S = ["rsid", "chrom", "start", "ref", "pmid"]


def _world(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, new: str = NEW, strand: str = "+") -> None:
    root = tmp_path / "assemblies"
    _write_build(root / "old", OLD_BUILD, {"3": ("NC_006585.3", SEQ3)})
    _write_build(root / "new", NEW_BUILD, {"3": (ACC, new)})
    (root / "chains").mkdir()
    n, m = len(SEQ3), len(new)
    q = SHIFT if strand == "+" else m - SHIFT - n
    with gzip.open(root / "chains" / "canFam3ToGCF_014441545.1.over.chain.gz", "wt") as fh:
        fh.write(f"chain 1000 chr3 {n} + 0 {n} {ACC} {m} {strand} {q} {q + n} 1\n{n}\n\n")
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(root))


def _v(pos: int, ref: str, alt: str) -> list[str]:
    return ["", "3", str(pos), ref, alt, f"{ref}/{alt}", alt, "risk"]


def _other(base: str) -> str:
    return "A" if base != "A" else "C"


def _run(v: list, s: list) -> tuple[list[str], Export]:
    out = Export("m")
    return recompute_positions(V, v, S, s, OLD_BUILD, NEW_BUILD, out), out


def test_a_line_carries_a_chromosome_and_never_the_accession(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _world(tmp_path, monkeypatch)
    ref = SEQ3[136]
    v, s = [_v(137, ref, _other(ref))], [["", "3", "137", ref, "1"]]
    assert _run(v, s)[0] == []
    assert v[0][1:4] == s[0][1:4] == ["3", str(137 + SHIFT), ref]


def test_a_sequence_running_the_other_way_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    flipped = NEW.translate(str.maketrans("ACGT", "TGCA"))[::-1]
    _world(tmp_path, monkeypatch, new=flipped, strand="-")
    ref = SEQ3[136]
    v = [_v(137, ref, ref.translate(str.maketrans("ACGT", "TGCA")))]   # the pair a dropped strand reads as a swap
    refusals, _ = _run(v, [])
    assert len(refusals) == 1 and "other way" in refusals[0] and v[0][2] == "137"


def test_a_swap_moves_the_two_letters_and_not_the_finding(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    ref, alt = SEQ3[136], _other(SEQ3[136])
    _world(tmp_path, monkeypatch, new=NEW[:136 + SHIFT] + alt + NEW[137 + SHIFT:])
    v, s = [_v(137, ref, alt)], [["", "3", "137", ref, "1"]]
    refusals, out = _run(v, s)
    assert refusals == [] and v[0][3:5] == [alt, ref] and s[0][3] == alt
    assert v[0][5:] == [f"{ref}/{alt}", alt, "risk"]
    assert out.counts[f"of those, re-expressed because {NEW_BUILD} carries the other allele"] == 1


def test_a_third_letter_is_refused_and_nothing_is_rewritten(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    ref = SEQ3[136]
    alt, third = [b for b in "ACGT" if b != ref][:2]
    _world(tmp_path, monkeypatch, new=NEW[:136 + SHIFT] + third + NEW[137 + SHIFT:])
    good = _v(50, SEQ3[49], _other(SEQ3[49]))
    v = [good, _v(137, ref, alt)]
    refusals, _ = _run(v, [])
    assert len(refusals) == 1 and "neither" in refusals[0]
    assert [x[2] for x in v] == ["50", "137"]


def test_every_letter_of_a_deletion_is_checked(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    pos = 138
    ref = SEQ3[pos - 1:pos + 3]
    _world(tmp_path, monkeypatch, new=NEW[:pos + 1 + SHIFT] + _other(NEW[pos + 1 + SHIFT]) + NEW[pos + 2 + SHIFT:])
    refusals, _ = _run([_v(pos, ref, ref[0])], [])     # the first letter agrees and a later one does not
    assert len(refusals) == 1 and "neither" in refusals[0]


def test_two_variants_at_one_position_are_two_sites(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    pos = 138
    ref, alt = SEQ3[pos - 1], _other(SEQ3[pos - 1])
    _world(tmp_path, monkeypatch)
    long = SEQ3[pos - 1:pos + 3]
    v = [_v(pos, ref, alt), _v(pos, long, long[0])]
    assert _run(v, [])[0] == []
    assert [x[3] for x in v] == [ref, long] and {x[2] for x in v} == {str(pos + SHIFT)}


def test_a_study_line_no_variant_line_covers_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _world(tmp_path, monkeypatch)
    v = [_v(137, SEQ3[136], _other(SEQ3[136]))]
    refusals, _ = _run(v, [["", "3", "50", SEQ3[49], "1"]])
    assert len(refusals) == 1 and "no variant line" in refusals[0]


def test_without_the_assemblies_nothing_is_carried(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CURATION_ASSEMBLIES", raising=False)
    v = [_v(137, SEQ3[136], "T")]
    refusals, _ = _run(v, [])
    assert len(refusals) == 1 and "CURATION_ASSEMBLIES" in refusals[0] and v[0][2] == "137"


def test_check_alleles_reads_a_whole_deletion_and_finds_its_record(tmp_path: Path,
                                                                   monkeypatch: pytest.MonkeyPatch) -> None:
    """A correct deletion row was reported as a failure: four letters were held against one."""
    import json
    _world(tmp_path, monkeypatch)
    pos = 138
    ref = SEQ3[pos - 1:pos + 3]
    _module(tmp_path, "dog", OLD_BUILD, [f"3-{pos}-{ref}-{ref[0]}"], species=9615)
    asked: list[str] = []

    def get(url: str) -> bytes:
        asked.append(url)
        return json.dumps([{"id": "rs5", "alleles": [ref[1:], "-"], "source": "EVA", "start": pos + SHIFT + 1}]).encode()

    found = check_alleles(tmp_path, ["dog"], tmp_path / "cache", get)
    assert [f.kind for f in found] == [Kind.ROW, Kind.COMPUTED] and "rs5" in found[1].detail
    assert f"/3:{pos + SHIFT - 3}-" in asked[0]


def test_the_same_letters_one_base_along_are_said_rather_than_missed() -> None:
    """Ensembl's own two records at the dog's PDE6B codon 807: the row stood on the first, its paper's change
    (TGG to TAG, coding position 2420) is the second, and the reference reads C at both."""
    from just_dna_curation.species import matching, neighbours
    records = [{"id": "rs3508198495", "alleles": ["C", "T"], "start": 92747207},
               {"id": "rs1152388409", "alleles": ["C", "T"], "start": 92747208},
               {"id": "rs3508198172", "alleles": ["TGT", "-"], "start": 92747218}]
    assert matching(records, 92747207, "C", "T")["id"] == "rs3508198495"
    assert [r["id"] for r in neighbours(records, 92747207, "C", "T")] == ["rs1152388409"]
    assert matching(records, 92747217, "CTGT", "C")["id"] == "rs3508198172"
    assert neighbours(records, 92747217, "CTGT", "C") == []
