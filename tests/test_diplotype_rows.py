"""Diplotype rows (docs/FORMATS.md): drug_response's real rows, vocabulary and corpus note, with the CYP2C19 panel's own
tables as the spec, copied into a temporary tree and mutated per test. Expected values are read from the copied
fixture at run time."""

from __future__ import annotations

import csv
import io
import shutil
from collections import Counter
from pathlib import Path

import pytest
import yaml

from just_dna_curation.check import FAILING, Kind, check_rows, diplotype_file_stem
from just_dna_curation.export import Refused, export_module, write
from just_dna_curation.seed import PANEL_TABLES, seed_module

REPO = Path(__file__).resolve().parent.parent
MODULE = "drug_response"
PANEL = REPO / "modules" / MODULE / "panels" / "cyp2c19"
ROW = "cyp2c19_17_2_clopidogrel"


@pytest.fixture()
def tree(tmp_path: Path) -> Path:
    m = tmp_path / "modules" / MODULE
    # the panel here has pairs alone: a row read at one place has a table and a test file of its own (test_pharm_rows.py)
    shutil.copytree(REPO / "modules" / MODULE / "rows", m / "rows", ignore=shutil.ignore_patterns("*_rs[0-9]*_*.yaml"))
    shutil.copy(REPO / "modules" / MODULE / "vocab.yaml", m / "vocab.yaml")
    (m / "spec").mkdir()
    for t in (*PANEL_TABLES, "module_spec.yaml"):
        shutil.copy(PANEL / t, m / "spec" / t)
    (tmp_path / "corpus").symlink_to(REPO / "corpus", target_is_directory=True)  # read, never changed here
    seed_module(m)
    for p in sorted((m / "rows").glob("*.yaml")):  # the panel's seed holds each pair and drug: a curated one is kept
        p.write_text(p.read_text().replace("verdict: added", "verdict: kept"))
    return tmp_path


def rows_of(tree: Path) -> dict[str, dict]:
    return {p.stem: yaml.safe_load(p.read_text()) for p in sorted((tree / "modules" / MODULE / "rows").glob("*.yaml"))}


def mutate(tree: Path, change, stem: str = ROW) -> None:
    path = tree / "modules" / MODULE / "rows" / f"{stem}.yaml"
    data = yaml.safe_load(path.read_text())
    change(data)
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True))


def failing(tree: Path) -> list[tuple[str, str, str]]:
    return [(f.path.stem, f.where, f.detail) for f in check_rows(tree, [MODULE]) if f.kind in FAILING]


def table(text: str) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(text)))


def test_the_real_diplotype_rows_pass(tree: Path) -> None:
    assert failing(tree) == []
    seen = {f.path.stem for f in check_rows(tree, [MODULE]) if f.kind is Kind.ROW}
    assert seen == set(rows_of(tree))


def test_added_fails_where_the_seed_holds_the_pair_and_drug(tree: Path) -> None:
    mutate(tree, lambda d: d.update(verdict="added"))
    assert any(w == "verdict" and "holds *17/*2 for clopidogrel" in x for _, w, x in failing(tree))


def test_seed_takes_a_panel_spec_whole_and_nothing_else(tree: Path) -> None:
    seed = tree / "modules" / MODULE / "seed"
    assert sorted(p.name for p in seed.iterdir()) == sorted(PANEL_TABLES)
    for t in PANEL_TABLES:
        assert (seed / t).read_bytes() == (PANEL / t).read_bytes()


def test_seed_refuses_half_a_variant_pair(tmp_path: Path) -> None:
    m = tmp_path / "m"
    (m / "spec").mkdir(parents=True)
    shutil.copy(PANEL / "diplotypes.csv", m / "spec" / "diplotypes.csv")
    (m / "spec" / "variants.csv").write_text("rsid\n")
    with pytest.raises(FileNotFoundError, match="without studies.csv"):
        seed_module(m)
    assert not (m / "seed").exists()


