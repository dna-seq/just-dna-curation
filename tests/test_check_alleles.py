"""`curate check alleles`: rows of the repository held against the GRCh38 records Ensembl returned on 2026-12-14 for
three variants (tests/fixtures/ensembl/, trimmed to the alleles and the 1000 Genomes European frequencies), the record
the check reads; expected values come from those records at run time."""

from __future__ import annotations

import json
import shutil
import urllib.error
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from just_dna_curation.alleles import COMPLEMENT, EUR, check_alleles, prefetch, record, row_findings
from just_dna_curation.check import Kind
from just_dna_curation.cli import app

REPO = Path(__file__).resolve().parent.parent
FIXTURES = REPO / "tests" / "fixtures"
MODULE = "skin_looks"
CLEAN, PALINDROME, SECOND = "rs12821256", "rs17184180", "rs16891982"  # hair colour KITLG; eye colour SLC24A4 (A/T); SLC45A2


def offline(url: str) -> bytes:
    raise urllib.error.URLError("no network in this test")


@pytest.fixture()
def tree(tmp_path: Path) -> Path:
    rows = tmp_path / "modules" / MODULE / "rows"
    rows.mkdir(parents=True)
    for rs in (CLEAN, PALINDROME, SECOND):
        shutil.copy(REPO / "modules" / MODULE / "rows" / f"{rs}.yaml", rows / f"{rs}.yaml")
    shutil.copy(REPO / "modules" / MODULE / "vocab.yaml", tmp_path / "modules" / MODULE / "vocab.yaml")
    shutil.copytree(FIXTURES / "ensembl", tmp_path / "cache" / "ensembl")
    return tmp_path


def load(tree: Path, rs: str) -> dict:
    return yaml.safe_load((tree / "modules" / MODULE / "rows" / f"{rs}.yaml").read_text())


def save(tree: Path, rs: str, row: dict) -> None:
    (tree / "modules" / MODULE / "rows" / f"{rs}.yaml").write_text(yaml.safe_dump(row, sort_keys=False, allow_unicode=True))


def rules(findings) -> list[tuple[str, str]]:
    return sorted((f.path.stem, f.where) for f in findings if f.kind is Kind.RULE)


def test_the_repository_rows_agree_with_their_records(tree: Path) -> None:
    found = check_alleles(tree, [MODULE], tree / "cache", offline)
    assert rules(found) == []
    assert sum(f.kind is Kind.ROW for f in found) == 3


def test_a_cached_record_another_tool_kept_whole_is_read_rather_than_crashed_on(tree: Path) -> None:
    """The cache is shared, and another tool keeps Ensembl's whole answer under the same name: 66 of
    statin_response's 113 panel records were of that shape, and the check died on a missing key. The untrimmed
    record reads as the same record; one with no GRCh38 mapping stays unknown."""
    rec = record(CLEAN, tree / "cache", offline)
    path = tree / "cache" / "ensembl" / f"{CLEAN}.json"
    whole = {"mappings": [{"assembly_name": "GRCh38", "allele_string": "/".join(rec["alleles"])},
                          {"assembly_name": "GRCh37", "allele_string": "N/N"}],
             "populations": [], "MAF": 0.1}
    path.write_text(json.dumps(whole))
    assert record(CLEAN, tree / "cache", offline)["alleles"] == rec["alleles"]
    path.write_text(json.dumps({"mappings": [{"assembly_name": "GRCh37", "allele_string": "N/N"}]}))
    assert record(CLEAN, tree / "cache", offline) is None


def test_an_effect_allele_printed_on_the_reverse_strand_fails(tree: Path) -> None:
    row = load(tree, SECOND)
    rec = record(SECOND, tree / "cache", offline)
    # an allele the record lacks whose complement it holds: printed on the reverse strand
    rev = next(a for a in "ACGT" if a not in rec["alleles"] and a.translate(COMPLEMENT) in rec["alleles"])
    row["effect"]["effect_allele"] = rev
    got = [f for f in row_findings(row, rec, MODULE, Path("x.yaml")) if f.kind is Kind.RULE]
    assert [(f.where, f.detail.split(":")[0]) for f in got] == [("effect.effect_allele", f"{rev} is not in the record "
                                                                      f"({'/'.join(rec['alleles'])}), its complement {rev.translate(COMPLEMENT)} is")]


