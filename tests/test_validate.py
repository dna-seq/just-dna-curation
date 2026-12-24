"""`curate validate`: a row's cited study held against the GWAS Catalog's entry for the same paper (ROADMAP RM17).

The rows are the repository's own; the Catalog entries are the ones its API returned on 2026-12-14 for those papers,
kept here as the input the comparison reads."""

from pathlib import Path

import yaml

from just_dna_curation.validate import Status, cited_studies, compare_study, wilson

REPO = Path(__file__).resolve().parents[1]

# GWAS Catalog v2, associations?pubmed_id=33568662 (Dashti 2021) and 29942085 (Nagel 2018), the entries for these rsids
NAP = {"snp_allele": [{"effect_allele": "C", "rs_id": "rs1001817"}], "or_per_copy_num": None,
       "beta": "0.0083 unit increase", "p_value": 2e-22}
NEUROTICISM = {"snp_allele": [{"effect_allele": "C", "rs_id": "rs1002655"}], "or_per_copy_num": None,
               "beta": "7.222 z score increase", "p_value": 5e-13}


def row(module: str, rsid: str) -> dict:
    return yaml.safe_load((REPO / "modules" / module / "rows" / f"{rsid}.yaml").read_text())


def anchor(r: dict) -> dict:
    return cited_studies(r)[0]


def test_a_row_the_catalog_lists_with_the_same_allele_and_direction_agrees() -> None:
    r = row("sleep_rhythm_quirks", "rs1001817")
    got = compare_study(r, anchor(r), [NAP])
    assert (got.status, got.our_allele, got.catalog_allele, got.our_direction, got.catalog_direction) == \
        (Status.P_DIFFERS, "C", "C", "+", "+")  # 1.7e-10 here, 2e-22 in the Catalog: another analysis of the paper


def test_the_catalog_naming_the_other_allele_turns_its_direction() -> None:
    r = row("sleep_rhythm_quirks", "rs1001817")
    other = next(a for a in sorted({x for g in r["genotypes"] for x in g["genotype"].split("/")}) if a != "C")
    flipped = {**NAP, "snp_allele": [{"effect_allele": other, "rs_id": "rs1001817"}], "beta": "0.0083 unit decrease"}
    assert compare_study(r, anchor(r), [flipped]).status is Status.P_DIFFERS
    wrong = {**flipped, "beta": "0.0083 unit increase"}
    assert compare_study(r, anchor(r), [wrong]).status is Status.DIRECTION_DIFFERS


def test_the_opposite_direction_for_the_same_allele_is_a_disagreement() -> None:
    r = row("sleep_rhythm_quirks", "rs1001817")
    assert compare_study(r, anchor(r), [{**NAP, "beta": "0.0083 unit decrease"}]).status is Status.DIRECTION_DIFFERS


def test_a_study_reporting_a_z_only_takes_its_sign_for_the_allele_it_names() -> None:
    r = row("big_five_personality_snps", "rs1002655")
    study = next(s for s in cited_studies(r) if s["note"] == "pmid-29942085")
    # the figure stands in the curator's note and the reader's cell holds none (2026-12-25: a sweep that wrote the
    # reader's cell in plain words took 903 studies' only direction with it)
    study = study | {"analysis_note": "Weighted z-score meta-analysis (METAL); Z 7.222 for C; directions +++",
                     "statistical_test": "Studies pooled by how many people each held"}
    got = compare_study(r, study, [NEUROTICISM])
    assert (got.status, got.our_direction) == (Status.AGREES, "+")
    assert compare_study(r, study, [{**NEUROTICISM, "beta": "7.222 z score decrease"}]).status is Status.DIRECTION_DIFFERS


def test_unknowns_stay_unknown() -> None:
    r = row("sleep_rhythm_quirks", "rs1001817")
    assert compare_study(r, anchor(r), []).status is Status.NOT_LISTED
    unknown_allele = {**NAP, "snp_allele": [{"effect_allele": "?", "rs_id": "rs1001817"}]}
    assert compare_study(r, anchor(r), [unknown_allele]).status is Status.CATALOG_ALLELE_UNKNOWN
    assert compare_study(r, anchor(r), [{**NAP, "beta": "-"}]).status is Status.NO_SIZE


def test_the_wilson_interval_brackets_the_rate_and_says_nothing_of_no_data() -> None:
    lo, hi = wilson(300, 300)
    assert 0.98 < lo < 1.0 and hi == 1.0
    assert wilson(0, 0) == (0.0, 1.0)
    lo, hi = wilson(5, 10)
    assert lo < 0.5 < hi and abs((0.5 - lo) - (hi - 0.5)) < 1e-9
