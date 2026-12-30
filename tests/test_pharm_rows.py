"""Pharm-variant rows (docs/FORMATS.md): a result read at one place of a gene, per medicine. The tree is drug_response's
real rows, vocabulary and corpus with the CYP2C19 panel's tables and the DPYD panel's own `pharm_variants.csv` as the
spec. The module's own curated rows of this kind are left out of the tree, and each test builds one at run time from the panel's own lines for a
place and medicine (its genotypes, kinds of effect, annotation ids and words) and a real row's tier and studies."""

from __future__ import annotations

import csv
import io
import shutil
from pathlib import Path

import pytest
import yaml

from just_dna_curation.check import FAILING, Kind, check_rows, pharm_file_stem
from just_dna_curation.export import Refused, export_module, write
from just_dna_curation.seed import PANEL_TABLES, PHARM_TABLE, add_to_seed, seed_module, seed_tables

REPO = Path(__file__).resolve().parent.parent
MODULE = "drug_response"
PANELS = REPO / "modules" / MODULE / "panels"
BORROWED = "cyp2c19_17_2_clopidogrel"  # a real row whose group, tier, flags and studies the built row carries
RSID, DRUG, OTHER_DRUG = "rs3918290", "fluorouracil", "capecitabine"
STEM = pharm_file_stem("DPYD", RSID, DRUG)
REAL = shutil.ignore_patterns("*_rs[0-9]*_*.yaml")  # the curated rows of this kind, which one test below puts back


def table(text: str) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(text)))


def panel_lines(rsid: str = RSID, drug: str = DRUG) -> list[dict[str, str]]:
    return [d for d in table((PANELS / "dpyd" / PHARM_TABLE).read_text()) if d["rsid"] == rsid and d["drug"] == drug]


def built_row(tree: Path, verdict: str = "kept") -> dict:
    real = yaml.safe_load((tree / "modules" / MODULE / "rows" / f"{BORROWED}.yaml").read_text())
    row = {k: real[k] for k in ("group", "trait", "tier", "flags", "studies") if k in real}
    row.update(pharm_variant={"gene": "DPYD", "rsid": RSID}, gene="DPYD", drug=DRUG, verdict=verdict)
    row["calls"] = [{"genotype": d["genotype"], "phenotype_category": d["phenotype_category"],
                     "annotation_id": d["annotation_id"], "evidence_level": d["evidence_level"],
                     "phenotype": f"Curated {d['genotype']} {d['phenotype_category']}",
                     "conclusion": "Curated: " + d["conclusion"]} for d in panel_lines()]
    return row


def put(tree: Path, row: dict, stem: str = STEM) -> None:
    (tree / "modules" / MODULE / "rows" / f"{stem}.yaml").write_text(yaml.safe_dump(row, sort_keys=False, allow_unicode=True))


@pytest.fixture()
def tree(tmp_path: Path) -> Path:
    m = tmp_path / "modules" / MODULE
    shutil.copytree(REPO / "modules" / MODULE / "rows", m / "rows", ignore=REAL)
    vocab = yaml.safe_load((REPO / "modules" / MODULE / "vocab.yaml").read_text())
    # the module may hold these two as waiting or released, as its own state moves: the tree releases both
    vocab["release_drugs"] = [*(d for d in vocab["release_drugs"] if d not in (DRUG, OTHER_DRUG)), DRUG, OTHER_DRUG]
    vocab["waiting_drugs"] = [d for d in vocab.get("waiting_drugs") or [] if d not in (DRUG, OTHER_DRUG)]
    (m / "vocab.yaml").write_text(yaml.safe_dump(vocab, sort_keys=False, allow_unicode=True))
    (m / "spec").mkdir()
    for t in (*PANEL_TABLES, "module_spec.yaml"):
        shutil.copy(PANELS / "cyp2c19" / t, m / "spec" / t)
    shutil.copy(PANELS / "dpyd" / PHARM_TABLE, m / "spec" / PHARM_TABLE)
    (tmp_path / "corpus").symlink_to(REPO / "corpus", target_is_directory=True)  # read, never changed here
    seed_module(m)
    for p in sorted((m / "rows").glob("*.yaml")):
        p.write_text(p.read_text().replace("verdict: added", "verdict: kept"))
    return tmp_path


