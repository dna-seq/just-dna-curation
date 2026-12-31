"""`curate check alleles` on a diplotype row (RM28): the row names no rsID, so its alleles are checked through the
sites its panel's `haplotypes.csv` defines. Records are served from a stub rather than Ensembl; every expectation is
read from the real panel at run time."""

from __future__ import annotations

import csv
import shutil
from pathlib import Path

import pytest
import yaml

from just_dna_curation.alleles import check_alleles, panel_lines
from just_dna_curation.check import Kind

REPO = Path(__file__).resolve().parent.parent
MODULE = "drug_response"
PANEL = REPO / "modules" / MODULE / "panels" / "cyp2c19"


@pytest.fixture()
def tree(tmp_path: Path) -> Path:
    m = tmp_path / "modules" / MODULE
    # rows read at one place name their rsid themselves, and are looked up by it: these tests are of the pairs
    shutil.copytree(REPO / "modules" / MODULE / "rows", m / "rows", ignore=shutil.ignore_patterns("*_rs[0-9]*_*.yaml"))
    shutil.copy(REPO / "modules" / MODULE / "vocab.yaml", m / "vocab.yaml")
    (m / "seed").mkdir()
    for t in ("diplotypes.csv", "haplotypes.csv"):
        shutil.copy(PANEL / t, m / "seed" / t)
    return tmp_path


def hap_rows(tree: Path) -> list[dict[str, str]]:
    with (tree / "modules" / MODULE / "seed" / "haplotypes.csv").open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def named(tree: Path) -> set[str]:
    """The haplotypes the module's diplotype rows actually name."""
    out: set[str] = set()
    for p in (tree / "modules" / MODULE / "rows").glob("*.yaml"):
        d = (yaml.safe_load(p.read_text()) or {}).get("diplotype") or {}
        out |= {str(d.get("haplotype_a")), str(d.get("haplotype_b"))}
    return out


def run(tree: Path, records: dict[str, dict | None]):
    """check_alleles with a stub record source; `records` maps an rsID to its record or None (unknown)."""
    seen: list[str] = []

    def get(url: str) -> bytes:
        raise AssertionError(f"no fetch expected: {url}")

    import just_dna_curation.alleles as mod
    real = mod.record
    mod.record = lambda rsid, cache, _get: (seen.append(rsid), records.get(rsid))[1]
    try:
        return check_alleles(tree, [MODULE], tree / "cache", get, None), seen
    finally:
        mod.record = real


def rec(alleles: list[str]) -> dict:
    return {"alleles": alleles, "eur": {}}


def test_a_diplotype_row_is_checked_through_its_panels_sites(tree: Path) -> None:
    lines = [r for r in hap_rows(tree) if r["haplotype_name"] in named(tree) and r["rsid"]]
    assert lines
    records = {r["rsid"]: rec([r["allele"], "N"]) for r in lines}
    findings, seen = run(tree, records)
    assert set(seen) >= {r["rsid"] for r in lines}  # every site of a named haplotype was looked up
    assert not [f for f in findings if f.kind is Kind.RULE]
    assert not [f for f in findings if f.kind is Kind.NO_RECORD]
    checked = {f.where for f in findings if f.kind is Kind.ROW and f.where}
    assert checked == {f"{r['gene']} {r['haplotype_name']} {r['rsid']}" for r in lines}


def test_a_defining_base_the_record_lacks_fails(tree: Path) -> None:
    lines = [r for r in hap_rows(tree) if r["haplotype_name"] in named(tree) and r["rsid"]]
    target = lines[0]
    records = {r["rsid"]: rec([r["allele"], "N"]) for r in lines}
    records[target["rsid"]] = rec(["N"])  # the record holds neither the base nor its complement
    findings, _ = run(tree, records)
    bad = [f for f in findings if f.kind is Kind.RULE]
    # one site can define several haplotypes (rs3758581 defines four of this panel's), and each one's claim at that
    # site is its own: breaking the record fails every line that names it, not only the first
    sharing = {(r["gene"], r["haplotype_name"]) for r in lines if r["rsid"] == target["rsid"]}
    assert len(sharing) > 1
    assert {f.where for f in bad} == {f"{g} {h} {target['rsid']}" for g, h in sharing}
    assert all("not in the record" in f.detail for f in bad)


