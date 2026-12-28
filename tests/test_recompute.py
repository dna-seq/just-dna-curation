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
from just_dna_curation.export import Export, _names_allele, recompute_positions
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
    q = SHIFT      # a chain counts along the strand it names, so a turned sequence starts at the same letter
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


def test_a_deletion_written_from_a_letter_the_new_assembly_reads_differently(tmp_path: Path,
                                                                             monkeypatch: pytest.MonkeyPatch) -> None:
    """The newest cat reads G where the older reads T beside FGF5's deleted A. The letters a cat carries are the same
    on both assemblies, so every genotype keeps its letters and its text; only the reference moves, and the older
    reference becomes an alternative."""
    pos = 138
    ref = SEQ3[pos - 1:pos + 1]                                     # the anchor and the one deleted letter
    third = next(b for b in "ACGT" if b not in ref) + ref[1]        # what the new assembly reads there
    _world(tmp_path, monkeypatch, new=NEW[:pos - 1 + SHIFT] + third[0] + NEW[pos + SHIFT:])
    pairs = [(ref, ref), (ref, ref[0]), (ref[0], ref[0]), (third, ref), (third, ref[0]), (third, third)]
    v = [["", "3", str(pos), ref, ref[0], "/".join(pair), ref[0], "risk"] for pair in pairs]
    s = [["", "3", str(pos), ref, "1"]]
    refusals, out = _run(v, s)
    assert refusals == []
    for line, pair in zip(v, pairs):
        assert line[1:5] == ["3", str(pos + SHIFT), third, ",".join(sorted({ref, ref[0]}))]
        assert line[5] == "/".join(sorted(pair)) and line[6:] == [ref[0], "risk"]   # no letter renamed
    assert s[0][1:4] == ["3", str(pos + SHIFT), third]
    assert any("beside the change" in name for name in out.counts)
    refusals, _ = _run([["", "3", str(pos), ref, ref[0], f"{ref}/{ref[0] * 3}", ref[0], "risk"]], [])
    assert len(refusals) == 1 and "neither letter" in refusals[0]   # letters nobody carries there still refuse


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


# -- the target runs the other way, or carries a deletion itself ------------------------------------------------

BLACK = "CTCTGCAGGGTATTTATAATTCCCCCATTTCCTGCAAAGAAAAAA"   # CanFam3.1 16:58965428, as the assembly reads
HERE = "ACGTTCTGTTTTTTTCTTTGCAGGAAATGGAATTATAAATACCCTGCAGAGGTATTATTG"   # ROS_Cfam_1.0 16:57082918
VT = [*V, "conclusion"]


def _turn(text: str) -> str:
    return text.translate(str.maketrans("ACGT", "TGCA"))[::-1]


def _run_text(v: list, s: list, s_header: list | None = None) -> tuple[list[str], Export]:
    out = Export("m")
    return recompute_positions(VT, v, s_header or S, s, OLD_BUILD, NEW_BUILD, out), out