def test_export_replaces_each_curated_pair_and_drug_and_keeps_every_other_seed_line(tree: Path) -> None:
    out = export_module(tree, MODULE)
    assert out.variants is None and out.studies is None
    seed = table((tree / "modules" / MODULE / "seed" / "diplotypes.csv").read_text())
    got = table(out.diplotypes)
    vocab = yaml.safe_load((tree / "modules" / MODULE / "vocab.yaml").read_text())

    def key(d: dict) -> tuple[str, ...]:
        return (d["gene"], *sorted((d["haplotype_a"], d["haplotype_b"])), d["drug"])
    waiting = set(vocab.get("waiting_drugs") or [])  # rows that wait for a later release reach no exported line
    curated = {key({**r["diplotype"], "drug": r["drug"]}): r for r in rows_of(tree).values() if r["drug"] not in waiting}
    release = vocab.get("release_drugs")
    genes = {d["gene"] for d in seed if release is None or d["drug"] in release}
    seed = [d for d in seed if release is None or d["drug"] in release or (not d["drug"] and d["gene"] in genes)]
    kept = [d for d in seed if key(d) not in curated or not d["drug"]]
    assert [d for d in got if key(d) not in curated or not d["drug"]] == kept
    for k, r in curated.items():
        lines = [d for d in got if key(d) == k and d["drug"]]
        assert len(lines) == len(r["contexts"])
        for d, e in zip(lines, r["contexts"]):
            assert d["clinical_context"] == vocab["clinical_contexts"][e["clinical_context"]]["exports"]
            assert d["recommendation_strength"] == ("no_recommendation" if e["recommendation_strength"] == "none"
                                                    else e["recommendation_strength"])
            assert d["phenotype"] == r["phenotype_call"]["phenotype"]
            assert d["conclusion_concise"] == e["phenotype"]
            assert d["conclusion"] == " ".join(e["conclusion"].split())
            assert d["category"] == vocab["groups"][r["group"]]["category"]
    assert len(got) == len(kept) + sum(len(r["contexts"]) for r in curated.values())


def test_export_writes_the_panel_tables_back_and_no_variant_table(tree: Path) -> None:
    out = export_module(tree, MODULE)
    spec = tree / "out"
    write(out, spec, tree / "src")
    assert sorted(p.name for p in spec.iterdir()) == sorted(PANEL_TABLES)
    for t in PANEL_TABLES[1:]:
        assert (spec / t).read_bytes() == (tree / "modules" / MODULE / "seed" / t).read_bytes()
    assert export_module(tree, MODULE).diplotypes == out.diplotypes  # two runs, one result


def test_a_none_strength_exports_as_no_recommendation_and_never_borrows_another_context(tree: Path) -> None:
    r = rows_of(tree)[ROW]
    declined = [e["clinical_context"] for e in r["contexts"] if e["recommendation_strength"] == "none"]
    assert declined  # the fixture's point: *17/*2 has a context the guideline declines
    got = [d for d in table(export_module(tree, MODULE).diplotypes) if d["haplotype_a"] == "*17" and d["drug"]]
    assert {d["clinical_context"]: d["recommendation_strength"] for d in got}["CVI non-ACS non-PCI"] == "no_recommendation"


def test_a_pair_written_out_of_order_fails(tree: Path) -> None:
    def swap(d: dict) -> None:
        d["diplotype"]["haplotype_a"], d["diplotype"]["haplotype_b"] = d["diplotype"]["haplotype_b"], d["diplotype"]["haplotype_a"]
    mutate(tree, swap)
    assert any(w == "diplotype" and "sorted as text" in x for _, w, x in failing(tree))


def test_a_misnamed_file_fails(tree: Path) -> None:
    mutate(tree, lambda d: d.update(drug="prasugrel"))
    assert any(s == ROW and "the file is named" in x for s, _, x in failing(tree))
    assert diplotype_file_stem("CYP2C19", "*17", "*2", "clopidogrel") == ROW


@pytest.mark.parametrize("field,value,where", [
    ("clinical_context", "dentistry", "contexts[0].clinical_context"),
    ("recommendation_strength", "no_recommendation", "contexts[0].recommendation_strength"),
    ("phenotype", "Clopidogrel switched on less than usual today", "contexts[0].phenotype"),
    ("phenotype", "OR 2.1 for events", "contexts[0].phenotype"),
])
def test_a_bad_context_entry_fails(tree: Path, field: str, value: str, where: str) -> None:
    mutate(tree, lambda d: d["contexts"][0].update({field: value}))
    assert any(w == where for _, w, _ in failing(tree))


