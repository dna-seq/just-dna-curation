"""The joint index, built from copies of the repository's real modules and corpus; expectations computed from them."""

import csv
import shutil
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from just_dna_curation import index
from just_dna_curation.cli import app

REPO = Path(__file__).resolve().parents[1]


@pytest.fixture
def tree(tmp_path: Path) -> Path:
    for part in ("modules", "corpus"):
        shutil.copytree(REPO / part, tmp_path / part)
    return tmp_path


def table(text: str) -> list[dict]:
    return list(csv.DictReader(text.splitlines()))


def real_rows(root: Path) -> dict[tuple[str, str], dict]:
    """Keyed as the index keys them: the row's rsid, else (a row named by its position) its file name."""
    out = {}
    for p in sorted((root / "modules").glob("*/rows/*.yaml")):
        row = yaml.safe_load(p.read_text())
        out[(p.parent.parent.name, row["rsid"] if isinstance(row.get("rsid"), str) else p.stem)] = row
    return out


def test_every_seed_variant_and_every_row_is_listed_once_per_module(tree: Path) -> None:
    variants = table(index.build(tree)["variants.csv"])
    listed = {(v["module"], v["rsid"]) for v in variants}
    seeds = {(p.parent.parent.name, r["rsid"]) for p in (tree / "modules").glob("*/seed/variants.csv")
             for r in csv.DictReader(p.open(newline="")) if r["rsid"]}
    rows = real_rows(tree)
    assert listed == seeds | set(rows)
    assert len(variants) == len(listed)
    for v in variants:
        assert (v["curated"] == "yes") == ((v["module"], v["rsid"]) in rows)
        if v["curated"] == "yes":
            row = rows[(v["module"], v["rsid"])]
            assert "tier" in row or row["verdict"] == "dropped"  # a dropped row may have none (docs/FORMATS.md)
            assert (v["verdict"], v["tier"]) == (row["verdict"], row["tier"]["value"] if "tier" in row else "")


def test_every_cited_note_names_the_modules_that_curated_it(tree: Path) -> None:
    studies = {s["key"]: s for s in table(index.build(tree)["studies.csv"])}
    for (module, rsid), row in real_rows(tree).items():
        for study in row.get("studies") or []:
            entry = studies[study["note"]]
            assert module in entry["curated_in"].split("|") and rsid in entry["rsids"].split("|")


def test_a_seed_citation_is_listed_though_no_note_exists(tree: Path) -> None:
    studies = {s["key"]: s for s in table(index.build(tree)["studies.csv"])}
    for p in sorted((tree / "modules").glob("*/seed/studies.csv")):
        for r in csv.DictReader(p.open(newline="")):
            if r["pmid"].strip().isdigit():
                assert p.parent.parent.name in studies[f"pmid-{r['pmid'].strip()}"]["seed_cites_in"].split("|")


def test_two_builds_give_the_same_bytes(tree: Path) -> None:
    assert index.build(tree) == index.build(tree)


def test_check_says_stale_until_written_and_after_a_row_changes(tree: Path) -> None:
    runner = CliRunner()
    assert runner.invoke(app, ["index", "--check", "--root", str(tree)]).exit_code == 1  # nothing written yet
    assert runner.invoke(app, ["index", "--root", str(tree)]).exit_code == 0
    assert runner.invoke(app, ["index", "--check", "--root", str(tree)]).exit_code == 0
    row_path = sorted((tree / "modules").glob("*/rows/*.yaml"))[0]
    row = yaml.safe_load(row_path.read_text())
    row["verdict"], row["verdict_reason"] = "dropped", "a test"
    row_path.write_text(yaml.safe_dump(row, sort_keys=False))
    result = runner.invoke(app, ["index", "--check", "--root", str(tree)])
    assert result.exit_code == 1 and "variants.csv" in result.output


def kept_by_trait(root: Path) -> dict[tuple[str, str], list[dict]]:
    out: dict[tuple[str, str], list[dict]] = {}
    for (module, _), row in real_rows(root).items():
        if row.get("verdict") != "dropped":
            out.setdefault((module, row["trait"] if isinstance(row.get("trait"), str) else ""), []).append(row)
    return out