def failing(tree: Path) -> list[tuple[str, str, str]]:
    return [(f.path.stem, f.where, f.detail) for f in check_rows(tree, [MODULE]) if f.kind in FAILING]


def test_the_seed_takes_the_table_beside_a_panel_and_alone(tree: Path, tmp_path: Path) -> None:
    seed = tree / "modules" / MODULE / "seed"
    assert (seed / PHARM_TABLE).read_bytes() == (PANELS / "dpyd" / PHARM_TABLE).read_bytes()
    alone = tmp_path / "alone"
    (alone / "spec").mkdir(parents=True)
    shutil.copy(PANELS / "dpyd" / PHARM_TABLE, alone / "spec" / PHARM_TABLE)
    assert seed_tables(alone / "spec") == [PHARM_TABLE]


def test_the_modules_own_rows_pass_and_reach_the_export(tree: Path) -> None:
    real = sorted((REPO / "modules" / MODULE / "rows").glob("*_rs[0-9]*_*.yaml"))
    assert real
    for p in real:
        put(tree, {**yaml.safe_load(p.read_text()), "verdict": "kept"}, p.stem)
    assert failing(tree) == []
    said = {(d["rsid"], d["drug"], d["genotype"]): d["conclusion"] for d in table(export_module(tree, MODULE).pharm_variants)}
    for p in real:
        row = yaml.safe_load(p.read_text())
        for call in row["calls"]:
            assert said[row["pharm_variant"]["rsid"], row["drug"], call["genotype"]] == " ".join(call["conclusion"].split())


def test_a_seed_that_lacks_the_table_grows_it(tree: Path) -> None:
    m = tree / "modules" / MODULE
    (m / "seed" / PHARM_TABLE).unlink()
    assert add_to_seed(m) == [PHARM_TABLE]
    assert (m / "seed" / PHARM_TABLE).read_bytes() == (m / "spec" / PHARM_TABLE).read_bytes()


def test_without_a_row_the_seed_lines_of_released_drugs_are_written_as_they_are(tree: Path) -> None:
    out = export_module(tree, MODULE)
    assert table(out.pharm_variants) == table((PANELS / "dpyd" / PHARM_TABLE).read_text())


def test_a_drug_outside_the_release_has_its_seed_lines_left_out_and_counted(tree: Path) -> None:
    vocab_path = tree / "modules" / MODULE / "vocab.yaml"
    vocab = yaml.safe_load(vocab_path.read_text())
    vocab["release_drugs"].remove(OTHER_DRUG)
    vocab_path.write_text(yaml.safe_dump(vocab, sort_keys=False, allow_unicode=True))
    out = export_module(tree, MODULE)
    seed = table((PANELS / "dpyd" / PHARM_TABLE).read_text())
    assert table(out.pharm_variants) == [d for d in seed if d["drug"] != OTHER_DRUG]
    left = [details for _, _, details in out.by_reason() if any(OTHER_DRUG in x for x in details)]
    assert left, "the lines left out are said, by drug"


def test_with_no_line_released_no_table_is_written_and_an_older_one_is_removed(tree: Path) -> None:
    """The compiler refuses the table present with no line (the module seat, 2026-12-30)."""
    vocab_path = tree / "modules" / MODULE / "vocab.yaml"
    vocab = yaml.safe_load(vocab_path.read_text())
    vocab["release_drugs"] = [d for d in vocab["release_drugs"] if d not in (DRUG, OTHER_DRUG)]
    vocab["waiting_drugs"] = [*(vocab.get("waiting_drugs") or []), DRUG, OTHER_DRUG]
    vocab_path.write_text(yaml.safe_dump(vocab, sort_keys=False, allow_unicode=True))
    out = export_module(tree, MODULE)
    assert out.pharm_variants is None and out.pharm_empty
    target = tree / "out"
    target.mkdir()
    (target / PHARM_TABLE).write_text("left by an earlier export\n")
    write(out, target, tree / "modules" / MODULE)
    assert not (target / PHARM_TABLE).exists() and (target / "diplotypes.csv").is_file()