def test_a_context_written_twice_fails(tree: Path) -> None:
    mutate(tree, lambda d: d["contexts"].append(dict(d["contexts"][0])))
    assert any("written twice" in x for _, _, x in failing(tree))


def test_a_phenotype_outside_the_vocabulary_fails(tree: Path) -> None:
    mutate(tree, lambda d: d["phenotype_call"].update(phenotype="Slow Metabolizer"))
    assert any(w == "phenotype_call.phenotype" for _, w, _ in failing(tree))


def test_an_effect_on_a_diplotype_row_fails(tree: Path) -> None:
    mutate(tree, lambda d: d.update(genotypes=[]))
    assert any(w == "genotypes" for _, w, _ in failing(tree))


def test_a_dropped_row_removes_its_pair_and_drug_from_the_export(tree: Path) -> None:
    mutate(tree, lambda d: d.update(verdict="dropped", verdict_reason="test"))
    got = table(export_module(tree, MODULE).diplotypes)
    assert not [d for d in got if (d["haplotype_a"], d["haplotype_b"], d["drug"]) == ("*17", "*2", "clopidogrel")]
    assert [d for d in got if (d["haplotype_a"], d["haplotype_b"]) == ("*17", "*2") and not d["drug"]]


def test_a_diplotype_row_without_a_seed_diplotypes_table_is_refused(tree: Path) -> None:
    seed = tree / "modules" / MODULE / "seed"
    (seed / "diplotypes.csv").unlink()
    for t in ("variants.csv", "studies.csv"):
        shutil.copy(REPO / "modules" / "coronary" / "seed" / t, seed / t)
    with pytest.raises(Refused, match="no diplotypes.csv"):
        export_module(tree, MODULE)


def test_the_export_command_writes_a_panel_module(tree: Path) -> None:
    from typer.testing import CliRunner
    from just_dna_curation.cli import app
    r = CliRunner().invoke(app, ["export", MODULE, "--root", str(tree), "--out", str(tree / "out")])
    assert r.exit_code == 0, r.output
    assert "diplotypes.csv" in r.output and "variants.csv" not in r.output
    assert (tree / "out" / "diplotypes.csv").read_bytes() == export_module(tree, MODULE).diplotypes.encode()


# ---- release_drugs: a seed of several panels, of which a release writes only the listed drugs' genes

def merged_tree(tree: Path, release: list[str] | None, *, rows_of_release_only: bool = False) -> Path:
    """The fixture's module re-seeded from the CYP2C19 and CYP2C9 panels merged, with `release_drugs` set.

    The module's real rows cover every drug it has released, and a row of a drug outside the list is refused, so a
    test that narrows the list and still wants an export asks for the other drugs' rows to be taken out."""
    m = tree / "modules" / MODULE
    shutil.rmtree(m / "seed")
    for t in PANEL_TABLES:
        parts = [(REPO / "modules" / MODULE / "panels" / g / t).read_bytes() for g in ("cyp2c19", "cyp2c9")]
        (m / "spec" / t).write_bytes(parts[0] + parts[1].split(b"\n", 1)[1])
    seed_module(m)
    vocab = yaml.safe_load((m / "vocab.yaml").read_text())
    vocab.pop("release_drugs", None)
    vocab.pop("waiting_drugs", None)  # the real module's waiting list belongs to its real release list
    if release is not None:
        vocab["release_drugs"] = release
    (m / "vocab.yaml").write_text(yaml.safe_dump(vocab, sort_keys=False, allow_unicode=True))
    if rows_of_release_only:
        assert release is not None
        rows = sorted((m / "rows").glob("*.yaml"))
        gone = [p for p in rows if yaml.safe_load(p.read_text()).get("drug") not in release]
        assert gone and len(gone) < len(rows)  # some rows leave and some stay, or the test below proves nothing
        for p in gone:
            p.unlink()
    return tree


