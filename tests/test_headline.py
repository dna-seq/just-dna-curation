"""Headlines written by the export from a row's fields (ROADMAP RM18), on the repository's own rows: each form of
docs/FORMATS.md, and the written headline it must reproduce."""

import shutil
from pathlib import Path

import yaml

from just_dna_curation.check import _states_per_copy
from just_dna_curation.headline import MINUS, generated_headline

REPO = Path(__file__).resolve().parents[1]
SPEC = {"neuroticism": {"name": "Neuroticism", "unit": "score", "higher": "Higher neuroticism", "lower": "Lower neuroticism"},
        "coronary": {"name": "Coronary disease", "higher": "Higher odds", "lower": "Lower odds"}}

NO_UNIT = {k: v for k, v in SPEC["neuroticism"].items() if k != "unit"}


def row(module: str, rsid: str) -> dict:
    return yaml.safe_load((REPO / "modules" / module / "rows" / f"{rsid}.yaml").read_text())


def measured(module: str, trait: str | None = None) -> tuple[str, dict]:
    """The first row of the module with a measured beta or OR per copy, of the trait asked."""
    for p in sorted((REPO / "modules" / module / "rows").glob("*.yaml")):
        r = yaml.safe_load(p.read_text())
        e = r.get("effect") or {}
        if (trait is None or r.get("trait") == trait) and e.get("effect_size") not in (None, "") \
                and e.get("effect_model") == "per_allele" and _states_per_copy(r):
            return p.stem, r
    raise AssertionError(f"{module} has no measured per-copy row")


def test_a_measured_beta_gives_direction_trait_copies_and_value_per_copy() -> None:
    _, r = measured("big_five_personality_snps", "neuroticism")
    e = r["effect"]
    other = next(a for g in r["genotypes"] for a in g["genotype"].split("/") if a != e["effect_allele"])
    one = "/".join(sorted([e["effect_allele"], other]))
    got = generated_headline(r, one, SPEC, True)
    size = float(e["effect_size"])
    word = "Higher" if size > 0 else "Lower"
    assert got is not None and got.startswith(f"{word} neuroticism: 1 {e['effect_allele']} (")
    assert got.endswith(" score/copy)") and (("+" in got) if size > 0 else (MINUS in got))
    # the curator's own headline for that genotype: direction and copies alone, since a reader cannot picture a point of a
    # neuroticism score (2026-12-25), which is what the generator writes for a trait given no unit
    written = next((g.get("phenotype") for g in r["genotypes"] if g["genotype"] == one), None)
    if written and written[0] in "HL":
        assert written == generated_headline(r, one, {"neuroticism": NO_UNIT}, True)


def test_zero_copies_name_the_trait_and_the_allele_only() -> None:
    _, r = measured("big_five_personality_snps", "neuroticism")
    e = r["effect"]["effect_allele"]
    other = next(a for g in r["genotypes"] for a in g["genotype"].split("/") if a != e)
    assert generated_headline(r, f"{other}/{other}", SPEC, True) == f"Neuroticism: 0 {e} copies"


def test_an_odds_ratio_reads_higher_or_lower_odds_and_earns_per_copy_only_with_a_per_copy_model() -> None:
    _, r = measured("coronary")
    e = r["effect"]
    spec = {r.get("trait") or "coronary": SPEC["coronary"]}
    g = f"{e['effect_allele']}/{e['effect_allele']}"
    with_model = generated_headline(r, g, spec, True)
    assert with_model is not None and with_model.endswith("× odds/copy)") and "OR" not in with_model
    assert with_model.startswith("Higher odds" if float(e["effect_size"]) > 1 else "Lower odds")
    assert not generated_headline(r, g, spec, False).endswith("/copy)")


def test_no_form_fits_a_carrier_model_a_missing_effect_or_an_unmapped_trait() -> None:
    _, r = measured("coronary")
    spec = {r.get("trait") or "coronary": SPEC["coronary"]}
    g = r["genotypes"][0]["genotype"]
    assert generated_headline({**r, "effect": {**r["effect"], "effect_model": "carrier"}}, g, spec, True) is None
    assert generated_headline({k: v for k, v in r.items() if k != "effect"}, g, spec, True) is None
    assert generated_headline({**r, "trait": "elsewhere"}, g, {"a": SPEC["coronary"], "b": SPEC["coronary"]}, True) is None