def states_ratio(row: dict) -> bool:
    effect = row.get("effect") or {}
    try:
        return effect.get("effect_measure") in ("OR", "HR") and float(effect.get("effect_size")) > 0
    except (TypeError, ValueError):
        return False


def test_every_trait_with_a_kept_row_is_a_condition_line_and_its_counts_add_up(tree: Path) -> None:
    lines = {(c["module"], c["trait"]): c for c in table(index.build(tree)["conditions.csv"])}
    kept = kept_by_trait(tree)
    assert set(lines) == set(kept) and lines
    assert any(int(c["rows_with_odds"]) for c in lines.values())
    assert any(not int(c["rows_with_odds"]) for c in lines.values()), "no trait of betas alone: the edge is unread"
    for key, rows in kept.items():
        line, ratios = lines[key], [r for r in rows if states_ratio(r)]
        assert int(line["rows"]) == len(rows) and int(line["rows_with_odds"]) == len(ratios)
        assert int(line["per_copy"]) + int(line["other_model"]) == len(ratios)
        assert int(line["per_copy"]) == sum(r["effect"].get("effect_model") == "per_allele" for r in ratios)
        assert (line["largest_odds"] == "") == (not ratios) == (line["largest_odds_row"] == "")


def test_the_largest_odds_is_the_one_furthest_from_one_in_either_direction(tree: Path) -> None:
    rows, kept = real_rows(tree), kept_by_trait(tree)
    for line in table(index.build(tree)["conditions.csv"]):
        if not line["largest_odds"]:
            continue
        sizes = [float(r["effect"]["effect_size"]) for r in kept[(line["module"], line["trait"])]
                 if states_ratio(r)]
        far = max(max(s, 1 / s) for s in sizes)
        got = float(line["largest_odds"])
        assert max(got, 1 / got) == pytest.approx(far, rel=1e-5)
        named = [r for (m, k), r in rows.items() if m == line["module"] and k == line["largest_odds_row"]] or \
            [yaml.safe_load((tree / "modules" / line["module"] / "rows" / f"{line['largest_odds_row']}.yaml").read_text())]
        assert states_ratio(named[0])


def test_a_dropped_row_and_a_beta_colour_no_condition(tmp_path: Path) -> None:
    rows = tmp_path / "modules" / "m" / "rows"
    rows.mkdir(parents=True)
    (tmp_path / "corpus").mkdir()
    def put(name: str, **row) -> None:
        (rows / f"{name}.yaml").write_text(yaml.safe_dump({"rsid": name, "trait": "t", **row}))
    put("rs1", verdict="kept", effect={"effect_measure": "OR", "effect_size": 0.5, "effect_model": "per_allele"})
    put("rs2", verdict="kept", effect={"effect_measure": "OR", "effect_size": 1.8, "effect_model": "carrier"})
    put("rs3", verdict="dropped", effect={"effect_measure": "OR", "effect_size": 9, "effect_model": "per_allele"})
    put("rs4", verdict="kept", effect={"effect_measure": "beta", "effect_size": 3})
    put("rs5", verdict="kept", effect={"effect_measure": "OR", "effect_size": ""})
    (line,) = index.conditions(tmp_path)
    assert (line["rows"], line["rows_with_odds"], line["per_copy"], line["other_model"]) == (4, 2, 1, 1)
    assert (line["largest_odds"], line["largest_odds_row"], line["measures"]) == ("0.5", "rs1", "OR")


def test_a_kept_row_that_names_no_trait_still_counts_under_its_module(tree: Path) -> None:
    """A module of one condition (blood clots, coronary disease) writes no trait on its rows: skipping them left
    its 218 rows of odds out of the table without a word."""
    kept: dict[str, int] = {}
    for (module, _), row in real_rows(tree).items():
        if row.get("verdict") != "dropped":
            kept[module] = kept.get(module, 0) + 1
    counted: dict[str, int] = {}
    lines = table(index.build(tree)["conditions.csv"])
    for line in lines:
        counted[line["module"]] = counted.get(line["module"], 0) + int(line["rows"])
    assert counted == kept
    assert any(not line["trait"] for line in lines), "no row without a trait: unread"


def knowledge_base(root: Path) -> Path:
    shutil.copytree(REPO / index.KB, root / index.KB)
    return root / index.KB