def test_a_release_writes_only_its_drugs_and_their_genes(tree: Path) -> None:
    merged_tree(tree, ["clopidogrel"], rows_of_release_only=True)
    out = export_module(tree, MODULE)
    seed = table((tree / "modules" / MODULE / "seed" / "diplotypes.csv").read_text())
    got = table(out.diplotypes)
    assert {d["drug"] for d in got} == {"clopidogrel", ""}
    assert {d["gene"] for d in got} == {d["gene"] for d in seed if d["drug"] == "clopidogrel"} == {"CYP2C19"}
    left = [d for d in seed if not (d["drug"] == "clopidogrel" or (not d["drug"] and d["gene"] == "CYP2C19"))]
    assert left and sum(n for (g, _), n in out.gaps.items() if g.name == "NOT_RELEASED" and _.startswith("diplotypes.csv")) == len(left)
    for t in PANEL_TABLES[1:]:
        carried = table(out.carried[t].decode())
        whole = table((tree / "modules" / MODULE / "seed" / t).read_text())
        assert carried == [d for d in whole if d["gene"] == "CYP2C19"] and len(carried) < len(whole)


def _set_vocab(tree: Path, **keys) -> dict:
    path = tree / "modules" / MODULE / "vocab.yaml"
    vocab = yaml.safe_load(path.read_text())
    vocab.update(keys)
    path.write_text(yaml.safe_dump(vocab, sort_keys=False, allow_unicode=True))
    return vocab


def test_a_row_of_a_waiting_drug_is_checked_and_left_out_of_the_export_aloud(tree: Path) -> None:
    """The real module: its rows of drugs that wait for a later release pass the check and reach no exported line."""
    vocab = yaml.safe_load((tree / "modules" / MODULE / "vocab.yaml").read_text())
    waiting = set(vocab["waiting_drugs"])
    rows = [r for r in rows_of(tree).values() if r.get("verdict") != "dropped"]
    held = [r for r in rows if r["drug"] in waiting]
    assert held and len(held) < len(rows) and not waiting & set(vocab["release_drugs"])
    assert not [x for x in failing(tree) if x[1] == "drug"]
    out = export_module(tree, MODULE)
    assert not {d["drug"] for d in table(out.diplotypes)} & waiting
    said = Counter()
    for (g, drug), n in out.gaps.items():
        if g.name == "WAITING":
            said[drug] += n
    assert said == Counter(r["drug"] for r in held)


def test_a_waiting_drug_taken_off_the_list_fails_and_is_refused_again(tree: Path) -> None:
    vocab = yaml.safe_load((tree / "modules" / MODULE / "vocab.yaml").read_text())
    gone, *stay = vocab["waiting_drugs"]
    _set_vocab(tree, waiting_drugs=stay)
    assert any(w == "drug" and gone in x for _, w, x in failing(tree))
    with pytest.raises(Refused):
        export_module(tree, MODULE)


def test_a_drug_cannot_be_released_and_waiting_at_once(tree: Path) -> None:
    vocab = yaml.safe_load((tree / "modules" / MODULE / "vocab.yaml").read_text())
    _set_vocab(tree, waiting_drugs=[*vocab["waiting_drugs"], vocab["release_drugs"][0]])
    assert any("waiting_drugs" in w and "release_drugs too" in x for _, w, x in failing(tree))


def test_without_a_release_list_every_seed_line_is_written(tree: Path) -> None:
    merged_tree(tree, None)
    out = export_module(tree, MODULE)
    for t in PANEL_TABLES[1:]:
        assert out.carried[t] == (tree / "modules" / MODULE / "seed" / t).read_bytes()
    seed_genes = {d["gene"] for d in table((tree / "modules" / MODULE / "seed" / "diplotypes.csv").read_text(newline=""))}
    written = {d["gene"] for d in table(out.diplotypes)}
    row_genes = {r["diplotype"]["gene"] for r in (yaml.safe_load(p.read_text()) for p in (tree / "modules" / MODULE / "rows").glob("*.yaml"))
                 if isinstance(r.get("diplotype"), dict) and r.get("verdict") != "dropped"}
    assert {"CYP2C19", "CYP2C9"} <= seed_genes and written == seed_genes | row_genes  # the seed's genes and the rows' own


def test_a_row_for_a_drug_outside_the_release_fails_and_is_refused(tree: Path) -> None:
    merged_tree(tree, ["warfarin"])
    assert any(w == "drug" and "release_drugs" in x for _, w, x in failing(tree))
    with pytest.raises(Refused):
        export_module(tree, MODULE)


# ---- the reader's words for a line that names no drug, written once per phenotype in vocab.yaml

