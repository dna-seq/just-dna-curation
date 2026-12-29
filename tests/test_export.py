"""`curate export` on the repository's real data: coronary's rows, vocabulary, seed and the corpus notes they cite
(and the other modules' seeds, which also_in reads), copied into a temporary tree and mutated per test. Expected
values are computed from the copied fixture at run time, never typed in."""

from __future__ import annotations

import csv
import io
import math
import shutil
from collections import Counter
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from weighted import weighted
from just_dna_curation.cli import app
from just_dna_curation.export import CURATOR, OWN_COLUMNS, Gap, InputMissing, Refused, export_module, rsid_key, unit_without_cites

REPO = Path(__file__).resolve().parent.parent
MODULE = "coronary"
FDB = "rs5742904"  # APOB R3527Q: carrier OR 7.0, capped scale
APOC3 = "rs76353203"  # APOC3 R19X: carrier OR 0.6, also in lipidmetabolism's seed


@pytest.fixture()
def tree(tmp_path: Path) -> Path:
    for d in sorted((REPO / "modules").iterdir()):
        if (d / "seed").is_dir():
            shutil.copytree(d / "seed", tmp_path / "modules" / d.name / "seed")
    m = tmp_path / "modules" / MODULE
    shutil.copytree(REPO / "modules" / MODULE / "rows", m / "rows")
    shutil.copy(REPO / "modules" / MODULE / "vocab.yaml", m / "vocab.yaml")
    (m / "spec").mkdir()
    shutil.copy(REPO / "modules" / MODULE / "spec" / "module_spec.yaml", m / "spec" / "module_spec.yaml")
    for path in (m / "rows").glob("*.yaml"):
        # the marks a curator has put on real results add columns the seed lacks; the tests of those columns write their
        # own (test_actionability), and every other test compares lines with the seed's
        row = yaml.safe_load(path.read_text())
        if [g.pop(k) for g in row.get("genotypes") or [] for k in OWN_COLUMNS if k in g]:
            path.write_text(yaml.safe_dump(row, sort_keys=False, allow_unicode=True))
    shutil.copytree(REPO / "corpus", tmp_path / "corpus")
    return tmp_path


def folder(tree: Path) -> Path:
    return tree / "modules" / MODULE


def read_yaml(path: Path) -> dict:
    return yaml.safe_load(path.read_text())


def write_yaml(path: Path, data: dict) -> None:
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True))


def mutate(tree: Path, change, rsid: str = FDB) -> None:
    path = folder(tree) / "rows" / f"{rsid}.yaml"
    data = read_yaml(path)
    change(data)
    write_yaml(path, data)


def mutate_vocab(tree: Path, change) -> None:
    path = folder(tree) / "vocab.yaml"
    data = read_yaml(path)
    change(data)
    write_yaml(path, data)


def table(text: str) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(text, newline="")))


def seed(tree: Path, name: str = "variants.csv") -> list[dict[str, str]]:
    return table((folder(tree) / "seed" / name).read_text(newline=""))


def lines_of(rows: list[dict[str, str]], rsid: str) -> dict[str, dict[str, str]]:
    return {r["genotype"]: r for r in rows if r["rsid"] == rsid}


def run(tree: Path, out: Path):
    return CliRunner().invoke(app, ["export", MODULE, "--root", str(tree), "--out", str(out)])


# ---------------------------------------------------------------------------------------------------------------
# Round trips and order

def test_no_rows_gives_the_seed_back_byte_for_byte(tree: Path) -> None:
    shutil.rmtree(folder(tree) / "rows")
    result = export_module(tree, MODULE)
    assert result.variants.encode() == (folder(tree) / "seed" / "variants.csv").read_bytes()
    assert result.studies.encode() == (folder(tree) / "seed" / "studies.csv").read_bytes()


def test_two_runs_write_the_same_bytes(tree: Path, tmp_path: Path) -> None:
    a, b = tmp_path / "a", tmp_path / "b"
    assert run(tree, a).exit_code == 0 and run(tree, b).exit_code == 0
    for name in ("variants.csv", "studies.csv"):
        assert (a / name).read_bytes() == (b / name).read_bytes()


def test_rows_replace_their_rsid_in_place_and_leave_every_other_seed_line(tree: Path) -> None:
    weighted(tree)  # weight computation is tested on coronary as it weighed before desk #121
    mutate_vocab(tree, lambda v: (v.update(seed_text_fixes=[]), v.pop("seed_values", None), v.pop("study_ancestry", None)))  # kept seed lines compared with the seed: its own fixes, seed_values and study_ancestry off
    result = export_module(tree, MODULE)
    curated = {p.stem for p in (folder(tree) / "rows").glob("*.yaml")}
    out, before = table(result.variants), seed(tree)
    assert [r for r in out if r["rsid"] and r["rsid"] not in curated] == [r for r in before if r["rsid"] and r["rsid"] not in curated]
    # each curated rsid's block stands where its seed block stood
    first = lambda rows, r: next(i for i, x in enumerate(rows) if x["rsid"] == r)  # noqa: E731
    # a dropped row takes its seed lines out, so every later block moves up by them: compare without those lines
    dropped = {p.stem for p in (folder(tree) / "rows").glob("*.yaml") if read_yaml(p)["verdict"] == "dropped"}
    stood = [x for x in before if x["rsid"] not in dropped]
    kept_in_seed = [r for r in curated - dropped if any(x["rsid"] == r for x in before)]
    assert kept_in_seed
    placed = [x for x in out if x["rsid"]]  # a row named by position has no seed block to stand in
    for r in kept_in_seed:
        before_it = lambda rows: {x["rsid"] for x in rows[:first(rows, r)]} - curated  # noqa: E731
        assert before_it(placed) == before_it(stood)
    for r in curated & {x["rsid"] for x in out}:
        genotypes = [x["genotype"] for x in out if x["rsid"] == r]
        assert genotypes == sorted(genotypes)
    s_out, s_before = table(result.studies), seed(tree, "studies.csv")
    kept, stood = ([r for r in rows if r["rsid"] and r["rsid"] not in curated] for rows in (s_out, s_before))
    # the vocabulary's study_units stay on, since headlines per copy rest on them: a unit may fill an empty cell, only that
    assert len(kept) == len(stood) and all(not b["effect_unit"] or a["effect_unit"] == b["effect_unit"] for a, b in zip(kept, stood))
    assert [{**r, "effect_unit": ""} for r in kept] == [{**r, "effect_unit": ""} for r in stood]


# ---------------------------------------------------------------------------------------------------------------
# Weights

def test_computed_weights_follow_the_vocabulary_and_match_the_seed(tree: Path) -> None:
    weighted(tree)  # weight computation is tested on coronary as it weighed before desk #121
    row = read_yaml(folder(tree) / "rows" / f"{FDB}.yaml")
    scale = read_yaml(folder(tree) / "vocab.yaml")["weight_scales"][row["effect"]["weight_scale"]]
    lo, hi = scale["cap"]
    w = -math.log(row["effect"]["effect_size"])
    allele = row["effect"]["effect_allele"]
    out = lines_of(table(export_module(tree, MODULE).variants), FDB)
    for g in row["genotypes"]:
        want = round(min(max(g["genotype"].split("/").count(allele) * w, lo), hi), scale["rounding"])
        assert float(out[g["genotype"]]["weight"]) == want
    assert float(out["C/T"]["weight"]) == round(-math.log(7.0), 3) == -1.946
    assert float(out["T/T"]["weight"]) == lo == -3  # 2 * -1.946 capped
    seeded = lines_of(seed(tree), FDB)
    assert {g: float(r["weight"]) for g, r in out.items()} == {g: float(r["weight"]) for g, r in seeded.items()}