def test_a_built_row_passes_and_replaces_every_seed_line_of_its_place_and_drug(tree: Path) -> None:
    row = built_row(tree)
    put(tree, row)
    assert failing(tree) == []
    assert STEM in {f.path.stem for f in check_rows(tree, [MODULE]) if f.kind is Kind.ROW}
    out = export_module(tree, MODULE)
    seed, got = table((PANELS / "dpyd" / PHARM_TABLE).read_text()), table(out.pharm_variants)

    def ours(d: dict) -> bool:
        return d["rsid"] == RSID and d["drug"] == DRUG
    assert [d for d in got if not ours(d)] == [d for d in seed if not ours(d)]
    mine = [d for d in got if ours(d)]
    assert len(mine) == len(row["calls"]) == len([d for d in seed if ours(d)])
    for d, e in zip(mine, row["calls"]):
        assert (d["genotype"], d["phenotype_category"], d["annotation_id"], d["evidence_level"]) == \
               (e["genotype"], e["phenotype_category"], e["annotation_id"], e["evidence_level"])
        assert d["conclusion"] == " ".join(e["conclusion"].split()) and d["conclusion_concise"] == e["phenotype"]
        assert d["gene"] == "DPYD"
    # the row's place in the seed's order is kept: the first line of the place and drug is where its lines begin
    assert got.index(mine[0]) == next(i for i, d in enumerate(seed) if ours(d))
    note = next(s["note"] for s in row["studies"] if s.get("role") == "anchor") if any(
        s.get("role") == "anchor" for s in row["studies"]) else row["studies"][0]["note"]
    head = yaml.safe_load((tree / "corpus" / f"{note}.md").read_text().split("---")[1])
    assert {d["pmid"] for d in mine} == {str(head["pmid"])}


def test_the_export_command_writes_the_table(tree: Path) -> None:
    put(tree, built_row(tree))
    out = export_module(tree, MODULE)
    target = tree / "out"
    write(out, target, tree / "modules" / MODULE)
    assert (target / PHARM_TABLE).read_bytes().decode("utf-8") == out.pharm_variants and not out.pharm_empty
    assert (target / "diplotypes.csv").is_file()


def test_requires_callable_is_written_as_the_row_says_and_left_empty_where_it_says_nothing(tree: Path) -> None:
    row = built_row(tree)
    row["calls"][0]["requires_callable"] = True
    row["calls"][1]["requires_callable"] = False
    put(tree, row)
    mine = [d for d in table(export_module(tree, MODULE).pharm_variants) if d["rsid"] == RSID and d["drug"] == DRUG]
    assert [d["requires_callable"] for d in mine[:3]] == ["true", "false", ""]


def test_added_fails_where_the_seed_holds_the_place_and_drug(tree: Path) -> None:
    put(tree, built_row(tree, verdict="added"))
    assert any(w == "verdict" and f"holds {RSID} for {DRUG}" in x for _, w, x in failing(tree))


def test_a_dropped_row_removes_its_place_and_drug(tree: Path) -> None:
    row = built_row(tree, verdict="dropped")
    row["verdict_reason"] = "dropped in this test"
    put(tree, row)
    assert failing(tree) == []
    got = table(export_module(tree, MODULE).pharm_variants)
    assert not [d for d in got if d["rsid"] == RSID and d["drug"] == DRUG]
    assert [d for d in got if d["rsid"] == RSID and d["drug"] == OTHER_DRUG] == panel_lines(RSID, OTHER_DRUG)


def test_a_row_without_a_seed_table_is_refused(tree: Path) -> None:
    put(tree, built_row(tree))
    (tree / "modules" / MODULE / "seed" / PHARM_TABLE).unlink()
    with pytest.raises(Refused, match="no pharm_variants.csv"):
        export_module(tree, MODULE)


def test_a_row_of_a_drug_in_neither_list_fails(tree: Path) -> None:
    row = built_row(tree)
    row["drug"] = "tegafur"
    put(tree, row, pharm_file_stem("DPYD", RSID, "tegafur"))
    assert any(w == "drug" and "tegafur is not in vocab.yaml release_drugs" in x for _, w, x in failing(tree))