def test_a_defining_base_on_the_reverse_strand_says_so(tree: Path) -> None:
    lines = [r for r in hap_rows(tree) if r["haplotype_name"] in named(tree) and len(r["allele"]) == 1 and r["rsid"]]
    target = lines[0]
    complement = {"A": "T", "T": "A", "C": "G", "G": "C"}[target["allele"]]
    records = {r["rsid"]: rec([r["allele"], "N"]) for r in lines}
    records[target["rsid"]] = rec([complement])
    findings, _ = run(tree, records)
    bad = [f for f in findings if f.kind is Kind.RULE]
    assert bad and "reverse strand" in bad[0].detail and complement in bad[0].detail


def test_a_site_with_no_record_is_unknown_not_a_pass(tree: Path) -> None:
    findings, _ = run(tree, {})
    assert not [f for f in findings if f.kind is Kind.RULE]
    unknown = [f for f in findings if f.kind is Kind.NO_RECORD]
    lines = {(r["gene"], r["haplotype_name"], r["rsid"]) for r in hap_rows(tree)
             if r["haplotype_name"] in named(tree) and r["rsid"]}
    assert {f.where for f in unknown} == {f"{g} {h} {r}" for g, h, r in lines}


def test_a_haplotype_no_row_names_is_not_looked_up(tree: Path) -> None:
    """A site is fetched because a row names the haplotype it defines, not because the panel lists it."""
    hap = tree / "modules" / MODULE / "seed" / "haplotypes.csv"
    lines = hap_rows(tree)
    spare = {**lines[0], "haplotype_name": "*99", "rsid": "rs999999999"}  # a haplotype no diplotype row names
    with hap.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(lines[0]))
        w.writeheader()
        w.writerows([*lines, spare])
    assert spare["haplotype_name"] not in named(tree)
    _, seen = run(tree, {})
    assert spare["rsid"] not in seen
    assert {r["rsid"] for r in lines if r["haplotype_name"] in named(tree)} <= set(seen)


def test_panel_lines_reads_the_seed_before_the_spec(tree: Path) -> None:
    m = tree / "modules" / MODULE
    (m / "spec").mkdir()
    (m / "spec" / "haplotypes.csv").write_text("haplotype_name,rsid,gene,allele\n*9,rs999,CYP2C19,A\n", encoding="utf-8")
    assert ("CYP2C19", "*9", "rs999", "A", m / "spec" / "haplotypes.csv") not in panel_lines(m)
    (m / "seed" / "haplotypes.csv").unlink()
    assert ("CYP2C19", "*9", "rs999", "A", m / "spec" / "haplotypes.csv") in panel_lines(m)


# ---- a filled reference base is checked by the genome, never by the panel agreeing with itself

def write_fill(folder: Path, rsid: str, ref: str, gene: str = "CYP2C19", hap: str = "*1") -> Path:
    d = folder / "panel_additions" / "fills"
    d.mkdir(parents=True, exist_ok=True)
    p = d / "haplotypes.csv"
    with p.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["haplotype_name", "gene", "rsid", "chrom", "start", "ref"])
        w.writeheader()
        w.writerow({"haplotype_name": hap, "gene": gene, "rsid": rsid, "chrom": "10", "start": "1", "ref": ref})
    return p


def test_a_filled_reference_base_the_genome_contradicts_fails(tree: Path) -> None:
    """rs3758581's four lines all carry G and GRCh38 carries A: every panel line agreeing is not evidence."""
    folder = tree / "modules" / MODULE
    write_fill(folder, "rs3758581", "G")
    findings, _ = run(tree, {"rs3758581": rec(["A", "C", "G", "T"])})
    bad = [f for f in findings if f.kind is Kind.RULE and "filled reference base" in f.detail]
    assert len(bad) == 1 and "is not GRCh38's" in bad[0].detail and "(A;" in bad[0].detail