def test_a_changed_effect_is_reported_against_the_seed(tree: Path) -> None:
    weighted(tree)  # weight computation is tested on coronary as it weighed before desk #121
    before = {(c.rsid, c.genotype, c.seed, c.new) for c in export_module(tree, MODULE).changes}  # the real rows' own
    mutate(tree, lambda d: d["effect"].update(effect_size=1.5))
    result = export_module(tree, MODULE)
    seeded = lines_of(seed(tree), FDB)
    want = {("C/T", seeded["C/T"]["weight"], "-0.405"), ("T/T", seeded["T/T"]["weight"], "-0.811")}
    assert {(c.genotype, c.seed, c.new) for c in result.changes if c.rsid == FDB} == want
    assert {(c.rsid, c.genotype, c.seed, c.new) for c in result.changes if c.rsid != FDB} == before


def test_neg_beta_and_beta_over(tree: Path) -> None:
    def to_beta(d: dict) -> None:
        d["effect"].update(effect_size=0.2, effect_measure="beta", effect_unit="SD per allele", weight_scale="beta_scale")
    mutate(tree, to_beta)
    for compute, per in (("neg_beta", -0.2), ({"beta_over": 6.9}, 0.2 / 6.9)):
        mutate_vocab(tree, lambda v: v["weight_scales"].update(beta_scale={
            "formula": "test", "compute": compute, "rounding": 3, "groups": ["rare_functional"]}))
        out = lines_of(table(export_module(tree, MODULE).variants), FDB)
        assert [float(out[g]["weight"]) for g in ("C/C", "C/T", "T/T")] == [0, round(per, 3), round(2 * per, 3)]


def test_a_measure_the_compute_does_not_read_is_refused(tree: Path) -> None:
    weighted(tree)  # weight computation is tested on coronary as it weighed before desk #121
    mutate(tree, lambda d: d["effect"].update(effect_measure="beta", effect_unit="SD per allele"))
    with pytest.raises(Refused, match="neg_log_or reads an OR or HR"):
        export_module(tree, MODULE)


def drop_effect(row: dict) -> None:
    """The row without its effect, and without the figure its headlines printed from it: a headline may not print a
    size the row does not hold."""
    row.pop("effect")
    for g in row["genotypes"]:
        g["phenotype"] = "Coronary disease"


def test_legacy_rows_keep_their_written_weights(tree: Path) -> None:
    weighted(tree)  # weight computation is tested on coronary as it weighed before desk #121
    weights = [-0.7, 0.0, 0.35]

    def to_legacy(d: dict) -> None:
        d["group"] = "legacy"
        drop_effect(d)
        for g, w in zip(d["genotypes"], weights):
            g["weight"] = w
    mutate(tree, to_legacy)
    out = lines_of(table(export_module(tree, MODULE).variants), FDB)
    row = read_yaml(folder(tree) / "rows" / f"{FDB}.yaml")
    assert {g["genotype"]: float(g["weight"]) for g in row["genotypes"]} == {g: float(r["weight"]) for g, r in out.items()}
    groups = read_yaml(folder(tree) / "vocab.yaml")["groups"]
    assert {r["method"] for r in out.values()} == {groups["legacy"]["method"]}
    assert {r["effect_size"] for r in out.values()} == {""}


def test_a_scale_with_a_formula_and_no_compute_refuses_the_module(tree: Path, tmp_path: Path) -> None:
    mutate_vocab(tree, lambda v: v["weight_scales"]["log_odds"].pop("compute"))
    result = run(tree, tmp_path / "out")
    assert result.exit_code == 1 and "log_odds" in result.output
    assert not (tmp_path / "out").exists()


# ---------------------------------------------------------------------------------------------------------------
# Verdicts and new rows

def test_a_dropped_row_removes_its_rsid_and_its_studies(tree: Path) -> None:
    weighted(tree)  # weight computation is tested on coronary as it weighed before desk #121
    mutate_vocab(tree, lambda v: (v.update(seed_text_fixes=[]), v.pop("seed_values", None), v.pop("study_ancestry", None)))  # kept seed lines compared with the seed: its own fixes, seed_values and study_ancestry off
    mutate(tree, lambda d: d.update(verdict="dropped", verdict_reason="an LD proxy of a kept lead"))
    result = export_module(tree, MODULE)
    assert FDB not in {r["rsid"] for r in table(result.variants)}
    assert FDB not in {r["rsid"] for r in table(result.studies)}
    assert [r for r in table(result.variants)] == [r for r in table(export_module(tree, MODULE).variants)]
    curated = {p.stem for p in (folder(tree) / "rows").glob("*.yaml")}  # every curated rsid, read at run time
    others = [r for r in seed(tree) if r["rsid"] not in curated]
    assert [r for r in table(result.variants) if r["rsid"] and r["rsid"] not in curated] == others


def test_a_row_not_in_the_seed_is_added_after_the_seed(tree: Path) -> None:
    seeded = {r["rsid"] for r in seed(tree)}
    # an added row stands after the seed's lines in rs-number order, so the last place is the largest number's
    held = seeded | {p.stem for p in (folder(tree) / "rows").glob("rs*.yaml")}
    new = f"rs{max(int(r[2:]) for r in held if r[2:].isdigit()) + 1}"
    data = read_yaml(folder(tree) / "rows" / f"{FDB}.yaml")
    data["rsid"] = new
    write_yaml(folder(tree) / "rows" / f"{new}.yaml", data)
    out = table(export_module(tree, MODULE).variants)
    tail = out[len(out) - len(data["genotypes"]):]
    assert {r["rsid"] for r in tail} == {new}
    assert all(r["chrom"] == r["start"] == "" for r in tail)
    assert new in {r["rsid"] for r in table(export_module(tree, MODULE).studies)}
    assert rsid_key(new)[0] == int(new[2:])


# ---------------------------------------------------------------------------------------------------------------
# Cells

def test_variant_cells_come_from_the_row_vocab_and_the_seed_conventions(tree: Path) -> None:
    row = read_yaml(folder(tree) / "rows" / f"{APOC3}.yaml")
    vocab = read_yaml(folder(tree) / "vocab.yaml")
    before = seed(tree)
    priority = {r["priority"] for r in before if r["flags"].split("|")[0] == f"tier:{row['tier']['value']}"}
    anchor = next(s for s in row["studies"] if s["role"] == "anchor")
    out = lines_of(table(export_module(tree, MODULE).variants), APOC3)
    assert set(out) == {g["genotype"] for g in row["genotypes"]}
    for g in row["genotypes"]:
        r = out[g["genotype"]]
        assert r["state"] == r["direction"] == g["state"]
        assert r["conclusion"] == " ".join(g["conclusion"].split()) and r["phenotype"] == g["phenotype"]
        assert (r["priority"],) == tuple(priority)
        assert r["method"] == vocab["groups"][row["group"]]["method"]
        assert r["trait_efo_id"] == vocab["trait_efo_id"] and r["curator"] == CURATOR
        assert r["stat_significance"] == anchor["stat_significance"]
        assert r["effect_allele"] == row["effect"]["effect_allele"]
        if "effect unknown" in g["phenotype"]:  # no study measured this genotype: its line carries no figure
            assert r["effect_size"] == ""
        else:
            assert float(r["effect_size"]) == row["effect"]["effect_size"]
        # lipidmetabolism's seed holds the rsid, so the flag says so
        assert r["flags"].split("|") == [f"tier:{row['tier']['value']}", "also_in:lipidmetabolism"]


def test_also_in_follows_the_other_module_dropping_the_rsid(tree: Path) -> None:
    lipid = tree / "modules" / "lipidmetabolism" / "rows"
    lipid.mkdir(parents=True)
    data = read_yaml(folder(tree) / "rows" / f"{APOC3}.yaml")
    data.update(verdict="dropped", verdict_reason="test")
    write_yaml(lipid / f"{APOC3}.yaml", data)
    out = lines_of(table(export_module(tree, MODULE).variants), APOC3)
    assert all("also_in" not in r["flags"] for r in out.values())


