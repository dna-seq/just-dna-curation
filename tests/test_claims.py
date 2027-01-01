"""`curate check claims`: a row held against its quotes, the frequencies it can be read beside, its seed and its text.

The rows that must fail are the real ones as they stood before their fixes, taken from this repository's history."""

from __future__ import annotations

import copy
import math
import shutil
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from just_dna_curation import claims
from just_dna_curation.check import Kind, load_corpus
from just_dna_curation.claims import Rule, Says, check_claims, figure_reading, named_letters, stated_shares, text_way
from just_dna_curation.cli import app

ROOT = Path(__file__).parents[1]
BEFORE = Path(__file__).parent / "fixtures" / "claims"  # rows as they stood before 972ea1902, 64b6b1561 and after d4bde50c3


def _tree(tmp: Path, module: str, row: Path | dict, name: str) -> Path:
    """The module's real seed, frequencies and vocabulary, and one row with the notes it cites."""
    source, folder = ROOT / "modules" / module, tmp / "modules" / module
    (folder / "rows").mkdir(parents=True)
    for part in ("vocab.yaml", "seed/studies.csv", "spec/frequencies.csv", "spec/module_spec.yaml"):
        if (source / part).is_file():
            (folder / part).parent.mkdir(exist_ok=True)
            shutil.copy(source / part, folder / part)
    text = yaml.safe_dump(row, allow_unicode=True) if isinstance(row, dict) else row.read_text()
    (folder / "rows" / f"{name}.yaml").write_text(text)
    (tmp / "corpus").mkdir()
    for key in {w.split("#")[0] for w in text.replace("(", " ").split() if w.startswith(("pmid-", "db-", "doi-")) and "#" in w}:
        shutil.copy(ROOT / "corpus" / f"{key}.md", tmp / "corpus" / f"{key}.md")
    return tmp


def _rules(root: Path) -> dict[Rule, list]:
    out: dict[Rule, list] = {}
    for f in check_claims(root, None, None)[0]:
        if f.kind in (Kind.RULE, Kind.CLAIM):
            out.setdefault(Rule(f.detail.split(":")[0]), []).append(f)
    return out


def _now(module: str, rsid: str) -> dict:
    return yaml.safe_load((ROOT / "modules" / module / "rows" / f"{rsid}.yaml").read_text())


def test_the_reversed_clot_row_fails_on_its_frequency_and_its_seed(tmp_path: Path) -> None:
    got = _rules(_tree(tmp_path, "thrombophilia", BEFORE / "rs2394251.yaml", "rs2394251"))
    assert {f.kind for f in got[Rule.FREQUENCY]} == {Kind.RULE} and "27%" in got[Rule.FREQUENCY][0].detail
    assert {f.kind for f in got[Rule.SEED]} == {Kind.CLAIM}
    assert Rule.FIGURE not in got  # its quote did agree with it, which is why nothing before this caught it


def test_the_clot_row_passes_now(tmp_path: Path) -> None:
    root = _tree(tmp_path, "thrombophilia", _now("thrombophilia", "rs2394251"), "rs2394251")
    findings, tally = check_claims(root, None, None)
    assert not [f for f in findings if f.kind in (Kind.RULE, Kind.CLAIM)]
    assert tally["thrombophilia", Rule.FREQUENCY, Says.AGREES] == 1 and tally["thrombophilia", Rule.SEED, Says.AGREES] == 1


def test_the_memory_row_fails_on_its_headline_and_passes_now(tmp_path: Path) -> None:
    got = _rules(_tree(tmp_path / "a", "cognitive_intelligence", BEFORE / "rs7594645.yaml", "rs7594645"))
    assert {f.where for f in got[Rule.HEADLINE]} == {"genotypes[G/G].phenotype", "genotypes[A/G].phenotype"}
    assert all(f.kind is Kind.RULE for f in got[Rule.HEADLINE])
    assert not _rules(_tree(tmp_path / "b", "cognitive_intelligence", _now("cognitive_intelligence", "rs7594645"), "rs7594645"))


def test_per_copy_beside_a_quote_on_allele_frequency_is_a_warning(tmp_path: Path) -> None:
    got = _rules(_tree(tmp_path / "a", "bodybuilding", BEFORE / "rs1815739.yaml", "rs1815739"))
    assert [f.kind for f in got[Rule.COUNTS]] == [Kind.CLAIM]
    assert Rule.COUNTS not in _rules(_tree(tmp_path / "b", "bodybuilding", _now("bodybuilding", "rs1815739"), "rs1815739"))