def test_an_allele_in_neither_strand_of_the_record_fails(tree: Path) -> None:
    row = load(tree, CLEAN)
    rec = record(CLEAN, tree / "cache", offline)
    row["effect"]["effect_allele"] = "AT"  # an indel allele the SNV record cannot hold
    row["genotypes"][0]["genotype"] = "AT/AT"
    got = sorted((f.where, f.detail) for f in row_findings(row, rec, MODULE, Path("x.yaml")) if f.kind is Kind.RULE)
    assert [w for w, _ in got] == ["effect.effect_allele", "genotypes"]
    assert all("is not in the record" in d or "not in the record" in d for _, d in got)


def test_a_palindrome_near_one_half_needs_strand_unconfirmed(tree: Path) -> None:
    row = load(tree, PALINDROME)
    rec = record(PALINDROME, tree / "cache", offline)
    e = row["effect"]["effect_allele"]
    assert 0.4 <= rec["eur"][e] <= 0.6 and any(f["token"] == "strand_unconfirmed" for f in row["flags"])
    assert rules(row_findings(row, rec, MODULE, Path("p.yaml"))) == []
    row["flags"] = [f for f in row["flags"] if f["token"] != "strand_unconfirmed"]
    assert rules(row_findings(row, rec, MODULE, Path("p.yaml"))) == [("p", "flags")]


def test_a_record_that_cannot_be_read_is_unknown_never_a_pass(tree: Path) -> None:
    shutil.rmtree(tree / "cache" / "ensembl")
    found = check_alleles(tree, [MODULE], tree / "cache", offline)
    assert [f.kind for f in found] == [Kind.NO_RECORD] * 3


def test_the_command_passes_on_cached_records(tree: Path) -> None:
    result = CliRunner().invoke(app, ["check", "alleles", MODULE, "--root", str(tree)],
                                env={"CURATION_CACHE": str(tree / "cache")})
    assert result.exit_code == 0, result.output


def test_a_module_that_does_not_exist_is_input_missing(tree: Path) -> None:
    found = check_alleles(tree, ["no_such_module"], tree / "cache", offline)
    assert [f.kind for f in found] == [Kind.NO_MODULE]


INDELS = ("rs34229028", "rs35510806", "rs36002015", "rs5820757", "rs5867305", "rs72447384")  # coronary, VCF form


def coronary(rs: str) -> dict:
    return yaml.safe_load((REPO / "modules" / "coronary" / "rows" / f"{rs}.yaml").read_text())


@pytest.mark.parametrize("rs", INDELS)
def test_an_indel_in_vcf_form_matches_ensembls_trimmed_or_repeat_form(rs: str) -> None:
    rec = record(rs, FIXTURES, offline)
    row = coronary(rs)
    gt = {a for g in row["genotypes"] for a in g["genotype"].split("/")}
    assert len({len(a) for a in gt}) == 2 and not set(gt) <= set(rec["alleles"])  # the two forms really differ
    assert rules(row_findings(row, rec, "coronary", Path(f"{rs}.yaml"))) == []


def test_an_indel_of_another_inserted_sequence_fails() -> None:
    rs = "rs5867305"  # record -/A: a one-base A insertion
    rec = record(rs, FIXTURES, offline)
    row = coronary(rs)
    short = min((a for g in row["genotypes"] for a in g["genotype"].split("/")), key=len)
    for g in row["genotypes"]:
        g["genotype"] = "/".join(short + "G" if len(a) > len(short) else a for a in g["genotype"].split("/"))
    assert rules(row_findings(row, rec, "coronary", Path(f"{rs}.yaml"))) == [(rs, "genotypes")]


def test_a_snp_row_keeps_its_palindrome_check_where_the_record_also_holds_an_indel(tree: Path) -> None:
    row = load(tree, PALINDROME)
    row["flags"] = [f for f in row["flags"] if f["token"] != "strand_unconfirmed"]
    rec = record(PALINDROME, tree / "cache", offline)
    rec = {**rec, "alleles": [*rec["alleles"], rec["alleles"][0] + "T"]}  # a multi-allelic site with an insertion
    assert rules(row_findings(row, rec, MODULE, Path("p.yaml"))) == [("p", "flags")]