def test_study_cells_carry_the_note_and_its_quote(tree: Path) -> None:
    from just_dna_curation.check import load_note

    row = read_yaml(folder(tree) / "rows" / f"{FDB}.yaml")
    result = export_module(tree, MODULE)
    studies = [r for r in table(result.studies) if r["rsid"] == FDB]
    assert len(studies) == len(row["studies"])
    # the export sorts a row's studies by pmid, not in the row's order, and one article may give a row two study
    # lines (two quotes of it), so a line is found by its article and its quote together
    by_key = {(r["pmid"], r["provenance_quote"]): r for r in studies}
    assert len(by_key) == len(studies)
    for s in row["studies"]:
        note = load_note(tree / "corpus" / f"{s['note']}.md")
        r = by_key[s["note"].removeprefix("pmid-"), note.quotes[s["quote"]].text]
        assert r["pmid"] == s["note"].removeprefix("pmid-")
        assert r["ancestry"].split(";") == s["ancestry"]
        # a study whose article states no number of people leaves the cell empty, never a zero
        assert r["sample_size"] == ("" if s.get("sample_size") is None else str(s["sample_size"]))
        assert r["curator"] == s["curator"]
    assert result.by_reason()[0][0] is Gap.STUDY_CI  # the interval has no column: reported, not dropped silently


def test_a_tier_the_seed_never_prioritised_is_reported_and_left_empty(tree: Path) -> None:
    mutate_vocab(tree, lambda v: v["tiers"].append({"name": "E", "holds": "test"}))
    mutate(tree, lambda d: d.update(verdict="re-tiered", verdict_reason="test", previous_tier="S",
                                    tier={"value": "E", "cites": d["tier"]["cites"]}))
    result = export_module(tree, MODULE)
    assert {r["priority"] for r in lines_of(table(result.variants), FDB).values()} == {""}
    assert any(reason is Gap.NO_PRIORITY and "tier E" in " ".join(d) for reason, _, d in result.by_reason())


# ---------------------------------------------------------------------------------------------------------------
# Refusals

def test_a_row_failing_its_check_refuses_the_export(tree: Path, tmp_path: Path) -> None:
    mutate(tree, lambda d: d.update(verdict="maybe"))
    result = run(tree, tmp_path / "out")
    assert result.exit_code == 1 and "check rows" in result.output
    assert not (tmp_path / "out").exists()


def test_a_line_the_format_refuses_writes_nothing(tree: Path, tmp_path: Path) -> None:
    # the check has no rule for it; 0.11's StudyRow refuses a sample_size with no sample_unit
    mutate(tree, lambda d: d["studies"][0].pop("sample_unit"))
    out = tmp_path / "out"
    out.mkdir()
    (out / "variants.csv").write_text("before")
    result = run(tree, out)
    assert result.exit_code == 1 and "sample_unit" in result.output
    assert (out / "variants.csv").read_text() == "before" and not (out / "studies.csv").exists()


def test_no_seed_is_an_input_missing(tree: Path, tmp_path: Path) -> None:
    shutil.rmtree(folder(tree) / "seed")
    assert run(tree, tmp_path / "out").exit_code == 2
    with pytest.raises(InputMissing):
        export_module(tree, "nosuch")


def test_the_seed_writes_direction_as_the_state() -> None:
    """The convention the export follows, checked on every weighted module's seed. A module whose every scale is
    `compute: none` weighs nothing, and its seed may write `unknown` (Big Five's does), which the export does not
    read: its genotypes are neutral."""
    for d in sorted((REPO / "modules").iterdir()):
        vocab = d / "vocab.yaml"
        scales = (yaml.safe_load(vocab.read_text()) or {}).get("weight_scales") or {} if vocab.is_file() else {}
        if scales and all(isinstance(s, dict) and s.get("compute") == "none" for s in scales.values()):
            continue
        if (d / "seed").is_dir():
            rows = table((d / "seed" / "variants.csv").read_text(newline=""))
            assert all(r["direction"] == r["state"] for r in rows), d.name


def test_an_unweighted_scale_writes_no_weight_and_needs_no_effect(tree: Path) -> None:
    """`compute: none`: the row's genotypes are written with an empty weight, and a row needs no effect."""
    def unweighted(v: dict) -> None:
        v["weight_scales"]["log_odds_capped"] = {"compute": "none", "groups": v["weight_scales"]["log_odds_capped"]["groups"]}
    mutate_vocab(tree, unweighted)
    mutate(tree, lambda d: (drop_effect(d), [g.update(state="neutral") for g in d["genotypes"]]))
    result = export_module(tree, MODULE)
    lines = [r for r in table(result.variants) if r["rsid"] == FDB]
    assert lines and all(r["weight"] == "" for r in lines)


# ---------------------------------------------------------------------------------------------------------------
# Where each quote was located (quote_sources.csv)

def _cites(tree: Path) -> set[tuple[str, str, str]]:
    """Every (rsid, note, quote) the module's exported rows cite, read from the rows at run time."""
    out = set()
    for path in (folder(tree) / "rows").glob("*.yaml"):
        row = read_yaml(path)
        if row["verdict"] != "dropped":
            out |= {(row.get("rsid") or path.stem, s["note"], "" if s.get("quote") is None else str(s["quote"]))
                    for s in row.get("studies") or []}
    return out


def _cache_of(tree: Path, supplement_of: str | None = None) -> Path:
    """Each note's quotes as its cached article; one note's supplement-depth quotes in a supplement file instead."""
    from just_dna_curation.check import load_corpus

    cache = tree / "cache"
    cache.mkdir()
    notes, _ = load_corpus(tree / "corpus")
    for key, note in notes.items():
        supp = key == supplement_of
        main = [q.text for q in note.quotes.values() if not (supp and q.depth == "supplement")]
        (cache / f"{key}.txt").write_text("\n".join(f"Before. {t} After." for t in main))
        if supp:
            (cache / f"{key}.supp-table_s1.txt").write_text(
                "\n".join(f"Row. {q.text} End." for q in note.quotes.values() if q.depth == "supplement"))
    return cache


def test_quote_sources_names_the_file_each_quote_was_located_in(tree: Path) -> None:
    from just_dna_curation.check import load_corpus

    notes, _ = load_corpus(tree / "corpus")
    cites = _cites(tree)
    with_supp = sorted({n for _, n, q in cites if q and notes[n].quotes[q].depth == "supplement"})
    if not with_supp:
        pytest.skip("no exported quote of this module is read at supplement depth")
    cache = _cache_of(tree, with_supp[0])
    lines = table(export_module(tree, MODULE, cache).quote_sources)
    assert {(r["rsid"], r["note"], r["quote"]) for r in lines} == cites
    assert [rsid_key(r["rsid"]) for r in lines] == sorted(rsid_key(r["rsid"]) for r in lines)
    for r in lines:
        if not r["quote"]:
            assert (r["result"], r["file"]) == ("quote_absent", "")
            continue
        q = notes[r["note"]].quotes[r["quote"]]
        assert r["depth"] == q.depth and r["result"] == "located"
        in_supp = r["note"] == with_supp[0] and q.depth == "supplement"
        assert r["file"] == (f"{r['note']}.supp-table_s1.txt" if in_supp else f"{r['note']}.txt")


def test_quote_sources_says_unknown_without_a_cache_or_a_cached_text(tree: Path, tmp_path: Path,
                                                                    monkeypatch: pytest.MonkeyPatch) -> None:
    lines = table(export_module(tree, MODULE).quote_sources)
    assert {r["result"] for r in lines if r["quote"]} == {"no_cache"}
    empty = tmp_path / "empty-cache"
    empty.mkdir()
    lines = table(export_module(tree, MODULE, empty).quote_sources)
    assert {r["result"] for r in lines if r["quote"]} <= {"no_text"}  # nothing cached: unknown, never not_found
    monkeypatch.delenv("CURATION_CACHE", raising=False)
    out = tmp_path / "out"
    res = run(tree, out)
    assert res.exit_code == 0, res.output
    assert "each says no_cache" in res.output
    # --out moves the spec tables only: the module's own record of where its quotes came from stays in the module
    # folder, where whoever checks our work reads it (the curator, 654535336)
    assert not (out / "quote_sources.csv").exists()
    assert table((folder(tree) / "quote_sources.csv").read_text()) == table(export_module(tree, MODULE).quote_sources)