def test_a_figure_for_two_copies_that_were_not_studied_fails() -> None:
    row = {"genotypes": [{"genotype": "A/A", "phenotype": "Clots: 2 A, 3.10× odds", "conclusion": "Two copies were not studied."},
                         {"genotype": "A/G", "phenotype": "Clots: 1 A, 3.10× odds", "conclusion": "Two copies were not studied."}]}
    assert [(v.says, v.where) for v in claims.headline(row)] == [(Says.DIFFERS, "genotypes[A/A].phenotype")]


@pytest.mark.parametrize("size, ratio, quote, reading", [
    (1.04, True, "OR 1.04 (1.02-1.06)", ("as written", False)),
    (0.96, True, "OR 1.042", ("as written", True)),
    (1.0385, True, "beta 0.0378", ("as its logarithm or exponent", False)),
    (0.951, True, "t c 0.5999 -0.05 0.0035", ("as its logarithm or exponent", False)),
    (0.021, False, "2.1 % of a standard deviation", ("scaled by 100", False)),
    (-0.0444, False, "beta −0.0444", ("as written", False)),
    (-0.0444, False, "beta 0.0444", ("as written", True)),
    (0.8, False, "0·8 units", ("as written", False)),
    (0.012, False, "1 copy of the letter", None),  # a one-digit number is no rounding of anything
    (1.04, True, "OR 1.0", None),  # every small effect rounds to it
    (1.57, True, "chr1 a/g 0.004 AMR, 0.0082", None),
])
def test_a_figure_is_read_as_the_quote_prints_it(size: float, ratio: bool, quote: str, reading: tuple | None) -> None:
    assert figure_reading(size, ratio, [quote]) == reading


def test_a_figure_changed_in_a_real_row_is_seen(tmp_path: Path) -> None:
    row = _now("thrombophilia", "rs2394251")
    changed = copy.deepcopy(row)
    changed["effect"]["effect_size"] = round(math.sqrt(row["effect"]["effect_size"]) * 1.5, 3)
    assert Rule.FIGURE in _rules(_tree(tmp_path, "thrombophilia", changed, "rs2394251"))


def test_an_inverse_needs_the_row_to_say_its_study_counted_the_other_letter() -> None:
    quote = type("Q", (), {"text": "rs1 G 1.25"})()
    notes = {"pmid-1": type("N", (), {"quotes": {"q1": quote}})()}
    row = {"effect": {"effect_allele": "A", "effect_size": 0.8, "effect_measure": "OR", "cites": ["pmid-1#q1"]}}
    assert [v.says for v in claims.figure(row, notes)] == [Says.DIFFERS]
    row["effect"]["oriented_from"] = "G"
    assert [v.says for v in claims.figure(row, notes)] == [Says.AGREES]


def test_a_row_whose_quotes_hold_no_number_is_unknown_and_never_passed(tmp_path: Path) -> None:
    row = {"effect": {"effect_allele": "A", "effect_size": 0.8, "effect_measure": "OR", "cites": []}}
    assert [v.says for v in claims.figure(row, {})] == [Says.UNKNOWN]
    assert [v.says for v in claims.letter(row, {})] == [Says.UNKNOWN]


@pytest.mark.parametrize("text, shares", [
    ("The C version is on about 27 % of chromosomes in that study.", [("C", 0.27)]),
    ("In that study's samples A is the more common version and G the less common one (on about 24 % of chromosomes).", [("G", 0.24)]),
    ("You carry the A version. The less common version here, T, is on about 4.5 % of chromosomes.", [("T", 0.045)]),
    ("You carry two copies of the A version. About 30 % of people do.", []),
])
def test_the_letter_a_share_belongs_to(text: str, shares: list) -> None:
    assert stated_shares(text) == shares


def test_a_study_of_other_people_is_not_held_against_europeans(tmp_path: Path) -> None:
    row = _now("thrombophilia", "rs2394251")
    before = yaml.safe_load((BEFORE / "rs2394251.yaml").read_text())
    row["genotypes"] = before["genotypes"]
    shipped = {("rs2394251", "nfe"): {"C": 0.73, "G": 0.27}}
    assert [v.says for v in claims.frequency(row, shipped, None)] == [Says.DIFFERS]
    (tmp_path / "ensembl-curate").mkdir()
    (tmp_path / "ensembl-curate" / "rs2394251.json").write_text('{"alleles": ["G", "C"], "eur": {"C": 0.73, "G": 0.27}}')
    assert [v.says for v in claims.frequency(row, {}, tmp_path)] == [Says.DIFFERS]
    row["studies"][0]["ancestry"] = ["EAS"]
    assert [v.says for v in claims.frequency(row, shipped, tmp_path)] == [Says.UNKNOWN]


