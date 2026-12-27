"""A genotype's `actionability` and the step beside it, from the row to its variant line (the list of results to confirm
with a doctor in just-dna-lite's report reads both). Coronary's real rows and seed, as in test_export; the step's
words are taken from the row's own conclusion at run time."""

from __future__ import annotations

from pathlib import Path

from just_dna_format.vocab import VALID_ACTIONABILITY

from just_dna_curation.check import VARIANT_VOCABULARIES
from just_dna_curation.export import OWN_COLUMNS, Gap, export_module
from test_export import FDB, folder, lines_of, mutate, read_yaml, run, seed, table, tree  # noqa: F401


def _mark(tree: Path, value: str = "actionable", step: bool = True) -> tuple[str, str]:
    """Marks the row's first genotype that is not neutral; returns that genotype and the step written."""
    row = read_yaml(folder(tree) / "rows" / f"{FDB}.yaml")
    g = next(g for g in row["genotypes"] if g["state"] != "neutral")
    words = " ".join(str(g["conclusion"]).split()).split(". ")[0]

    def change(d: dict) -> None:
        for x in d["genotypes"]:
            if x["genotype"] == g["genotype"]:
                x["actionability"] = value
                if step:
                    x["conclusion_concise"] = f"  {words}\n"
    mutate(tree, change)
    return g["genotype"], words


def test_the_vocabulary_is_the_librarys_own() -> None:
    assert VARIANT_VOCABULARIES["actionability"] == VALID_ACTIONABILITY


def test_a_marked_genotype_writes_both_cells_on_its_own_line_and_changes_nothing_else(tree: Path) -> None:  # noqa: F811
    before = export_module(tree, MODULE_NAME)
    genotype, words = _mark(tree)
    after = export_module(tree, MODULE_NAME)
    old, new = table(before.variants), table(after.variants)
    assert len(old) == len(new)
    marked = [i for i, r in enumerate(new) if r.get("actionability") or r.get("conclusion_concise")]
    assert [(new[i]["rsid"], new[i]["genotype"]) for i in marked] == [(FDB, genotype)]
    assert (new[marked[0]]["actionability"], new[marked[0]]["conclusion_concise"]) == ("actionable", words)
    for a, b in zip(old, new):  # every other cell of every line is as it was
        assert {k: v for k, v in b.items() if k not in OWN_COLUMNS} == {k: v for k, v in a.items() if k not in OWN_COLUMNS}


def test_a_column_the_seed_lacks_is_added_last_and_counted_and_only_when_a_row_writes_it(tree: Path) -> None:  # noqa: F811
    header = list(seed(tree)[0])
    lacking = [c for c in OWN_COLUMNS if c not in header]
    assert lacking, "coronary's seed is expected to lack at least one of the two columns"
    plain = export_module(tree, MODULE_NAME)
    assert list(table(plain.variants)[0]) == header
    assert not [k for k in plain.gaps if k[0] is Gap.COLUMN_ADDED]
    _mark(tree)
    grown = export_module(tree, MODULE_NAME)
    assert list(table(grown.variants)[0]) == header + lacking
    assert sorted(d for (reason, d), n in grown.gaps.items() if reason is Gap.COLUMN_ADDED and n == 1) == \
        sorted(f"variants.csv {c}" for c in lacking)


def test_a_value_the_format_does_not_list_fails_the_check_and_refuses_the_export(tree: Path, tmp_path: Path) -> None:  # noqa: F811
    value = "urgent"
    assert value not in VALID_ACTIONABILITY
    _mark(tree, value)
    result = run(tree, tmp_path / "out")
    assert result.exit_code == 1 and "actionability" in result.output and not (tmp_path / "out").exists()


def test_a_result_marked_actionable_needs_its_step(tree: Path, tmp_path: Path) -> None:  # noqa: F811
    _mark(tree, step=False)
    result = run(tree, tmp_path / "out")
    assert result.exit_code == 1 and "conclusion_concise" in result.output


def test_another_mark_needs_no_step(tree: Path) -> None:  # noqa: F811
    other = sorted(VALID_ACTIONABILITY - {"actionable"})[0]
    genotype, _ = _mark(tree, other, step=False)
    line = lines_of(table(export_module(tree, MODULE_NAME).variants), FDB)[genotype]
    assert line["actionability"] == other and not line.get("conclusion_concise")


MODULE_NAME = "coronary"