def test_quote_sources_leaves_out_a_dropped_row_and_flags_a_missing_quote(tree: Path) -> None:
    cache = _cache_of(tree)
    (cache / f"{read_yaml(folder(tree) / 'rows' / f'{FDB}.yaml')['studies'][0]['note']}.txt").write_text("unrelated")
    first = table(export_module(tree, MODULE, cache).quote_sources)
    assert "not_found" in {r["result"] for r in first if r["rsid"] == FDB}
    mutate(tree, lambda d: d.update(verdict="dropped", verdict_reason="an LD proxy of a kept lead"))
    after = table(export_module(tree, MODULE, cache).quote_sources)
    assert FDB not in {r["rsid"] for r in after}
    assert after == [r for r in first if r["rsid"] != FDB]


def test_an_added_row_is_written_after_the_seed_and_counted_once(tree: Path) -> None:
    import csv as _csv

    for name in ("variants.csv", "studies.csv"):
        p = folder(tree) / "seed" / name
        lines = [x for x in _csv.DictReader(p.open(newline="")) if x["rsid"] != FDB]
        with p.open("w", newline="") as f:
            w = _csv.DictWriter(f, fieldnames=list(lines[0]), lineterminator="\r\n")
            w.writeheader()
            w.writerows(lines)
    before = export_module(tree, MODULE)
    mutate(tree, lambda d: (d.pop("verdict_reason", None), d.pop("previous_tier", None), d.update(verdict="added")))
    after = export_module(tree, MODULE)
    assert after.variants == before.variants and after.studies == before.studies
    assert after.counts["added"] == before.counts["added"]
    assert after.counts["kept"] + after.counts["re-tiered"] == before.counts["kept"] + before.counts["re-tiered"] - 1


def test_a_weightless_vocabulary_blanks_the_seed_lines_weights_too(tree: Path) -> None:
    """Every scale compute: none: a seed line with no row keeps no hand weight, the rest of it unchanged."""
    weighted(tree)  # weight computation is tested on coronary as it weighed before desk #121
    mutate_vocab(tree, lambda v: (v.update(seed_text_fixes=[]), v.pop("seed_values", None), v.pop("study_ancestry", None)))  # kept seed lines compared with the seed: its own fixes, seed_values and study_ancestry off
    before = table(export_module(tree, MODULE).variants)

    def weightless(v: dict) -> None:
        for scale in v["weight_scales"].values():
            scale["compute"] = "none"
    mutate_vocab(tree, weightless)
    for path in (folder(tree) / "rows").glob("*.yaml"):  # a legacy row's written weights have no scale left either
        mutate(tree, lambda d: [g.pop("weight", None) for g in d.get("genotypes") or []], path.stem)
    curated = {p.stem for p in (folder(tree) / "rows").glob("*.yaml")}
    after = table(export_module(tree, MODULE).variants)
    seeded = [r for r in seed(tree) if r["rsid"] not in curated]
    kept = [r for r in after if r["rsid"] and r["rsid"] not in curated]  # no rs number: a row named by position
    assert any(r["weight"] for r in seeded)  # the fixture's seed carries hand weights to blank
    assert [r["weight"] for r in kept] == [""] * len(kept)
    assert [{**r, "weight": ""} for r in seeded] == kept
    assert [r for r in before if r["rsid"] and r["rsid"] not in curated] == seeded  # a weighted vocabulary keeps them


def test_a_trait_with_no_ontology_id_writes_trait_efo_id_empty(tree: Path) -> None:
    """A vocabulary id that is null (the ontology has no term) is an empty cell, never the string None."""
    mutate_vocab(tree, lambda v: v.update(trait_efo_id=None))
    curated = {p.stem for p in (folder(tree) / "rows").glob("*.yaml")}
    result = export_module(tree, MODULE)
    for text in (result.variants, result.studies):
        lines = [r for r in table(text) if r["rsid"] in curated]
        assert lines and {r["trait_efo_id"] for r in lines} == {""}


def test_a_tier_priority_in_the_vocabulary_is_written_over_the_seed_convention(tree: Path) -> None:
    rows = {p.stem: read_yaml(p) for p in (folder(tree) / "rows").glob("*.yaml")}
    tiers = {r["tier"]["value"] for r in rows.values() if r["verdict"] != "dropped"}
    before = table(export_module(tree, MODULE).variants)
    pick = {t: ("low" if {x["priority"] for x in before if x["rsid"] in rows and x["flags"].startswith(f"tier:{t}")} != {"low"}
                else "high") for t in tiers}  # a priority each tier's lines do not carry now

    def name_them(v: dict) -> None:
        v["tiers"] = [({"name": e} if isinstance(e, str) else e) for e in v["tiers"]]
        for e in v["tiers"]:
            if e["name"] in pick:
                e["priority"] = pick[e["name"]]
    mutate_vocab(tree, name_them)
    after = table(export_module(tree, MODULE).variants)
    for x in after:
        if x["rsid"] in rows and rows[x["rsid"]]["verdict"] != "dropped":
            assert x["priority"] == pick[rows[x["rsid"]]["tier"]["value"]]
    seeds = lambda lines: [x for x in lines if x["rsid"] and x["rsid"] not in rows]  # noqa: E731  (no rs number: a row named by position)
    assert seeds(after) == seeds(before)
    mutate_vocab(tree, lambda v: v["tiers"][0].update(priority="urgent"))
    with pytest.raises(Refused):
        export_module(tree, MODULE)


# ---------------------------------------------------------------------------------------------------------------
# Genotype alleles against the variant's record (spec/resolution.csv)

def _with_resolution(tree: Path) -> list[dict[str, str]]:
    shutil.copy(REPO / "modules" / MODULE / "spec" / "resolution.csv", folder(tree) / "spec" / "resolution.csv")
    return table((folder(tree) / "spec" / "resolution.csv").read_text(newline=""))


def _record(resolution: list[dict[str, str]], rsid: str) -> set[str]:
    return {a for r in resolution if r["rsid"] == rsid for a in (r["ref"], *r["alts"].split(",")) if a}


def test_alleles_unchecked_without_a_resolution(tree: Path) -> None:
    result = export_module(tree, MODULE)
    reasons = {r: details for r, _, details in result.by_reason()}
    # a line named by position has no rsid to look up: its own letters are its record, and `check indels` holds them
    exported = {r["rsid"] for r in table(result.variants) if r["genotype"] and r["rsid"]}
    assert exported and set(reasons[Gap.ALLELES_UNCHECKED]) == exported  # unknown, said per rsid, never a pass


def test_a_seed_allele_off_the_record_is_reported_and_a_rows_refuses(tree: Path) -> None:
    resolution = _with_resolution(tree)
    curated = {p.stem for p in (folder(tree) / "rows").glob("*.yaml")}
    stray = {r["rsid"] for r in seed(tree) if r["genotype"] and r["rsid"] in {x["rsid"] for x in resolution}
             and not set(r["genotype"].split("/")) <= _record(resolution, r["rsid"])} - curated
    reasons = {r: details for r, _, details in export_module(tree, MODULE).by_reason()}
    assert {d.split()[0] for d in reasons.get(Gap.SEED_ALLELE, [])} == stray
    assert Gap.ALLELES_UNCHECKED not in reasons or not set(reasons[Gap.ALLELES_UNCHECKED]) & curated
    record = _record(resolution, FDB)
    off = next(b for b in ("A", "C", "G", "T", "AT", "CG") if b not in record)  # a base, else an indel allele
    mutate(tree, lambda d: d["genotypes"][0].update(genotype=f"{off}/{off}"))
    with pytest.raises(Refused) as e:
        export_module(tree, MODULE)
    assert any(line.startswith(f"{FDB}: genotype allele {off}") for line in e.value.lines)