def test_a_seed_line_of_two_traits_is_read_by_the_figure_that_is_the_rows() -> None:
    row = {"rsid": "rs1", "trait": "tg", "genotypes": [{"genotype": "A/G"}],
           "effect": {"effect_allele": "G", "effect_size": 0.0513, "effect_measure": "beta", "cites": ["pmid-1#q1"]}}
    line = {"effect_allele": "G", "effect_size": "-0.0423", "effect_measure": "beta", "trait_efo_id": "E1,E2",
            "conclusion": "LDL; effect allele G, beta -0.0423 SD. Triglycerides; effect allele G, beta 0.0513 SD."}
    says = lambda **change: [v.says for v in claims.seed(row, {("rs1", "1"): [{**line, **change}]}, {"tg": "E2"})]
    assert says() == [Says.AGREES]
    assert says(effect_size="-0.0513", conclusion="") == [Says.DIFFERS]
    assert says(effect_size="-0.0513", conclusion="", trait_efo_id="E1") == [Says.UNKNOWN]


def test_a_letter_named_in_small_print_or_on_the_other_strand_counts() -> None:
    assert named_letters("rs6658353\t1\t161469054\tFCGR2A\tc\tg\t0.501") == {"C", "G"}
    assert named_letters("rs72694438 1:104364878 a:0.21 0.021") == {"A"}
    assert named_letters("prothrombin G20210A, 1424C>T") == {"G", "A", "C", "T"}
    assert named_letters("a study of people that didn't carry it") == set()


def test_the_article_before_a_number_is_no_letter() -> None:
    notes, _ = load_corpus(ROOT / "corpus")
    for rsid in ("rs67608943", "rs28362286"):  # one was warned of an A nobody printed, the other passed on it
        quotes = claims.cited_quotes(_now("lipidmetabolism", rsid)["effect"]["cites"], notes)
        assert any(" a 28 percent" in q for q in quotes)
        assert set().union(*map(named_letters, quotes)) == set()
    assert named_letters("a 1.3-fold rise, a 95% interval, a 15-year follow-up") == set()
    assert named_letters("rs1\ta\t0.21") == named_letters("rs1 a 0.21 0.021") == named_letters("rs1 a 0.21") == {"A"}


@pytest.mark.parametrize("text, way", [
    ("the G version went with better immediate recall.", ("G", 1)),
    ("each copy of the less common T version went with 0.96 times the odds of a clot.", ("T", -1)),
    ("each copy of the T version went with 1.74 times the odds of tanning poorly. Each copy of the T version went with lower photo saturation.", ("T", 1)),
    ("each G copy went with lower neuroticism scores than an A copy.", ("G", -1)),
    ("each copy of C went with a reading 0.09 mmHg higher.", ("C", 1)),
    ("The C version is the less common one.", None),
])
def test_the_way_a_text_says(text: str, way: tuple | None) -> None:
    assert text_way(text) == way


def test_a_blood_pressure_readings_name_is_no_direction() -> None:
    row = {"genotypes": [{"genotype": "G/G", "phenotype": "Lower number: 2 G (+0.09 mmHg/copy)",
                          "conclusion": "each copy of G went with a reading 0.09 mmHg higher."}]}
    assert list(claims.headline(row)) == []


def test_the_command_exits_and_lists(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CURATION_CACHE", raising=False)
    root = _tree(tmp_path / "t", "thrombophilia", BEFORE / "rs2394251.yaml", "rs2394251")
    out = CliRunner().invoke(app, ["check", "claims", "--root", str(root), "--csv", str(tmp_path / "list.csv")])
    assert out.exit_code == 1 and "no 1000 Genomes record was read" in out.output
    lines = (tmp_path / "list.csv").read_text().splitlines()
    assert {tuple(x.split(",")[2:4]) for x in lines[1:]} == {("failure", "frequency"), ("warning", "seed")}
    assert CliRunner().invoke(app, ["check", "claims", "nosuch", "--root", str(root)]).exit_code == 2