def test_a_genotype_without_a_phenotype_is_exported_with_the_generated_one(tmp_path: Path) -> None:
    from just_dna_curation.export import export_module
    import csv, io

    module = "big_five_personality_snps"
    for d in sorted((REPO / "modules").iterdir()):
        if (d / "seed").is_dir():
            shutil.copytree(d / "seed", tmp_path / "modules" / d.name / "seed")
    m = tmp_path / "modules" / module
    shutil.copytree(REPO / "modules" / module / "rows", m / "rows")
    shutil.copy(REPO / "modules" / module / "vocab.yaml", m / "vocab.yaml")
    (m / "spec").mkdir()
    shutil.copy(REPO / "modules" / module / "spec" / "module_spec.yaml", m / "spec" / "module_spec.yaml")
    shutil.copytree(REPO / "corpus", tmp_path / "corpus")
    vocab = yaml.safe_load((m / "vocab.yaml").read_text())
    vocab["headline"] = {"neuroticism": NO_UNIT}   # as the module's own headlines are written: no figure
    (m / "vocab.yaml").write_text(yaml.safe_dump(vocab, sort_keys=False, allow_unicode=True))
    rsid, r = measured(module, "neuroticism")
    path = m / "rows" / f"{rsid}.yaml"
    data = yaml.safe_load(path.read_text())
    target = next(g for g in data["genotypes"] if data["effect"]["effect_allele"] in g["genotype"].split("/"))
    target.pop("phenotype")
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True))
    lines = list(csv.DictReader(io.StringIO(export_module(tmp_path, module).variants)))
    line = next(x for x in lines if x["rsid"] == data["rsid"] and x["genotype"] == target["genotype"])
    assert line["phenotype"] == generated_headline(data, target["genotype"], {"neuroticism": NO_UNIT}, _states_per_copy(data))


def test_a_beta_in_standard_deviations_or_no_unit_gives_the_direction_only() -> None:
    """Anton, 2026-12-18: "beta -0.064 as reported ... is read like jibberish for non expert" (desk
    https://github.com/longevity-genie/desk/issues/227): a coefficient no reader can picture leaves the headline; a unit
    one can (a score, mg/dL) keeps its value."""
    _, r = measured("big_five_personality_snps", "neuroticism")
    e = r["effect"]
    g = f"{e['effect_allele']}/{e['effect_allele']}"
    size = float(e["effect_size"])
    word = "Higher neuroticism" if size > 0 else "Lower neuroticism"
    for unit in ("SD", "sd", None, "as reported"):
        spec = {"neuroticism": {**SPEC["neuroticism"], "unit": unit}}
        assert generated_headline(r, g, spec, True) == f"{word}: 2 {e['effect_allele']}", unit
    for unit in ("score", "mg/dL"):
        spec = {"neuroticism": {**SPEC["neuroticism"], "unit": unit}}
        assert generated_headline(r, g, spec, True).endswith(f" {unit}/copy)"), unit


def test_an_odds_ratio_headline_never_names_the_acronym() -> None:
    """Anton, 2026-12-20: "do you fucking really think that users understand what OR acronym is". An odds ratio reads as
    its multiple, "1.08× odds/copy"; a hazard ratio as "× risk"."""
    _, r = measured("coronary")
    e = r["effect"]
    spec = {r.get("trait") or "coronary": SPEC["coronary"]}
    g = f"{e['effect_allele']}/{e['effect_allele']}"
    odds = generated_headline(r, g, spec, True)
    risk = generated_headline({**r, "effect": {**e, "effect_measure": "HR"}}, g, spec, True)
    for text, word in ((odds, "odds"), (risk, "risk")):
        assert text is not None and "OR" not in text.split() and "HR" not in text.split()
        assert text.endswith(f"× {word}/copy)")
        assert float(text.rsplit("(", 1)[1].split("×")[0]) in (round(float(e["effect_size"]), 2), round(float(e["effect_size"]), 3))
