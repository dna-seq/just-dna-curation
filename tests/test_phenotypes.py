"""`curate check phenotypes` (RM39) on made-up people: files in each shape the dump holds, answers classed by a rules
file, and rows that are right, backwards or too weak to tell. No contributor's genotype or answer is here."""

import csv
import gzip
import math
import random
import zipfile
from pathlib import Path

import pytest
from typer.testing import CliRunner

from just_dna_curation import phenotypes as ph
from just_dna_curation.cli import app
from just_dna_curation.phenotypes import Variant, Verdict

REPO = Path(__file__).parents[1]
OR = 1.6


def _variant(i: int, odds: float = OR, letters: str = "AG", effect: str = "A") -> Variant:
    a, b = letters
    return Variant(f"rs{i}", {a + a: "risk", a + b: "risk", b + b: "neutral"}, effect, math.log(odds))


def _people(variants: list[Variant], n: int, seed: int = 1, turn: int = 1) -> tuple[list[dict], list[dict]]:
    """n people whose trait follows the variants' odds (turn=-1: goes against them), split by the trait."""
    rng = random.Random(seed)
    has, lacks = [], []
    for _ in range(n):
        g = {v.rsid: "".join(sorted(rng.choices(sorted(v.letters), k=2))) for v in variants}
        logit = turn * sum(v.log_effect * (g[v.rsid].count(v.effect_allele) - 1) for v in variants)
        (has if rng.random() < 1 / (1 + math.exp(-logit)) else lacks).append(g)
    return has, lacks


def test_rows_that_are_right_go_with_the_people_and_backwards_rows_go_against() -> None:
    rows = [_variant(i) for i in range(10)]
    assert ph.lean(rows, *_people(rows, 2000)).verdict is Verdict.WITH
    assert ph.lean(rows, *_people(rows, 2000, turn=-1)).verdict is Verdict.AGAINST


def test_the_scale_reads_one_when_the_rows_are_right() -> None:
    rows = [_variant(i, 1.15) for i in range(20)]
    line = next(x for x in ph.lean(rows, *_people(rows, 20000)).lines if x.startswith("the rows together"))
    assert float(line.split()[3].rstrip(",")) == pytest.approx(1, abs=0.15)


def test_too_few_people_is_cannot_tell_and_never_a_pass() -> None:
    rows = [_variant(i, 1.03) for i in range(3)]
    res = ph.lean(rows, *_people(rows, 200))
    assert res.verdict is Verdict.CANNOT_TELL and ph.exit_code([res]) == 4
    assert ph.lean(rows, *_people(rows, 12)).verdict is Verdict.CANNOT_TELL


def test_one_backwards_row_among_right_ones_is_named() -> None:
    truth = [_variant(i, OR if i % 2 else 1 / OR) for i in range(10)]  # half of them lower the odds
    rows = [Variant("rs0", truth[0].states, "G", truth[0].log_effect), *truth[1:]]
    res = ph.lean(rows, *_people(truth, 4000))
    assert res.verdict is Verdict.WITH and [r.split()[0] for r in res.against_rows] == ["rs0"]
    assert ph.exit_code([res]) == 1


def test_mirror_letters_are_left_out_and_the_other_strand_is_turned() -> None:
    v = _variant(1)
    assert ph.on_rows_strand("AG", v) == "AG" and ph.on_rows_strand("CT", v) == "AG"
    assert ph.on_rows_strand("AC", v) is None
    assert _variant(1, letters="AT").mirrored and _variant(1, letters="CG").mirrored and not v.mirrored
    rows = [_variant(i, letters="AT") for i in range(5)]
    assert ph.lean(rows, *_people(rows, 2000)).verdict is Verdict.CANNOT_TELL


def test_files_that_hold_few_of_the_places_still_tell_and_one_that_holds_none_is_counted() -> None:
    """A consumer file holds about one in six of a scan's rows. An absent place is unread, never "not carried"."""
    rows, rng = [_variant(i) for i in range(12)], random.Random(5)
    sides = [[{rs: g for rs, g in p.items() if rng.random() < 0.2} for p in side] for side in _people(rows, 6000)]
    empty = sum(not p for side in sides for p in side)
    res = ph.lean(rows, *sides)
    assert res.verdict is Verdict.WITH and empty > 0
    assert any(f"(none of those places read): {empty}" in x for x in res.lines)
    line = next(x for x in res.lines if x.startswith("the rows together"))
    assert float(line.split()[3].rstrip(",")) == pytest.approx(1, abs=0.3)