def test_a_seed_text_fix_rewrites_the_kept_seed_lines_only(tree: Path) -> None:
    """vocab.yaml seed_text_fixes: a literal replacement in a seed line's prose, never in a curated row's line."""
    curated = {p.stem for p in (folder(tree) / "rows").glob("*.yaml")}
    mutate_vocab(tree, lambda v: (v.update(seed_text_fixes=[]), v.pop("seed_values", None)))  # the module's own fixes off: the baseline is the seed and seed_values
    before = table(export_module(tree, MODULE).variants)
    kept = [r for r in before if r["rsid"] and r["rsid"] not in curated]
    words = next(w for r in kept for w in [" ".join(r["conclusion"].split()[:3])] if w)  # a phrase a seed line holds
    mutate_vocab(tree, lambda v: v.update(seed_text_fixes=[
        {"field": "conclusion", "from": words, "to": "REPLACED", "reason": "test"},
        {"field": "phenotype", "from": "no seed line says this", "to": "x", "reason": "test"}]))
    result = export_module(tree, MODULE)
    after = table(result.variants)
    for b, a in zip(before, after):
        # a line with no rs number is a curated row named by position: it is no seed line either
        seed_line = b["rsid"] and b["rsid"] not in curated
        want = b["conclusion"].replace(words, "REPLACED") if seed_line else b["conclusion"]
        assert a["conclusion"] == want and {k: v for k, v in a.items() if k != "conclusion"} == \
            {k: v for k, v in b.items() if k != "conclusion"}
    assert result.counts["seed text fixes applied"] == sum(words in r["conclusion"] for r in kept)
    reasons = {r: d for r, _, d in result.by_reason()}
    assert reasons[Gap.TEXT_FIX_UNUSED] == ["phenotype: no seed line says this"]
    mutate_vocab(tree, lambda v: v.update(seed_text_fixes=[{"field": "conclusion", "from": words, "to": "x"}]))
    with pytest.raises(Refused):  # a fix without its reason fails the vocabulary
        export_module(tree, MODULE)


def test_a_scoped_seed_text_fix_touches_only_its_rsids(tree: Path) -> None:
    """seed_text_fixes[].rsids: the fix rewrites the listed rsids' kept seed lines only, and names each listed rsid it
    did not change, with why (curated, not in the seed)."""
    curated = sorted(p.stem for p in (folder(tree) / "rows").glob("*.yaml"))
    mutate_vocab(tree, lambda v: (v.update(seed_text_fixes=[]), v.pop("seed_values", None)))  # the module's own fixes off: the baseline is the seed and seed_values
    before = table(export_module(tree, MODULE).variants)
    kept = [r for r in before if r["rsid"] and r["rsid"] not in curated]
    # a phrase two kept rsids both carry, so leaving one out of the scope shows the scope holds
    words, mine, other = next((w, a, b) for a in kept for w in [" ".join(a["conclusion"].split()[:3])] if w
                              for b in kept if b["rsid"] != a["rsid"] and w in b["conclusion"])
    absent = "rs1"
    assert absent not in {r["rsid"] for r in before}
    mutate_vocab(tree, lambda v: v.update(seed_text_fixes=[{"field": "conclusion", "from": words, "to": "SCOPED",
                                                             "reason": "test", "rsids": [mine["rsid"], curated[0], absent]}]))
    result = export_module(tree, MODULE)
    after = table(result.variants)
    for b, a in zip(before, after):
        want = b["conclusion"].replace(words, "SCOPED") if b["rsid"] == mine["rsid"] else b["conclusion"]
        assert a == {**b, "conclusion": want}
    assert result.counts["seed text fixes applied"] == sum(r["rsid"] == mine["rsid"] and words in r["conclusion"] for r in kept)
    reasons = {r: d for r, _, d in result.by_reason()}
    assert {d.split(":")[0] for d in reasons[Gap.TEXT_FIX_RSID_UNUSED]} == {f"{curated[0]} (curated)", f"{absent} (not in the seed)"}
    assert Gap.TEXT_FIX_UNUSED not in reasons
    for bad in ([], [mine["rsid"], mine["rsid"]], "rs1"):
        mutate_vocab(tree, lambda v: v.update(seed_text_fixes=[{"field": "conclusion", "from": words, "to": "x",
                                                                 "reason": "test", "rsids": bad}]))
        with pytest.raises(Refused):  # an empty, repeating or non-list scope fails the vocabulary
            export_module(tree, MODULE)


def test_seed_values_write_each_kept_seed_line_headline_and_sentence_from_its_own_effect(tree: Path) -> None:
    """vocab.yaml seed_values: a kept seed line with an odds ratio and its allele gets `<prefix>: k E (x× odds/copy)`,
    k the allele's copies in its genotype, and one sentence after its conclusion's first, which gives no P value: the study
    details hold it. A curated line and a line without an OR are left as the seed has them."""
    curated = {p.stem for p in (folder(tree) / "rows").glob("*.yaml")}
    mutate_vocab(tree, lambda v: (v.pop("seed_values", None), v.update(seed_text_fixes=[])))
    before = table(export_module(tree, MODULE).variants)
    mutate_vocab(tree, lambda v: v.update(seed_values={"prefix": "Coronary disease", "outcome": "coronary artery disease",
                                                        "reason": "test", "higher": "Higher odds",
                                                        "lower": "Lower odds"}))
    result = export_module(tree, MODULE)
    after = table(result.variants)
    written = none = 0
    for b, a in zip(before, after, strict=True):
        if not b["rsid"] or b["rsid"] in curated:  # no rs number: a curated row named by position
            assert a == b
            continue
        e = b["effect_allele"]
        if b["effect_measure"] != "OR" or not e or not b["effect_size"]:
            assert a == b
            none += 1
            continue
        x = float(b["effect_size"])
        k = b["genotype"].split("/").count(e)
        if k == 0:
            assert a["phenotype"] == f"Coronary disease: 0 {e} copies"
        else:
            lead = {"higher": "Higher odds", "lower": "Lower odds"}["higher" if x > 1 else "lower"]
            assert a["phenotype"].startswith(f"{lead}: {k} {e} (") and a["phenotype"].endswith("× odds/copy)")
            printed = float(a["phenotype"].rsplit("(", 1)[1].split("×")[0])
            assert abs(printed - x) <= 0.0005 + 1e-12
        assert len(a["phenotype"].split()) <= 6
        added = a["conclusion"].replace(b["conclusion"][: b["conclusion"].find(". ") + 1], "", 1)
        assert added.startswith(f" In the study, each copy of {e} went with ")
        assert f" times the odds of coronary artery disease" in added
        assert "(P" not in added
        assert {k2: v for k2, v in a.items() if k2 not in ("phenotype", "conclusion")} == \
            {k2: v for k2, v in b.items() if k2 not in ("phenotype", "conclusion")}
        written += 1
    assert written and result.counts["seed values written"] == written
    reasons = {r: n for r, n, _ in result.by_reason()}
    assert reasons.get(Gap.SEED_VALUES_NONE, 0) == none
    for bad in ({"prefix": "Coronary"}, {"prefix": "Three word finding", "outcome": "x", "reason": "x"},
                {"prefix": "C", "outcome": "", "reason": "x"},
                {"prefix": "C", "outcome": "x", "reason": "x", "higher": "Higher odds"},
                {"prefix": "C", "outcome": "x", "reason": "x", "higher": "Much higher odds", "lower": "Lower"}):
        mutate_vocab(tree, lambda v: v.update(seed_values=bad))
        with pytest.raises(Refused):  # a malformed seed_values fails the vocabulary
            export_module(tree, MODULE)