def test_the_seed_check_reads_every_seed_variant_no_row_replaces() -> None:
    from just_dna_curation.alleles import seed_rows
    import csv
    d = REPO / "modules" / "coronary"
    curated = {p.stem for p in (d / "rows").glob("*.yaml")}
    seed = {l["rsid"] for l in csv.DictReader((d / "seed" / "variants.csv").open()) if l["rsid"].startswith("rs")}
    got = seed_rows(d, curated)
    assert {r["rsid"] for r, _ in got} == seed - curated and curated & seed
    assert all(r["genotypes"] for r, _ in got)
    ambiguous = {l["rsid"] for l in csv.DictReader((d / "seed" / "variants.csv").open())
                 if "strand_ambiguous" in (l.get("flags") or "").split("|")} - curated
    assert {r["rsid"] for r, _ in got if {"token": "strand_unconfirmed"} in r["flags"]} == ambiguous


@pytest.mark.parametrize("freq, fails", [(0.9, True), (0.011, False), (0.0, False)])
def test_a_common_european_allele_the_row_lacks_fails(tree: Path, freq: float, fails: bool) -> None:
    """Module seat, 47f03588: a row listing an alternate allele Europeans don't carry gives most people no result. Only
    one of the two commonest alleles counts: a rare third one no study tested rightly gets none (650672557)."""
    row = load(tree, CLEAN)
    rec = record(CLEAN, tree / "cache", offline)
    gt = {a for g in row["genotypes"] for a in g["genotype"].split("/")}
    other = next(a for a in "ACGT" if a not in gt)
    rec = {"alleles": sorted({*rec["alleles"], other}), "eur": {**rec["eur"], other: freq}}
    assert rules(row_findings(row, rec, MODULE, Path(f"{CLEAN}.yaml"))) == ([(CLEAN, "genotypes")] if fails else [])


def raw_answer(rec: dict) -> bytes:
    """Ensembl's own shape for a record we already hold trimmed, so the expected values come from the fixture."""
    return json.dumps({"mappings": [{"assembly_name": "GRCh38", "allele_string": "/".join(rec["alleles"])}],
                       "populations": [{"population": EUR, "allele": a, "frequency": f}
                                       for a, f in sorted(rec["eur"].items())]}).encode()


def test_a_record_we_fetch_is_kept_in_our_own_folder_and_never_in_the_shared_one(tree: Path, tmp_path: Path) -> None:
    """RM30, the second half. `<cache>/ensembl/` belongs to another tool, which keeps Ensembl's whole answer there;
    our trimmed file under a name it expects to hold a whole answer breaks it exactly as its whole answer broke us."""
    rec = record(CLEAN, tree / "cache", offline)
    fresh = tmp_path / "fresh-cache"
    assert record(CLEAN, fresh, lambda url: raw_answer(rec)) == rec
    assert json.loads((fresh / "ensembl-curate" / f"{CLEAN}.json").read_text()) == rec
    assert not (fresh / "ensembl").exists()


def test_a_record_the_shared_folder_holds_is_still_read_and_not_fetched_again(tree: Path) -> None:
    """The shared folder stays useful read-only: whatever is already there costs no re-fetching."""
    def refuse(url: str) -> bytes:
        raise AssertionError(f"fetched {url}, which the shared cache already held")

    assert record(CLEAN, tree / "cache", refuse)["alleles"]
    assert not (tree / "cache" / "ensembl-curate").exists()


def test_prefetch_asks_only_for_records_neither_folder_holds(tree: Path) -> None:
    cache = tree / "cache"
    kept = record(CLEAN, cache, offline)
    (cache / "ensembl" / f"{SECOND}.json").rename(_ours_path(cache, SECOND))  # the same record, in our folder
    missing = "rs1805007"  # an MC1R row of this repository, kept in neither folder here
    assert not (cache / "ensembl" / f"{missing}.json").exists()
    asked: list[list[str]] = []

    def post(url: str, body: bytes) -> bytes:
        ids = json.loads(body)["ids"]
        asked.append(ids)
        return json.dumps({r: json.loads(raw_answer(kept)) for r in ids}).encode()

    prefetch([CLEAN, SECOND, missing], cache, post)
    assert asked == [[missing]]
    assert json.loads((cache / "ensembl-curate" / f"{missing}.json").read_text()) == kept
    assert not (cache / "ensembl" / f"{missing}.json").exists()


def _ours_path(cache: Path, rsid: str) -> Path:
    path = cache / "ensembl-curate" / f"{rsid}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    return path
