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