def test_seed_values_keep_the_words_of_a_line_without_an_odds_ratio_and_count_it(tree: Path) -> None:
    """A kept seed line whose effect_size is blank keeps its seed text and is named under SEED_VALUES_NONE."""
    curated = {p.stem for p in (folder(tree) / "rows").glob("*.yaml")}
    path = folder(tree) / "seed" / "variants.csv"
    text = path.read_text(newline="")
    rows = table(text)
    target = next(r for r in rows if r["rsid"] not in curated and r["effect_size"])
    target["effect_size"] = ""
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\r\n" if "\r\n" in text else "\n")
    w.writeheader(); w.writerows(rows)
    path.write_text(buf.getvalue(), newline="")
    mutate_vocab(tree, lambda v: v.update(seed_text_fixes=[], seed_values={"prefix": "Coronary disease",
                                                                           "outcome": "coronary artery disease", "reason": "test"}))
    result = export_module(tree, MODULE)
    line = next(r for r in table(result.variants) if r["rsid"] == target["rsid"] and r["genotype"] == target["genotype"])
    assert line["phenotype"] == target["phenotype"] and line["conclusion"] == target["conclusion"]
    reasons = {r: d for r, _, d in result.by_reason()}
    assert reasons[Gap.SEED_VALUES_NONE] == [target["rsid"]]


def _module_tree(tmp_path: Path, module: str) -> Path:
    for d in sorted((REPO / "modules").iterdir()):
        if (d / "seed").is_dir():
            shutil.copytree(d / "seed", tmp_path / "modules" / d.name / "seed")
    m = tmp_path / "modules" / module
    shutil.copytree(REPO / "modules" / module / "rows", m / "rows")
    shutil.copy(REPO / "modules" / module / "vocab.yaml", m / "vocab.yaml")
    (m / "spec").mkdir()
    shutil.copy(REPO / "modules" / module / "spec" / "module_spec.yaml", m / "spec" / "module_spec.yaml")
    shutil.copytree(REPO / "corpus", tmp_path / "corpus")
    return tmp_path


def test_an_anchor_study_without_a_unit_carries_the_rows_unit_when_it_is_the_rows_estimate(tmp_path: Path) -> None:
    """The module seat, 2026-12-14: skin_looks' 165 study lines carried no effect_unit, so the report could not say
    "per copy". An anchor study whose effect allele and size are the row's effect gets the row's unit, counted."""
    # The case is **made** here rather than looked for: this test used to require a live row whose anchor study
    # had no unit, and it broke the evening a curator filled those units in (2026-12-24), which is curation
    # improving rather than the rule changing. So a real row is taken and its anchor's unit removed in the copy.
    module = "skin_looks"
    tree = _module_tree(tmp_path, module)
    paths = {p.stem: p for p in sorted((tree / "modules" / module / "rows").glob("*.yaml"))}
    rows = {k: read_yaml(p) for k, p in paths.items()}
    eligible = {k: r for k, r in rows.items() if any(
        s.get("role") == "anchor" and (r.get("effect") or {}).get("effect_unit")
        and s.get("effect_allele") == r["effect"].get("effect_allele") and s.get("effect_size") is not None
        and float(s["effect_size"]) == float(r["effect"].get("effect_size") or "nan") for s in r.get("studies") or [])}
    assert eligible, "the module needs a row whose anchor study reports the row's own estimate"
    rsid, row = next(iter(eligible.items()))
    for study in row["studies"]:
        if study.get("role") == "anchor":
            study.pop("effect_unit", None)
    paths[rsid].write_text(yaml.safe_dump(row, sort_keys=False, allow_unicode=True), encoding="utf-8")
    anchor_pmid = next(s["note"] for s in row["studies"] if s.get("role") == "anchor").removeprefix("pmid-")
    result = export_module(tree, module)
    line = next(r for r in table(result.studies) if r["rsid"] == row["rsid"] and r["pmid"] == anchor_pmid)
    assert line["effect_unit"] == unit_without_cites(row["effect"]["effect_unit"])  # the unit as the report prints it
    # every row the rule applies to is counted, and the rule applies to whatever the tree holds after the edit
    after = {k: r for k, r in ((k, read_yaml(q)) for k, q in paths.items()) if any(
        s.get("role") == "anchor" and not s.get("effect_unit") and (r.get("effect") or {}).get("effect_unit")
        and s.get("effect_allele") == r["effect"].get("effect_allele") and s.get("effect_size") is not None
        and float(s["effect_size"]) == float(r["effect"].get("effect_size") or "nan") for s in r.get("studies") or [])}
    assert rsid in after, "the edit above must have made exactly the case this rule is about"
    carried = dict((g, n) for g, n, *_ in result.by_reason()).get(Gap.UNIT_CARRIED)
    assert carried is not None and carried >= len(after)

    # another estimate (a different size) is not the row's: its line stays without a unit
    path = tree / "modules" / module / "rows" / f"{rsid}.yaml"
    for s in row["studies"]:
        if s.get("role") == "anchor":
            s["effect_size"] = float(s["effect_size"]) * 2
    write_yaml(path, row)
    result = export_module(tree, module)
    line = next(r for r in table(result.studies) if r["rsid"] == row["rsid"] and r["pmid"] == anchor_pmid)
    assert line["effect_unit"] == ""


def test_a_papers_stated_unit_fills_every_study_line_of_that_paper_without_one(tree: Path) -> None:
    """model-reviewer, 2026-12-14: coronary 2.4.0 printed 241 per-copy findings while no study line said "per copy".
    vocab.yaml `study_units` states a paper's unit with the quotes it rests on; the export writes it on each line of that
    paper lacking one, counted, and `curate check rows` holds the quotes against the corpus."""
    from just_dna_curation.check import Kind, check_rows, load_note

    seed_studies = table(export_module(tree, MODULE).studies)  # every line, seed and rows, before any study_units
    mixed = {r["pmid"] for r in seed_studies if r["effect_measure"] != "OR" and not r["effect_unit"]}
    pmid = Counter(r["pmid"] for r in seed_studies if not r["effect_unit"] and r["effect_measure"] == "OR"
                   and r["pmid"] in mixed).most_common(1)[0][0]  # a paper with OR lines and lines of another measure
    note = load_note(tree / "corpus" / f"pmid-{pmid}.md")
    qid = sorted(note.quotes)[0]
    unit = "odds ratio per copy of the effect allele"
    mutate_vocab(tree, lambda v: v["study_units"].append({"pmid": int(pmid), "measure": "OR", "unit": unit, "cites": [f"pmid-{pmid}#{qid}"]}))
    result = export_module(tree, MODULE)
    lines = [r for r in table(result.studies) if r["pmid"] == pmid]
    without_before = sum(1 for r in seed_studies if r["pmid"] == pmid and not r["effect_unit"] and r["effect_measure"] == "OR")
    assert lines and all(r["effect_unit"] for r in lines if r["effect_measure"] == "OR")
    # a line of another measure, or of none, gets nothing from an OR entry
    assert all(r["effect_unit"] != unit for r in lines if r["effect_measure"] != "OR")
    filled = dict((g, n) for g, n, *_ in result.by_reason()).get(Gap.UNIT_FROM_VOCAB)
    assert filled is not None and filled >= without_before
    others = [r for r in table(result.studies) if r["pmid"] != pmid]
    assert not any(r["effect_unit"] == unit for r in others if not any(
        s["pmid"] == r["pmid"] and s["rsid"] == r["rsid"] and s["effect_unit"] == unit for s in seed_studies))

    # a quote the note does not hold fails the check
    mutate_vocab(tree, lambda v: v.__setitem__("study_units", [{"pmid": int(pmid), "measure": "OR", "unit": unit, "cites": [f"pmid-{pmid}#q9999"]}]))
    kinds = {f.kind for f in check_rows(tree, [MODULE]) if f.where == "study_units[0].cites"}
    assert kinds == {Kind.NO_QUOTE}