@pytest.mark.parametrize(("line", "expected"), [
    ("rs7\t1\t100\tAG", ("rs7", "AG")),  # 23andMe
    ("rs7\t1\t100\tG\tA", ("rs7", "GA")),  # AncestryDNA
    ('"rs7","1","100","AG"', ("rs7", "AG")),  # FTDNA
    ("rs7,A/G,1,100,+,AG", ("rs7", "AG")),  # deCODEme
    ("1:100,rs7,rs7.1\t1\t100\tAG", ("rs7", "AG")),  # several ids
    ("1\t100\trs7\tA\tG,T\t50\tPASS\t.\tGT:DP\t0/2:9", ("rs7", "A/T")),  # VCF, whatever the file is called
    ("1\t100\trs7\tA\tG\t50\tPASS\t.\tGT\t./.", None),
    ("rs77\t1\t100\tAG", None),
    ("# rs7", None),
])
def test_each_file_kind_is_read_by_its_shape(line: str, expected: tuple[str, str] | None) -> None:
    assert ph.parse(line + "\r\n", frozenset({"rs7"})) == expected


def test_a_call_that_is_not_two_letters_is_unread(tmp_path: Path) -> None:
    assert [ph.pair(g) for g in ("GA", "A/G", "--", "A", "II", "DI", "00", "")] == ["AG", "AG"] + [None] * 6
    f = tmp_path / "f.txt"
    f.write_text("rs1\t1\t1\tAG\nrs2\t1\t2\t--\nrs3\t1\t3\tAA\nrs3\t1\t3\tGG\n")
    want = frozenset({"rs1", "rs2", "rs3"})
    assert ph.read_file(f, want) == {"rs1": "AG"}  # rs3 is given two ways
    with zipfile.ZipFile(tmp_path / "z.txt", "w") as z:
        z.write(f, "f.txt")
    assert ph.read_file(tmp_path / "z.txt", want) == {"rs1": "AG"}
    assert ph.read_file(tmp_path / "none.txt", want) is None
    packed = tmp_path / "g.txt"  # one upload in seventy is gzip under a .txt name
    packed.write_bytes(gzip.compress(f.read_bytes()))
    assert ph.read_file(packed, want) == {"rs1": "AG"}
    packed.write_bytes(gzip.compress(f.read_bytes())[:-12])
    assert ph.read_file(packed, want) is None  # cut short: unread, never half read
    spaced = tmp_path / "s.txt"
    spaced.write_text(f.read_text().replace("\t", " "))
    assert ph.read_file(spaced, want) == {"rs1": "AG"}
    assert ph.merged([{"rs1": "AG", "rs2": "AA"}, {"rs1": "GG"}]) == {"rs2": "AA"}


def test_a_second_account_of_one_person_is_left_out() -> None:
    rows = [_variant(i) for i in range(120)]
    has, lacks = _people(rows, 30)
    people = {str(i): g for i, g in enumerate(has + lacks)}
    assert ph.one_account_each(people) == set()
    people["900"] = {**people["3"], "rs0": "??"}
    assert ph.one_account_each(people) == {"900"}
    few = {"1": {"rs1": "AA"}, "2": {"rs1": "AA"}}  # alike, but on too few places to say so
    assert ph.one_account_each(few) == set()


def _answers(tmp_path: Path, rows: list[tuple[str, str]]) -> Path:
    path = tmp_path / "phenotypes_1.csv"
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(["user_id", "Hand"])
        w.writerows(rows)
    return path


HAND = [{"column": "Hand", "classes": {"left": ["left handed"], "right": ["right handed"]}, "dropped": ["70%"]}]