LAY = {"headline": "Clopidogrel: no tested change", "conclusion": "This result names the two versions of CYP2C19 you "
       "carry. The test reads five places in the gene, so it cannot rule out a change it does not look for.",
       "cites": ["pmid-35034351#q11"]}


def with_phenotype_text(tree: Path, which: list[str] | None = None) -> dict:
    """The module's vocabulary with the reader's words on each phenotype named (every one by default)."""
    p = tree / "modules" / MODULE / "vocab.yaml"
    v = yaml.safe_load(p.read_text())
    for name, entry in v["phenotypes"].items():  # start from none written, so a caller names exactly what it wants
        v["phenotypes"][name] = {k: x for k, x in entry.items() if k not in LAY}
    for name in which if which is not None else list(v["phenotypes"]):
        v["phenotypes"][name] = {**v["phenotypes"][name], **LAY}
    p.write_text(yaml.safe_dump(v, sort_keys=False, allow_unicode=True))
    return v


def test_a_drug_less_line_takes_the_readers_words_and_keeps_the_panels(tree: Path) -> None:
    with_phenotype_text(tree)
    out = export_module(tree, MODULE)
    seed = {(d["gene"], d["haplotype_a"], d["haplotype_b"]): d
            for d in table((tree / "modules" / MODULE / "seed" / "diplotypes.csv").read_text()) if not d["drug"]}
    assert seed
    got = [d for d in table(out.diplotypes) if not d["drug"]]
    assert got
    for d in got:
        panel = seed[(d["gene"], d["haplotype_a"], d["haplotype_b"])]
        assert d["conclusion"] == panel["conclusion"]  # the panel's own text, untouched
        assert d["conclusion_lay"] == " ".join(LAY["conclusion"].split())
        assert d["conclusion_concise"] == LAY["headline"]
    assert sum(n for (g, _), n in out.gaps.items() if g.name == "PHENOTYPE_TEXT") == len(got)
    for d in table(out.diplotypes):  # a line that names a drug keeps the row's own words
        if d["drug"]:
            assert d["conclusion_lay"] != " ".join(LAY["conclusion"].split())


def test_a_phenotype_without_the_words_is_refused_rather_than_half_written(tree: Path) -> None:
    v = yaml.safe_load((tree / "modules" / MODULE / "vocab.yaml").read_text())
    short = [n for n in v["phenotypes"]][:1]
    with_phenotype_text(tree, short)  # one phenotype written, the rest left bare
    seen = {d["phenotype"] for d in table((tree / "modules" / MODULE / "seed" / "diplotypes.csv").read_text()) if not d["drug"]}
    if seen - set(short):
        with pytest.raises(Refused, match="writes no conclusion for the reader"):
            export_module(tree, MODULE)


def test_without_the_words_nothing_changes(tree: Path) -> None:
    before = export_module(tree, MODULE).diplotypes
    assert "conclusion_lay" in before.splitlines()[0]
    assert all(not d["conclusion_lay"] for d in table(before) if not d["drug"])


@pytest.mark.parametrize("change,where", [
    ({"headline": "Clopidogrel: no tested change was found in this gene"}, "headline"),
    ({"headline": "OR 1.0 for this pair"}, "headline"),
    ({"cites": []}, "cites"),
    ({"conclusion": ""}, ""),
    # Markdown a reader meets as the characters themselves: 84 conclusions across three modules shipped this and
    # the report printed the asterisks (2026-12-23).
    ({"conclusion": "Your pair is usual. **The study's result cannot be lined up with your letters here.**"},
     "conclusion"),
    ({"headline": "Clopidogrel: `CYP2C19` works as usual"}, "headline"),
])
def test_bad_readers_words_fail_the_check(tree: Path, change: dict, where: str) -> None:
    p = tree / "modules" / MODULE / "vocab.yaml"
    with_phenotype_text(tree)
    v = yaml.safe_load(p.read_text())
    name = next(iter(v["phenotypes"]))
    v["phenotypes"][name] = {**v["phenotypes"][name], **change}
    p.write_text(yaml.safe_dump(v, sort_keys=False, allow_unicode=True))
    bad = [(w, d) for _, w, d in failing(tree) if w.startswith(f"phenotypes.{name}")]
    assert bad and all(w.endswith(where) for w, _ in bad)