def test_a_papers_population_gets_its_ancestry_codes_on_every_uncoded_line_of_it(tree: Path) -> None:
    """model-reviewer and curator, 2026-12-14: coronary's seed study lines carry population text but no ancestry code,
    so the report said "Population not specified". vocab.yaml `study_ancestry` names a paper and its population text
    (whole, or before the first ';' or ':') with the codes and the quotes; the export writes them on each uncoded line
    it matches, counted; another population of the same paper keeps none; a missing quote fails the check."""
    from just_dna_curation.check import Kind, check_rows, load_note

    mutate_vocab(tree, lambda v: v.pop("study_ancestry", None))
    before = table(export_module(tree, MODULE).studies)
    uncoded = [r for r in before if not r["ancestry"] and r["population"]]
    by_paper = Counter(r["pmid"] for r in uncoded)
    pmid = next(p for p, _ in by_paper.most_common()
                if len({r["population"].split(";")[0].split(":")[0] for r in uncoded if r["pmid"] == p}) >= 2) \
        if any(len({r["population"].split(";")[0].split(":")[0] for r in uncoded if r["pmid"] == p}) >= 2 for p in by_paper) \
        else by_paper.most_common(1)[0][0]
    head = next(r["population"] for r in uncoded if r["pmid"] == pmid).split(";")[0].strip()
    qid = sorted(load_note(tree / "corpus" / f"pmid-{pmid}.md").quotes)[0]
    entry = {"pmid": int(pmid), "population": head, "ancestry": ["EUR"], "cites": [f"pmid-{pmid}#{qid}"]}
    mutate_vocab(tree, lambda v: v.__setitem__("study_ancestry", [entry]))
    result = export_module(tree, MODULE)
    after = table(result.studies)
    matched = [r for r in after if r["pmid"] == pmid and r["population"].split(";")[0].strip() == head]
    assert matched and all(r["ancestry"] for r in matched)
    others = [r for r in after if r["pmid"] == pmid and r["population"].split(";")[0].strip() != head
              and r["population"].split(":")[0].strip() != head]
    assert all(r["ancestry"] == next((b["ancestry"] for b in before if b["rsid"] == r["rsid"] and b["pmid"] == pmid
                                      and b["population"] == r["population"]), r["ancestry"]) for r in others)
    assert dict((g, n) for g, n, *_ in result.by_reason()).get(Gap.ANCESTRY_FROM_VOCAB, 0) >= 1

    mutate_vocab(tree, lambda v: v.__setitem__("study_ancestry", [{**entry, "cites": [f"pmid-{pmid}#q9999"]}]))
    assert {f.kind for f in check_rows(tree, [MODULE]) if f.where == "study_ancestry[0].cites"} == {Kind.NO_QUOTE}


def test_a_statistical_test_fix_rewrites_the_kept_seed_study_lines_only(tree: Path) -> None:
    """seed_text_fixes on statistical_test: a study column, so the fix rewrites the kept seed lines of studies.csv, never
    a curated row's study, and leaves every other cell as the seed wrote it."""
    curated = {p.stem for p in (folder(tree) / "rows").glob("*.yaml")}
    mutate_vocab(tree, lambda v: (v.update(seed_text_fixes=[]), v.pop("seed_values", None), v.pop("study_ancestry", None)))
    before = table(export_module(tree, MODULE).studies)
    kept = [s for s in before if s["rsid"] not in curated and s["statistical_test"]]
    words = kept[0]["statistical_test"].split(";")[0]  # a phrase a kept seed study line holds
    mutate_vocab(tree, lambda v: v.update(seed_text_fixes=[{"field": "statistical_test", "from": words, "to": "LABELLED", "reason": "test"}]))
    result = export_module(tree, MODULE)
    after = table(result.studies)
    assert len(after) == len(before)
    for b, a in zip(before, after):
        want = b["statistical_test"].replace(words, "LABELLED") if b["rsid"] not in curated else b["statistical_test"]
        assert a == {**b, "statistical_test": want}
    assert result.counts["seed text fixes applied"] == sum(words in s["statistical_test"] for s in kept) > 0
    assert Gap.TEXT_FIX_UNUSED not in {r for r, _, _ in result.by_reason()}
    # scoped: only the listed rsid's lines change, and the variants are untouched
    one = kept[0]["rsid"]
    mutate_vocab(tree, lambda v: v.update(seed_text_fixes=[{"field": "statistical_test", "from": words, "to": "LABELLED",
                                                             "reason": "test", "rsids": [one]}]))
    after = table(export_module(tree, MODULE).studies)
    assert {a["rsid"] for b, a in zip(before, after) if a != b} == {one}


def test_an_effect_unit_is_written_without_the_cites_a_row_keeps_in_it() -> None:
    """A unit that names a cite is written without it, and keeps every other word of the row's unit, in order.

    The units are fixed here. They were read from the repository's own rows until 2026-12-25, when the last row
    that kept a cite in its unit was cleaned and the test failed for want of a fault."""
    import re
    from just_dna_curation.export import UNIT_CITE, unit_without_cites

    units = [  # the first is big_five's rs1002048 as it stood on 2026-12-24
        "personality trait score per copy of the effect allele, as each cohort scored the trait; the scale is not "
        "stated in the paper's main text (pmid-42686911#q1)",
        "odds ratio per copy (pmid-42686911#q1, pmid-36848397#q3)",
        "odds ratio per copy, pmid-42686911#q1; adjusted for age",
    ]
    assert all(UNIT_CITE.search(u) for u in units)
    words = lambda t: [w for w in re.findall(r"[^\s(),;]+", t) if not UNIT_CITE.fullmatch(w)]
    for unit in units:
        out = unit_without_cites(unit)
        assert not UNIT_CITE.search(out) and words(out) == words(unit), (unit, out)
    assert unit_without_cites("odds ratio per copy") == "odds ratio per copy"
    assert unit_without_cites("") == ""


def test_every_study_line_of_a_position_named_row_carries_its_locus() -> None:
    """Model-reviewer, 651853695: eyes_ears 0.1.0's two position-only deletions exported their studies with rsid, chrom,
    start and ref all blank, so the report could not join them to their variant. Every study line has a key, and a
    row named by its position keys its studies by the locus its file name gives."""
    import re
    repo = Path(__file__).resolve().parent.parent
    rows = sorted((repo / "modules" / "eyes_ears" / "rows").glob("*.yaml"))
    named = [p.stem for p in rows if not re.match(r"^rs\d+$", p.stem)]
    assert named  # the module holds position-named rows
    studies = table(export_module(repo, "eyes_ears").studies)
    assert all(s["rsid"] or (s["chrom"] and s["start"] and s["ref"]) for s in studies)
    keyed = {f"{s['chrom']}-{s['start']}-{s['ref']}" for s in studies if not s["rsid"]}
    assert {n.rsplit("-", 1)[0].removeprefix("chr") for n in named} <= keyed


# ---------------------------------------------------------------------------------------------------------------
# Heritability as data (RM31)

def test_the_heritability_figures_leave_as_data_in_the_vocabularys_own_unit(tree: Path) -> None:
    """Anton, 2026-12-23: "we can just visualize with bar charts and even show uncertanty behind them". What left
    this repository was the README's sentences; the figures were in vocab.yaml all along."""
    import re
    kinds = {"twin": "twin_or_family", "family": "twin_or_family", "snp": "common_variants"}
    v = read_yaml(folder(tree) / "vocab.yaml")
    want = []
    for h in v["heritability"]:
        parts = [p for p in re.split(r"[–—-]", str(h["value"]).strip()) if p]
        want.append((h["trait"], kinds[h["kind"]], parts[0], parts[-1]))
    rows = table(export_module(tree, MODULE).heritability)
    assert sorted((r["category"], r["kind"], r["low"], r["high"]) for r in rows) == sorted(want)
    assert all(r["status"] == "found" and r["pmid"] for r in rows)


def test_a_single_figure_is_written_as_a_point_and_never_widened_into_an_interval() -> None:
    """Over every vocabulary this repository holds: a range keeps its two ends, and a point has the same figure at
    both, which is a point and not an interval with invented ends. A vocabulary value cannot be mutated for this
    test, because `check rows` rightly refuses a figure its quotes do not state."""
    import re
    from just_dna_curation.export import _bounds
    points: dict[str, tuple[str, str]] = {}
    for path in sorted((REPO / "modules").glob("*/vocab.yaml")):
        for h in yaml.safe_load(path.read_text()).get("heritability") or []:
            value = str(h["value"]).strip()
            low, high = _bounds(value)
            if re.search(r"[–—-]", value):
                assert low != high and value.startswith(low) and value.endswith(high), (path.parent.name, value)
            else:
                points[f"{path.parent.name} {value}"] = (low, high)
    assert points, "no vocabulary states a single figure, so the point case is untested"
    assert all(low == high == key.split(" ")[-1] for key, (low, high) in points.items())