def _black(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The real letters of both dog assemblies at the solid-black change, and a chain with the gap a real one has."""
    root = tmp_path / "assemblies"
    _write_build(root / "old", OLD_BUILD, {"3": ("NC_006585.3", BLACK)})
    _write_build(root / "new", NEW_BUILD, {"3": (ACC, HERE)})
    (root / "chains").mkdir()
    n, m = len(BLACK), len(HERE)
    left = 21                                     # up to the T before the run of C
    right = 13                                    # CCATTTCCTGCAA..., after the three letters the new dog lacks
    begin = m - (HERE.index(_turn(BLACK[:left])) + left)
    with gzip.open(root / "chains" / "canFam3ToGCF_014441545.1.over.chain.gz", "wt") as fh:
        fh.write(f"chain 1000 chr3 {n} + 0 {left + 3 + right} {ACC} {m} - {begin} {begin + left + right} 1\n"
                 f"{left} 3 0\n{right}\n\n")
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(root))


def test_a_deletion_the_new_dog_carries_on_the_reversed_sequence(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _black(tmp_path, monkeypatch)
    v = [["", "3", "21", "TCCC", "T", g, "T", "neutral", "a shortened version"] for g in ("T/T", "T/TCCC", "TCCC/TCCC")]
    s = [["", "3", "21", "TCCC", "1", "T"]]
    refusals, out = _run_text(v, s, [*S, "effect_allele"])
    assert refusals == []
    at = HERE.index("TGGAATTA") + 1               # the T before the two G this dog has where others have five
    assert {tuple(x[1:5]) for x in v} == {("3", str(at), "T", "TGGG")}
    assert [x[5] for x in v] == ["T/T", "T/TGGG", "TGGG/TGGG"] and {x[6] for x in v} == {"T"}
    assert s[0][1:] == ["3", str(at), "T", "1", "T"]
    whole = {g: HERE[:at - 1] + g + HERE[at:] for g in ("T", "TGGG")}     # what each version spells there
    assert _turn(whole["T"]) == _turn(HERE) and BLACK[10:32] in _turn(whole["TGGG"])
    assert out.counts[f"of those, re-expressed because {NEW_BUILD} carries the other allele"] == 1


@pytest.mark.parametrize("carried", [False, True])
def test_one_letter_on_a_reversed_sequence_is_turned_over(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                                          carried: bool) -> None:
    ref, alt = SEQ3[136], _other(SEQ3[136])
    new = NEW[:136 + SHIFT] + alt + NEW[137 + SHIFT:] if carried else NEW
    _world(tmp_path, monkeypatch, new=_turn(new), strand="-")
    v = [[*_v(137, ref, alt), "one copy"]]
    assert _run_text(v, [])[0] == []
    r, a = _turn(ref), _turn(alt)
    assert v[0][2:5] == [str(len(new) - (136 + SHIFT)), *((a, r) if carried else (r, a))]
    assert v[0][5:8] == ["/".join(sorted((r, a))), a, "risk"]      # the finding stays with the version that carries it


def test_a_sentence_naming_the_old_letters_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _black(tmp_path, monkeypatch)
    v = [["", "3", "21", "TCCC", "T", "T/T", "T", "neutral", "no copy of the TCCC version"]]
    refusals, _ = _run_text(v, [])
    assert len(refusals) == 1 and "names TCCC" in refusals[0] and v[0][2] == "21"


def test_a_lone_a_is_a_word_unless_the_sentence_uses_it_as_a_letter() -> None:
    assert not _names_allele("A dog with one copy", "A")
    assert _names_allele("carries the A version", "A") and _names_allele("a G/A pair", "A")
    assert _names_allele("one C version", "C") and not _names_allele("Curly coat", "C")


def test_letters_the_change_does_not_have_are_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _black(tmp_path, monkeypatch)
    v = [["", "3", "21", "TCCC", "T", "G/T", "T", "neutral", "x"]]
    refusals, _ = _run_text(v, [])
    assert len(refusals) == 1 and "neither letter" in refusals[0]


def test_surroundings_that_differ_are_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    spot = 136 + SHIFT + 4                                          # four letters past the change, inside its window
    new = NEW[:spot] + _other(NEW[spot]) + NEW[spot + 1:]
    _world(tmp_path, monkeypatch, new=_turn(new), strand="-")
    v = [_v(137, SEQ3[136], _other(SEQ3[136]))]
    refusals, _ = _run(v, [])
    assert len(refusals) == 1 and "other way" in refusals[0] and v[0][2] == "137"


def test_a_repeat_longer_than_what_is_read_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Turned over, a caller writes the change at the run's other end, 100 letters away, which is not read."""
    old = SEQ3[:50] + "C" * 100 + SEQ3[50:150]
    root = tmp_path / "assemblies"
    _write_build(root / "old", OLD_BUILD, {"3": ("NC_006585.3", old)})
    _write_build(root / "new", NEW_BUILD, {"3": (ACC, _turn(old))})
    (root / "chains").mkdir()
    with gzip.open(root / "chains" / "canFam3ToGCF_014441545.1.over.chain.gz", "wt") as fh:
        fh.write(f"chain 1000 chr3 {len(old)} + 0 {len(old)} {ACC} {len(old)} - 0 {len(old)} 1\n{len(old)}\n\n")
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(root))
    v = [_v(50, old[49] + "CCC", old[49])]
    refusals, _ = _run(v, [])
    assert len(refusals) == 1 and v[0][2] == "50"