def test_an_unresolvable_cite_on_the_readers_words_fails(tree: Path) -> None:
    p = tree / "modules" / MODULE / "vocab.yaml"
    with_phenotype_text(tree)
    v = yaml.safe_load(p.read_text())
    name = next(iter(v["phenotypes"]))
    v["phenotypes"][name] = {**v["phenotypes"][name], "cites": ["pmid-35034351#q999"]}
    p.write_text(yaml.safe_dump(v, sort_keys=False, allow_unicode=True))
    assert any(w == f"phenotypes.{name}.cites" for _, w, _ in failing(tree))


def test_a_panel_addition_is_appended_to_the_carried_table(tree: Path) -> None:
    from just_dna_curation.export import ADDITIONS
    m = tree / "modules" / MODULE
    seed = table((m / "seed" / "haplotypes.csv").read_text())
    added = {**seed[0], "haplotype_name": "*99"}
    (m / ADDITIONS).mkdir()
    with (m / ADDITIONS / "haplotypes.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(seed[0]))
        w.writeheader()
        w.writerow(added)
    (m / ADDITIONS / "SOURCES.md").write_text("- `*99`: CPIC's own definition.\n", encoding="utf-8")
    out = export_module(tree, MODULE)
    got = table(out.carried["haplotypes.csv"].decode())
    assert got[:len(seed)] == seed and got[len(seed):] == [added]  # the panel's lines first, ours after
    assert any(g.name == "PANEL_ADDITION" for (g, _) in out.gaps)


def test_an_addition_that_restates_a_panel_line_is_refused(tree: Path) -> None:
    from just_dna_curation.export import ADDITIONS
    m = tree / "modules" / MODULE
    seed = table((m / "seed" / "haplotypes.csv").read_text())
    (m / ADDITIONS).mkdir()
    with (m / ADDITIONS / "haplotypes.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(seed[0]))
        w.writeheader()
        w.writerow({**seed[0], "allele": "T"})  # same key, different claim
    (m / ADDITIONS / "SOURCES.md").write_text(f"- `{seed[0]['haplotype_name']}`: CPIC.\n", encoding="utf-8")
    with pytest.raises(Refused, match="never restates or overrides"):
        export_module(tree, MODULE)


def fills_file(tree: Path, rows: list[dict[str, str]], cols: list[str]) -> None:
    from just_dna_curation.export import ADDITIONS
    d = tree / "modules" / MODULE / ADDITIONS / "fills"
    d.mkdir(parents=True, exist_ok=True)
    with (d / "haplotypes.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


KEY = ["haplotype_name", "gene", "rsid", "chrom", "start"]


def test_a_fill_writes_only_where_the_panel_left_the_cell_empty(tree: Path) -> None:
    m = tree / "modules" / MODULE
    seed = table((m / "seed" / "haplotypes.csv").read_text())
    assert all(not r["ref"] for r in seed)  # the fixture's point: the panel states no reference base here
    want = {(r["haplotype_name"], r["rsid"]): "A" for r in seed}
    fills_file(tree, [{**{k: r[k] for k in KEY}, "ref": want[(r["haplotype_name"], r["rsid"])]} for r in seed],
               [*KEY, "ref"])
    out = export_module(tree, MODULE)
    got = table(out.carried["haplotypes.csv"].decode())
    assert [r["ref"] for r in got] == [want[(r["haplotype_name"], r["rsid"])] for r in got]
    assert [{k: v for k, v in r.items() if k != "ref"} for r in got] == \
           [{k: v for k, v in r.items() if k != "ref"} for r in seed]  # nothing else moved
    assert sum(n for (g, _), n in out.gaps.items() if g.name == "PANEL_FILL") == len(seed)


def test_a_fill_over_a_cell_the_panel_wrote_is_refused(tree: Path) -> None:
    m = tree / "modules" / MODULE
    seed = table((m / "seed" / "haplotypes.csv").read_text())
    with (m / "seed" / "haplotypes.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(seed[0]))
        w.writeheader()
        w.writerows([{**seed[0], "ref": "G"}, *seed[1:]])  # the panel states this one
    fills_file(tree, [{**{k: seed[0][k] for k in KEY}, "ref": "A"}], [*KEY, "ref"])
    with pytest.raises(Refused, match="already has ref"):
        export_module(tree, MODULE)


def test_an_empty_cell_in_a_fills_file_fills_nothing_and_collides_with_nothing(tree: Path) -> None:
    """One file fills `ref` on every line of a two-gene panel and another column only where that column is empty
    (statin_response: `requires_callable` is stated on CYP2C9's lines and empty on SLCO1B1's). An empty cell is
    not a fill, so the line the panel already wrote is left alone instead of refused."""
    m = tree / "modules" / MODULE
    seed = table((m / "seed" / "haplotypes.csv").read_text())
    with (m / "seed" / "haplotypes.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(seed[0]))
        w.writeheader()
        w.writerows([{**seed[0], "requires_callable": "True"}, *seed[1:]])  # the panel states this one
    seed = table((m / "seed" / "haplotypes.csv").read_text())
    fills_file(tree, [{**{k: r[k] for k in KEY}, "ref": "A",
                       "requires_callable": "" if i == 0 else "False"} for i, r in enumerate(seed)],
               [*KEY, "ref", "requires_callable"])
    got = table(export_module(tree, MODULE).carried["haplotypes.csv"].decode())
    assert [r["requires_callable"] for r in got] == ["True", *["False"] * (len(seed) - 1)]
    assert all(r["ref"] == "A" for r in got)


def test_a_fill_that_matches_no_line_is_refused(tree: Path) -> None:
    seed = table((tree / "modules" / MODULE / "seed" / "haplotypes.csv").read_text())
    fills_file(tree, [{**{k: seed[0][k] for k in KEY}, "haplotype_name": "*404", "ref": "A"}], [*KEY, "ref"])
    with pytest.raises(Refused, match="fills no line"):
        export_module(tree, MODULE)


def test_a_fill_of_a_gene_the_release_leaves_out_is_skipped_and_counted(tree: Path) -> None:
    """Medicines 0.3.2: CYP2D6's medicines moved to the waiting list, the gene left the tables, and its ten checked
    reference letters in the fills file then refused the whole export with "fills no line"."""
    merged_tree(tree, ["clopidogrel"], rows_of_release_only=True)
    m = tree / "modules" / MODULE
    from just_dna_curation.export import ADDITIONS
    shutil.rmtree(m / ADDITIONS, ignore_errors=True)
    seed = [r for r in table((m / "seed" / "haplotypes.csv").read_text()) if not r["ref"]]
    kept, left = [r for r in seed if r["gene"] == "CYP2C19"], [r for r in seed if r["gene"] != "CYP2C19"]
    assert kept and left  # a fill of each kind, or the test proves nothing
    fills_file(tree, [{**{k: r[k] for k in KEY}, "ref": "A"} for r in seed], [*KEY, "ref"])
    out = export_module(tree, MODULE)
    got = table(out.carried["haplotypes.csv"].decode())
    assert {r["gene"] for r in got} == {"CYP2C19"}
    assert sum(n for (g, _), n in out.gaps.items() if g.name == "PANEL_FILL") == len(kept)
    assert sum(n for (g, _), n in out.gaps.items() if g.name == "FILL_NOT_RELEASED") == len(left)
    # a fill of a gene the release keeps that meets no line is still a mistake
    fills_file(tree, [{**{k: kept[0][k] for k in KEY}, "haplotype_name": "*404", "ref": "A"}], [*KEY, "ref"])
    with pytest.raises(Refused, match="fills no line"):
        export_module(tree, MODULE)


def test_a_fill_naming_only_key_columns_fills_nothing_and_is_refused(tree: Path) -> None:
    seed = table((tree / "modules" / MODULE / "seed" / "haplotypes.csv").read_text())
    fills_file(tree, [{k: seed[0][k] for k in KEY}], KEY)
    with pytest.raises(Refused, match="fills nothing"):
        export_module(tree, MODULE)


def _second_gene(tree: Path) -> int:
    """A second gene in the seed's table, sharing the first one's phenotype labels: one drug-less line of the panel
    copied under another gene's name, as statin_response's SLCO1B1 and CYP2C9 share `Indeterminate`."""
    p = tree / "modules" / MODULE / "seed" / "diplotypes.csv"
    lines = table(p.read_text())
    extra = [{**d, "gene": "OTHERGENE"} for d in lines if not d["drug"]][:1]
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=list(lines[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(lines + extra)
    p.write_text(out.getvalue())
    hp = tree / "modules" / MODULE / "seed" / "haplotypes.csv"  # and its alleles defined, or the panel check refuses
    hap = table(hp.read_text())
    names = {extra[0]["haplotype_a"], extra[0]["haplotype_b"]}
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=list(hap[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(hap + [{**h, "gene": "OTHERGENE"} for h in hap if h["haplotype_name"] in names])
    hp.write_text(out.getvalue())
    return len(extra)


def _name_the_gene(tree: Path, v: dict) -> None:
    v.pop("release_drugs", None)  # a release list keeps only the genes its drugs use; here every seed line is written
    v.pop("waiting_drugs", None)  # and a waiting list stands only beside a release list
    for entry in v["phenotypes"].values():
        if "conclusion" in entry:
            entry["conclusion"] = "Your two CYP2C19 copies. " + entry["conclusion"]
    (tree / "modules" / MODULE / "vocab.yaml").write_text(yaml.safe_dump(v, sort_keys=False, allow_unicode=True))


def test_readers_words_naming_another_gene_of_the_table_are_refused(tree: Path) -> None:
    assert _second_gene(tree) == 1
    _name_the_gene(tree, with_phenotype_text(tree))
    with pytest.raises(Refused, match="on a OTHERGENE line names CYP2C19"):
        export_module(tree, MODULE)


def test_a_gene_takes_its_own_words_where_the_phenotype_gives_them(tree: Path) -> None:
    _second_gene(tree)
    v = with_phenotype_text(tree)
    for entry in v["phenotypes"].values():
        if "conclusion" in entry:
            entry["genes"] = {"OTHERGENE": {"headline": "The other gene's words", "conclusion": "Written for the other gene.",
                                            "cites": LAY["cites"]}}
    _name_the_gene(tree, v)
    got = table(export_module(tree, MODULE).diplotypes)
    other = [d for d in got if d["gene"] == "OTHERGENE"]
    assert other and all(d["conclusion_lay"] == "Written for the other gene." and
                         d["conclusion_concise"] == "The other gene's words" for d in other)
    first = [d for d in got if d["gene"] != "OTHERGENE" and not d["drug"]]
    assert first and all(d["conclusion_lay"].startswith("Your two CYP2C19 copies.") for d in first)


def test_star_alleles_in_the_readers_words_are_not_read_as_markdown(tree: Path) -> None:
    """The reason the Markdown check looks only for paired markers.

    A star allele is written `*25`, and a pair is `*1/*3` — two asterisks with text between them, which any
    italic pattern reads as emphasis around `1/`. A check that flagged a lone asterisk would refuse every
    pharmacogenomic row in this repository, which is most of what the panel modules are."""
    p = tree / "modules" / MODULE / "vocab.yaml"
    with_phenotype_text(tree)
    v = yaml.safe_load(p.read_text())
    name = next(iter(v["phenotypes"]))
    v["phenotypes"][name] = {
        **v["phenotypes"][name],
        "conclusion": "Your pair is *1/*3. One copy of *2 and one of *17 would read differently, and *25 is rare.",
    }
    p.write_text(yaml.safe_dump(v, sort_keys=False, allow_unicode=True))
    assert not [w for _, w, _ in failing(tree) if w == f"phenotypes.{name}.conclusion"]


def test_markdown_in_a_rows_readers_words_is_refused(tree: Path) -> None:
    """The export's own guard: text a row writes into a reader column, which the vocabulary check never reads."""
    mutate(tree, lambda d: d["contexts"][0].update(phenotype="**Clopidogrel switched on less than usual**"))
    with pytest.raises(Refused, match=r"diplotypes.csv conclusion_concise: 1 line\(s\) carry Markdown"):
        export_module(tree, MODULE)


@pytest.mark.parametrize("text,marked", [
    ("**bold**", True), ("a `code` word", True), ("see [the paper](https://x.org)", True), ("_a_ and __b__", True),
    ("an *emphasised* word", True), ("2 × 3 = 6, and *1/*2 is a pair", False), ("plain words, 1.2× odds", False),
])
def test_what_counts_as_markdown(text: str, marked: bool) -> None:
    from just_dna_curation.export import markdown_in_reader_text
    got = markdown_in_reader_text(f"rsid,conclusion\nrs1,\"{text}\"\n", "variants.csv")
    assert bool(got) is marked, got