def test_a_filled_reference_base_the_genome_confirms_passes(tree: Path) -> None:
    folder = tree / "modules" / MODULE
    write_fill(folder, "rs3758581", "A")
    findings, _ = run(tree, {"rs3758581": rec(["A", "C", "G", "T"])})
    assert not [f for f in findings if f.kind is Kind.RULE and "filled reference base" in f.detail]
    assert any(f.kind is Kind.ROW and f.where.endswith("rs3758581") for f in findings)


def test_a_filled_reference_base_with_no_record_is_unknown_not_a_pass(tree: Path) -> None:
    folder = tree / "modules" / MODULE
    write_fill(folder, "rs3758581", "G")
    findings, _ = run(tree, {})
    unknown = [f for f in findings if f.kind is Kind.NO_RECORD and "filled reference base" in f.detail]
    assert len(unknown) == 1
    assert not [f for f in findings if f.kind is Kind.RULE and "filled reference base" in f.detail]


def test_a_filled_base_that_is_an_indels_deleted_sequence_is_confirmed(tree: Path) -> None:
    """The module seat, 2026-12-22, filling CYP2C9's reference bases: the two deletion anchors came back as
    contradicted. They are not. Ensembl spells a deletion as the whole reference against the shorter allele, so
    `AA/A` and `AATGGAAAGAAATGGAA/AATGGAA` carry the deleted bases after the shared prefix. The panel writes those
    deleted bases, which is what VCF and PharmVar write, so the two agree and the check must say so (RM30).

    The records are the real ones: rs9332131 (CYP2C9 *6) and rs1304490498 (*25)."""
    folder = tree / "modules" / MODULE
    for rsid, alleles, filled in (("rs9332131", ["AA", "A", "AAA"], "A"),
                                  ("rs1304490498", ["AATGGAAAGAAATGGAA", "AATGGAA"], "AGAAATGGAA")):
        write_fill(folder, rsid, filled)
        findings, _ = run(tree, {rsid: rec(alleles)})
        bad = [f for f in findings if f.kind is Kind.RULE and "filled reference base" in f.detail]
        assert not bad, f"{rsid}: {bad[0].detail if bad else ''}"
        assert any(f.kind is Kind.ROW and f.where.endswith(rsid) for f in findings), rsid


def test_a_filled_base_an_indel_does_not_delete_still_fails(tree: Path) -> None:
    """The indel reading must not become a way for any base to pass. The deleted sequence is exact: one letter out
    and the fill is still contradicted (RM30)."""
    folder = tree / "modules" / MODULE
    write_fill(folder, "rs9332131", "C")
    findings, _ = run(tree, {"rs9332131": rec(["AA", "A", "AAA"])})
    bad = [f for f in findings if f.kind is Kind.RULE and "filled reference base" in f.detail]
    assert len(bad) == 1, [f.detail for f in findings]
    write_fill(folder, "rs1304490498", "AGAAATGGAT")
    findings, _ = run(tree, {"rs1304490498": rec(["AATGGAAAGAAATGGAA", "AATGGAA"])})
    assert [f for f in findings if f.kind is Kind.RULE and "filled reference base" in f.detail]