def test_a_row_of_a_waiting_drug_is_checked_and_left_out_aloud(tree: Path) -> None:
    vocab_path = tree / "modules" / MODULE / "vocab.yaml"
    vocab = yaml.safe_load(vocab_path.read_text())
    vocab["release_drugs"].remove(DRUG)
    vocab["waiting_drugs"] = [*(vocab.get("waiting_drugs") or []), DRUG]
    vocab_path.write_text(yaml.safe_dump(vocab, sort_keys=False, allow_unicode=True))
    put(tree, built_row(tree))
    assert failing(tree) == []
    out = export_module(tree, MODULE)
    assert not [d for d in table(out.pharm_variants) if d["drug"] == DRUG]
    assert any(DRUG in details for _, _, details in out.by_reason())


@pytest.mark.parametrize("change, where, said", [
    (lambda r: r["calls"][1].update(genotype="T/C"), "calls[1].genotype", "sorted, C/T"),
    (lambda r: r["calls"][0].update(genotype="CC"), None, None),  # one allele of two letters: legal spelling, see below
    (lambda r: r["calls"][0].update(genotype="C/C/T"), "calls[0].genotype", "one or two alleles"),
    (lambda r: r["calls"][0].update(genotype="C/del"), "calls[0].genotype", "one or two alleles"),
    (lambda r: r["calls"][0].update(phenotype_category="harm"), "calls[0].phenotype_category", "is not one of"),
    (lambda r: r["calls"][0].update(evidence_level="9"), "calls[0].evidence_level", "is not one of"),
    (lambda r: r["calls"][0].update(annotation_id=827843617), "calls[0].annotation_id", "is not a string"),
    (lambda r: r["calls"][0].update(requires_callable="yes"), "calls[0].requires_callable", "true or false"),
    (lambda r: r["calls"][0].update(phenotype="one two three four five six seven"), "calls[0].phenotype", "at most six"),
    (lambda r: r["calls"][0].pop("conclusion"), "calls[0].conclusion", "required"),
    (lambda r: r["calls"].append(dict(r["calls"][0])), f"calls[{len(panel_lines())}].genotype", "written twice"),
    (lambda r: r["pharm_variant"].update(rsid="3918290"), "pharm_variant.rsid", "is not rs<digits>"),
    (lambda r: r["pharm_variant"].update(gene="DPYS"), "pharm_variant.gene", "but the row's gene is DPYD"),
    (lambda r: r.update(rsid=RSID), "rsid", "carries pharm_variant, drug and calls instead"),
    (lambda r: r.update(effect={"effect_allele": "T"}), "effect", "carries pharm_variant, drug and calls instead"),
    (lambda r: r.pop("calls"), "calls", "required"),
    (lambda r: r.update(calls=[]), "calls", "a list"),
    (lambda r: r.update(drug="Fluorouracil"), "drug", "lower-cased"),
])
def test_a_bad_row_fails(tree: Path, change, where: str | None, said: str | None) -> None:
    row = built_row(tree)
    change(row)
    put(tree, row)
    found = [(w, x) for stem, w, x in failing(tree) if stem == STEM]
    if where is None:  # `CC` is one two-base allele in the format's grammar, which the check cannot tell from a slip
        assert not [w for w, _ in found if w.endswith("genotype")]
        return
    assert any(w == where and said in x for w, x in found), found


def test_a_misnamed_file_fails(tree: Path) -> None:
    put(tree, built_row(tree), "dpyd_fluorouracil")
    assert any(f"not {STEM}.yaml" in x for _, _, x in failing(tree))


def test_a_genotype_the_format_refuses_refuses_the_export(tree: Path) -> None:
    """The format's own parse is the last word: a line our check let through is still refused whole."""
    seed = tree / "modules" / MODULE / "seed" / PHARM_TABLE
    seed.write_text(seed.read_text().replace(",C/T,", ",T/C,", 1))
    with pytest.raises(Refused, match="just-dna-format"):
        export_module(tree, MODULE)