def test_a_section_with_no_figure_says_which_absence_it_is_and_an_unclear_reason_stays_unknown(tree: Path) -> None:
    """A trait nobody has measured, a section where the question does not apply, and a reason that says neither are
    three different things to tell a reader; a share of zero would be a fourth. The third is not guessed."""
    reasons = ["not applicable: this section reads one person's pair of gene versions",
               "not yet found: nobody has published an estimate for it",
               "the published estimates disagree too much to state one"]
    picked: list[str] = []

    def change(d: dict) -> None:
        picked.extend(sorted(d["groups"])[:3])
        for g, why in zip(picked, reasons):
            d["groups"][g] = {**(d["groups"][g] or {}), "category": f"Section {g}"}
            d.setdefault("heritability_unknown", {})[g] = why
        for h in d["heritability"]:
            h["groups"] = [g for g in h["groups"] if g not in picked]

    mutate_vocab(tree, change)
    result = export_module(tree, MODULE)
    rows = {r["groups"]: r for r in table(result.heritability)}
    assert [rows[g]["status"] for g in picked] == ["not_applicable", "not_yet_found", "unknown"]
    assert all(rows[g]["low"] == "" and rows[g]["high"] == "" and rows[g]["kind"] == "" for g in picked)
    assert [rows[g]["note"] for g in picked] == reasons
    assert [d for (gap, d) in result.gaps if gap is Gap.HERITABILITY_WHY] == [f"Section {picked[2]}: {picked[2]}"]


def test_the_heritability_table_is_written_beside_the_module_not_into_its_spec(tree: Path) -> None:
    """Beside quote_sources.csv, outside spec/: it is ours, and nothing in the published format carries it yet."""
    result = CliRunner().invoke(app, ["export", MODULE, "--root", str(tree)])
    assert result.exit_code == 0, result.output
    assert not (folder(tree) / "spec" / "heritability.csv").exists()
    assert table((folder(tree) / "heritability.csv").read_text(newline="")) == table(export_module(tree, MODULE).heritability)


def test_a_module_with_no_rows_still_reports_its_heritability_from_the_vocabulary(tree: Path) -> None:
    """The figures are the vocabulary's and no row is needed to read them. The export of a rows-less module once
    died on an unbound name here, which the seed round-trip test found before anything shipped."""
    shutil.rmtree(folder(tree) / "rows")
    result = export_module(tree, MODULE)
    rows = table(result.heritability)
    v = yaml.safe_load((folder(tree) / "vocab.yaml").read_text())
    assert len(rows) == len(v["heritability"]) and all(r["status"] == "found" for r in rows)
    assert not [d for (gap, d) in result.gaps if gap is Gap.HERITABILITY_NO_VOCAB]


def test_a_module_with_neither_rows_nor_a_vocabulary_says_so_rather_than_writing_a_table(tree: Path) -> None:
    shutil.rmtree(folder(tree) / "rows")
    (folder(tree) / "vocab.yaml").unlink()
    result = export_module(tree, MODULE)
    assert result.heritability == ""
    assert [d for (gap, d) in result.gaps if gap is Gap.HERITABILITY_NO_VOCAB] == ["the module has no vocab.yaml"]


def test_out_moves_the_spec_tables_and_leaves_the_two_source_files_with_the_module(tree: Path, tmp_path: Path) -> None:
    """`--out` is for the tables the compiler reads. `quote_sources.csv` and `heritability.csv` are the module's own
    record of where its quotes and its figures came from, and an export that wrote them beside a scratch copy left
    the module's own pair stale while the run looked done (the curator, 654535336)."""
    out = tmp_path / "elsewhere"
    res = run(tree, out)
    assert res.exit_code == 0, res.output

    assert (out / "variants.csv").is_file() and (out / "studies.csv").is_file()
    assert not (folder(tree) / "spec" / "variants.csv").exists()

    for name in ("quote_sources.csv", "heritability.csv"):
        assert (folder(tree) / name).is_file(), name
        assert not (out / name).exists(), name
        assert str(folder(tree) / name) in res.output, f"{name}: the path it was written to is not printed"


def test_a_row_named_by_position_gives_its_place_whatever_its_species_calls_the_chromosome() -> None:
    """The first cat export wrote every line with no place: the pattern knew human chromosome names only, and a
    cat's are A1 to F2."""
    from just_dna_curation.export import POSITION
    stems = sorted(p.stem for p in (REPO / "modules").glob("*/rows/*.yaml")
                   if not p.stem.startswith("rs") and p.stem.count("-") == 3 and p.stem.split("-")[1].isdigit())
    assert any(s[0].isalpha() and s[0] not in "XYM" for s in stems), "no row of a lettered chromosome is read"
    for stem in stems:
        chrom, start, ref, alt = stem.split("-")
        m = POSITION.match(stem)
        assert m is not None, stem
        assert (m["chrom"], m["start"], m["ref"], m["alt"]) == (chrom.removeprefix("chr"), start, ref, alt)
    assert POSITION.match("rs123") is None and POSITION.match("A1-0-C-T") is None


def test_an_export_reads_each_row_and_note_once_and_an_edited_row_anew(tree: Path, monkeypatch) -> None:
    """The cat export read every module's rows twice, one file after another, 16 of its 24 minutes under the profiler."""
    read: Counter = Counter()
    real = Path.read_text
    monkeypatch.setattr(Path, "read_text", lambda self, *a, **k: read.update([self]) or real(self, *a, **k))
    first = export_module(tree, MODULE)
    files = {*(tree / "modules").glob("*/rows/*.yaml"), *(tree / "corpus").glob("*.md")}
    assert files and {p: read[p] for p in files} == dict.fromkeys(files, 1)
    mutate(tree, lambda d: d.update(verdict="dropped", verdict_reason="an LD proxy of a kept lead"))
    second = export_module(tree, MODULE)  # nothing is held between runs
    assert FDB in {r["rsid"] for r in table(first.variants)} and FDB not in {r["rsid"] for r in table(second.variants)}


def test_a_headline_per_copy_needs_a_study_line_that_says_per_copy(tmp_path: Path) -> None:
    """The model-reviewer, 2026-12-29: three insomnia places of Sleep 1.0.20 said "odds/copy" with no unit on any study
    line, because their rows count the other allele than the study does, and the row's unit is carried only between
    equal alleles. The case is made here on a real row of that kind, so the test outlives the correction of those three."""
    module = "sleep_rhythm_quirks"
    tree = _module_tree(tmp_path, module)
    rows = {p: read_yaml(p) for p in sorted((tree / "modules" / module / "rows").glob("*.yaml"))}
    turned = {p: r for p, r in rows.items() if (r.get("effect") or {}).get("oriented_from")
              and any("/copy" in str(g.get("phenotype")) for g in r.get("genotypes") or [])}
    assert turned, "the module needs a row that counts the other allele than its study, with a headline per copy"
    for p, r in turned.items():  # every such row states its unit on the anchor's own line
        for s in r["studies"]:
            if s.get("role") == "anchor" and not s.get("effect_unit"):
                s["effect_unit"] = "odds ratio per copy of the effect allele"
        write_yaml(p, r)
    export_module(tree, module)  # stated: nothing to refuse

    from_vocab = {f"pmid-{u['pmid']}" for u in read_yaml(tree / "modules" / module / "vocab.yaml").get("study_units") or []}
    path, row = next((p, r) for p, r in turned.items() if not from_vocab & {s["note"] for s in r["studies"]})
    for s in row["studies"]:
        s.pop("effect_unit", None)
    write_yaml(path, row)
    with pytest.raises(Refused) as refused:
        export_module(tree, module)
    assert [x.split(":")[0] for x in refused.value.lines] == [row["rsid"]]