def kb_table(name: str, root: Path = REPO) -> list[dict]:
    with (root / index.KB / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def test_every_condition_of_the_knowledge_base_is_one_line_with_our_counts_and_its_figures(tmp_path: Path) -> None:
    knowledge_base(tmp_path)
    lines = index.conditions(REPO)
    by_key = {(c["module"], c["trait"]): c for c in lines}
    header, facts = index.condition_facts(tmp_path, lines)
    theirs = kb_table("conditions.csv")
    assert sorted(f["condition_id"] for f in facts) == sorted(t["condition_id"] for t in theirs)
    assert [f["condition_id"] for f in facts] == sorted(f["condition_id"] for f in facts)
    assert all(set(f) == set(header) for f in facts)
    linked = {n["condition_id"] for n in kb_table("condition_traits.csv")}
    assert {f["condition_id"] for f in facts if f["traits"]} == linked and linked != {f["condition_id"] for f in facts}
    assert any("|" in f["traits"] for f in facts), "no condition of several traits: the sum is unread"
    for f in facts:
        ours = [by_key[tuple(k.split("/", 1))] for k in f["traits"].split("|")] if f["traits"] else []
        assert f["rows_with_odds"] == sum(int(c["rows_with_odds"]) for c in ours) == f["per_copy"] + f["other_model"]
        sizes = [float(c["largest_odds"]) for c in ours if c["largest_odds"]]
        assert (f["largest_odds"] == "") == (not sizes)
        if sizes:
            got = float(f["largest_odds"])
            assert max(got, 1 / got) == max(max(s, 1 / s) for s in sizes)
    # the figures, counted another way: observations joined to the conditions that use their series
    of_series: dict[str, set[str]] = {}
    for o in kb_table("observations.csv"):
        of_series.setdefault(o["series_id"], set()).add(o["observation_id"])
    counted: dict[str, set[str]] = {}
    exact: dict[str, set[str]] = {}
    for u in kb_table("condition_series.csv"):
        counted.setdefault(u["condition_id"], set()).update(of_series.get(u["series_id"], set()))
        if u["match"] == "same":
            exact.setdefault(u["condition_id"], set()).update(of_series.get(u["series_id"], set()))
    assert {f["condition_id"]: f["figures"] for f in facts} == {t["condition_id"]: len(counted.get(t["condition_id"], ())) for t in theirs}
    assert {f["condition_id"]: f["figures_exact_match"] for f in facts} == {t["condition_id"]: len(exact.get(t["condition_id"], ())) for t in theirs}
    assert any(0 < f["figures_exact_match"] < f["figures"] for f in facts), "no condition with a looser match: the split is unread"
    assert all(f["figures_exact_match"] <= f["figures"] for f in facts)


def test_a_name_one_file_has_and_the_file_it_points_into_lacks_is_an_error_never_a_line_left_out(tmp_path: Path) -> None:
    assert index.condition_facts(tmp_path, []) is None                      # a tree with no knowledge base
    kb = knowledge_base(tmp_path)
    names = kb_table("condition_traits.csv")
    lines = [{"module": n["module"], "trait": n["trait"] or "", "rows_with_odds": 1, "per_copy": 1, "other_model": 0,
              "measures": "OR", "largest_odds": "1.5", "largest_odds_row": "rs1"} for n in names]
    assert len(index.condition_facts(tmp_path, lines)[1]) == len(kb_table("conditions.csv"))
    with pytest.raises(ValueError, match="no row has it"):
        index.condition_facts(tmp_path, lines[1:])
    for name, line, said in (
        ("condition_traits.csv", "a_condition_nobody_tabled,coronary,,\n", "condition_traits.csv names a_condition_nobody_tabled"),
        ("condition_series.csv", "a_condition_nobody_tabled,kuan2019:abdominal_hernia,same,\n", "condition_series.csv names a_condition_nobody_tabled"),
        ("condition_series.csv", "acne,a_series_nobody_holds,same,\n", "names the series a_series_nobody_holds"),
    ):
        text = (kb / name).read_text(encoding="utf-8")
        (kb / name).write_text(text + line, encoding="utf-8")
        with pytest.raises(ValueError, match=said):
            index.condition_facts(tmp_path, lines)
        (kb / name).write_text(text, encoding="utf-8")