def test_a_defining_allele_that_is_an_indels_deleted_sequence_is_read_as_the_record_spells_it(tree: Path) -> None:
    """The same indel blindness sat in the haplotype check, and the real data found it: CYP2C9 *1 names
    AGAAATGGAA at rs1304490498, which is what the record's deletion removes, and the check called it absent.
    A panel writes the deleted bases; Ensembl writes the whole reference. One letter out still fails (RM30)."""
    from just_dna_curation.alleles import haplotype_findings
    record = {"alleles": ["AATGGAAAGAAATGGAA", "AATGGAA"], "eur": {}}
    ok = haplotype_findings("CYP2C9", "*1", "rs1304490498", "AGAAATGGAA", record, "m", Path("p"))
    assert not [f for f in ok if f.kind is Kind.RULE], [f.detail for f in ok]
    bad = haplotype_findings("CYP2C9", "*1", "rs1304490498", "AGAAATGGAT", record, "m", Path("p"))
    assert [f for f in bad if f.kind is Kind.RULE and "not in the record" in f.detail]
    short = {"alleles": ["AA", "A", "AAA"], "eur": {}}
    assert not [f for f in haplotype_findings("CYP2C9", "*6", "rs9332131", "A", short, "m", Path("p"))
                if f.kind is Kind.RULE]


# the five frozen `*1` lines of CYP2D6 at places where a rare version repeats a short stretch, with the records as
# Ensembl holds them (read from the cache 2026-12-27): what the panel writes, then the record's alleles
REPEATS = [
    ("rs72549346", "AC", ["CAC", "CACAC"]),
    ("rs72549354", "C", ["CCC", "CCCC"]),
    ("rs763609904", "C", ["CC", "CCC"]),
    ("rs765776661", "AGTGGGCAC", ["CAGTGGGCAC", "CAGTGGGCACAGTGGGCAC"]),
    ("rs72549356", "AAAGGGGCG", ["GGGGCGAAAGGGGCG", "GGGGCGAAAGGGGCGAAAGGGGCG", "GGGGCGAAAGGGGCGAAAGGGGCGAAAGGGGCG",
                                 "GGGGCGAAAGGGGCGAAAGGGGCGAAAGGGGCGAAAGGGGCG"]),
]


@pytest.mark.parametrize(("rsid", "stretch", "alleles"), REPEATS)
def test_a_panel_line_writing_the_stretch_an_insertion_repeats_is_read_as_the_record_spells_it(
        rsid: str, stretch: str, alleles: list[str]) -> None:
    from just_dna_curation.alleles import filled_ref_findings, haplotype_findings
    record = {"alleles": alleles, "eur": {}}
    assert not [f for f in haplotype_findings("CYP2D6", "*1", rsid, stretch, record, "m", Path("p")) if f.kind is Kind.RULE]
    assert [f.kind for f in filled_ref_findings(f"CYP2D6 *1 {rsid}", stretch, record, "m", Path("p"))] == [Kind.ROW]


@pytest.mark.parametrize(("rsid", "stretch", "alleles"), REPEATS)
def test_a_stretch_one_letter_out_or_one_the_reference_does_not_end_with_still_fails(
        rsid: str, stretch: str, alleles: list[str]) -> None:
    from just_dna_curation.alleles import filled_ref_findings, haplotype_findings
    record = {"alleles": alleles, "eur": {}}
    other = "G" if stretch[-1] != "G" else "T"
    for wrong in (stretch[:-1] + other, other + stretch):
        assert [f for f in haplotype_findings("CYP2D6", "*1", rsid, wrong, record, "m", Path("p")) if f.kind is Kind.RULE], wrong
        assert [f.kind for f in filled_ref_findings("w", wrong, record, "m", Path("p"))] == [Kind.RULE], wrong


def test_added_letters_that_are_not_whole_copies_of_what_the_reference_ends_with_name_no_stretch() -> None:
    from just_dna_curation.alleles import _repeated_sequences
    assert _repeated_sequences(["CAC", "CACAC"]) == {"AC"}
    assert _repeated_sequences(["CC", "CCCC"]) == {"C", "CC"}  # two more copies of C, or one of CC: both end the reference
    assert _repeated_sequences(["CAC", "CACGT"]) == set()      # the reference does not end with what was added
    assert _repeated_sequences(["CAC", "CA"]) == set() == _repeated_sequences([])  # a deletion, and no record

