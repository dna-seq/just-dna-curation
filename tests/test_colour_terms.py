"""The refitted eye and hair models as model terms (`scripts/colour_model/terms.py` writes them).

The fitted models live outside git, so what is held here is the table against itself, the format and the published
model: the script itself refuses to write a table that does not give the fitted model's probabilities."""

import csv
from collections import defaultdict
from pathlib import Path

from just_dna_format.scoring import ModelTermRow

REPO = Path(__file__).parent.parent
TABLE = REPO / "modules/skin_looks/spec/model_terms.csv"
FLIP = str.maketrans("ACGT", "TGCA")


def lines(path):
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def test_every_line_is_a_model_term_of_the_installed_format():
    for r in lines(TABLE):
        ModelTermRow.model_validate({k: (v or None) for k, v in r.items()})


def test_each_class_of_a_model_carries_one_constant_and_the_same_places():
    by = defaultdict(lambda: defaultdict(list))
    for r in lines(TABLE):
        by[r["model"]][r["phenotype"]].append(r)
    assert set(by) == {"refitted_eye", "refitted_hair"}
    assert set(by["refitted_eye"]) == {"intermediate", "brown"}          # blue is the class the others stand against
    assert set(by["refitted_hair"]) == {"brown", "red", "black"}         # blond likewise
    for model, classes in by.items():
        places = None
        for cls, rs in classes.items():
            assert [r["covariate"] for r in rs].count("constant") == 1, (model, cls)
            here = {(r["rsid"], r["effect_allele"], r["effect_allele_frequency"]) for r in rs if r["covariate"] == ""}
            assert len(here) == len(rs) - 1, (model, cls)
            assert all(rsid and allele and 0 <= float(f) <= 1 for rsid, allele, f in here)
            assert places in (None, here), f"{model}: {cls} does not stand on the places its other classes do"
            places = here
            assert all(r["start"] == r["chrom"] == "" for r in rs)       # the fit's positions are the older build's


def test_each_place_and_its_letter_are_the_published_models():
    published = defaultdict(dict)
    for r in lines(REPO / "scripts/colour_model/published_model.csv"):
        if r["rsid"]:
            published[r["model"].replace("hirisplex_", "refitted_")][r["rsid"]] = r["effect_allele"]
    for r in lines(TABLE):
        if r["covariate"] == "constant":
            continue
        letter = published[r["model"]][r["rsid"]]                        # a KeyError is a place the published model lacks
        assert r["effect_allele"] in (letter, letter.translate(FLIP)), r


def test_the_eye_model_needs_no_place_that_short_reads_cannot_give():
    eye = {r["rsid"] for r in lines(TABLE) if r["model"] == "refitted_eye" and r["rsid"]}
    assert eye == {"rs12913832", "rs1800407", "rs12896399", "rs16891982"}  # rs1393350 left four of seven people without an answer