def test_answers_are_one_per_person_and_nothing_is_lost_unsaid(tmp_path: Path) -> None:
    a = ph.read_answers(_answers(tmp_path, [
        ("1", "Left-Handed"), ("1", "left handed"), ("2", "right-handed"), ("2", "left-handed"), ("3", "-"),
        ("4", "70%"), ("5", "rs123 left"), ("6", "octopus"), ("7", "right  handed")]), HAND)
    assert a.said == {"1": "left", "7": "right"} and a.conflict == 1
    assert sum(a.dropped.values()) == 2 and dict(a.unlisted) == {"octopus": 1}
    with pytest.raises(ph.BadRules):
        ph.read_answers(tmp_path / "phenotypes_1.csv", [{**HAND[0], "column": "Foot"}])


def test_an_answer_in_two_classes_or_read_as_a_boolean_is_refused() -> None:
    with pytest.raises(ph.BadRules):
        ph._answer_map({"column": "c", "classes": {"a": ["x-y"], "b": ["x y"]}})
    with pytest.raises(ph.BadRules):
        ph._answer_map({"column": "c", "classes": {"a": [True]}})


def _world(tmp_path: Path, turn: int = 1, n: int = 400) -> Path:
    """A module of one deciding variant and a dump of people, with the answers agreeing or reversed."""
    home = tmp_path / "modules" / "m"
    (home / "spec").mkdir(parents=True)
    (home / "spec" / "variants.csv").write_text(
        "rsid,chrom,start,ref,alts,genotype,state,effect_size,effect_measure,effect_allele,category\n"
        + "".join(f"rs1,1,5,G,A,{g},{s},,,,Hands\n" for g, s in (("A/A", "risk"), ("A/G", "risk"), ("G/G", "neutral"))))
    (home / "phenotypes.yaml").write_text(
        'written: 2026-12-25\ntraits:\n  hand:\n    category: Hands\n    test: call\n    state: risk\n'
        '    says: {"yes": left, "no": right}\n    has: left\n    lacks: right\n    questions:\n'
        "      - {column: Hand, classes: {left: [left handed], right: [right handed]}}\n")
    dump = tmp_path / "dump"
    dump.mkdir()
    rng, rows = random.Random(3), []
    for u in range(1, n + 1):
        g = rng.choice(["AG", "GG"])
        left = (g == "AG") == (rng.random() < 0.8)
        rows.append((str(u), "left-handed" if left == (turn == 1) else "right-handed"))
        (dump / f"user{u}_file{u}_x.23andme.txt").write_text(f"rs1\t1\t5\t{g}\n")
    rows.append((str(n + 1), "left-handed"))  # no file
    _answers(dump, rows)
    return dump


def _run(tmp_path: Path, dump: Path | str) -> tuple[int, str]:
    r = CliRunner().invoke(app, ["check", "phenotypes", "m", "--root", str(tmp_path), "--jobs", "2"],
                           env={"CURATION_OPENSNP": str(dump)})
    return r.exit_code, r.output


def test_the_command_passes_a_right_module_and_fails_a_reversed_one(tmp_path: Path) -> None:
    code, out = _run(tmp_path, _world(tmp_path))
    assert code == 0 and "1 have none" in out
    agree, disagree = (int(out.split(w)[0].split()[-1]) for w in (" agree,", " disagree,"))
    assert agree + disagree == 400 and agree > disagree
    (other := tmp_path / "other").mkdir()
    code, out = _run(other, _world(other, turn=-1))
    assert code == 1 and "CONTRADICTED" in out


def test_a_missing_dump_or_rules_file_is_an_input_missing(tmp_path: Path) -> None:
    dump = _world(tmp_path, n=1)
    assert _run(tmp_path, "")[0] == 2 and _run(tmp_path, tmp_path / "modules")[0] == 2
    (tmp_path / "modules/m/phenotypes.yaml").unlink()
    assert _run(tmp_path, dump)[0] == 2


@pytest.mark.parametrize("path", sorted(REPO.glob("modules/*/phenotypes.yaml")), ids=lambda p: p.parent.name)
def test_the_committed_rules_name_sections_their_module_ships(path: Path) -> None:
    for name, trait in ph.load_rules(path)["traits"].items():
        variants, _ = ph.module_variants(path.parent / "spec" / "variants.csv", trait["category"])
        assert variants, name
        if trait["test"] == "call":
            assert any(trait["state"] in v.states.values() for v in variants), name
        else:
            assert any(v.log_effect for v in variants), name
