"""A genotype's own `flags`: one copy at the dog's SLC3A1 deletion is a warning for males only, two copies for every dog.
On the repository's own dog module, whose rows and vocabulary are read at run time; the mark itself is put in here, so
the tests do not wait for the curator's row."""

import csv
import io
import shutil
from pathlib import Path

import pytest
import yaml

from just_dna_curation.check import FAILING, check_rows, cited_notes
from just_dna_curation.export import FLAG_SEP, POSITION, export_module

REPO = Path(__file__).resolve().parent.parent
MODULE, ROW, MARK = "dog_traits", "10-46725147-TCACCAC-T", "test_mark"


@pytest.fixture()
def tree(tmp_path: Path) -> Path:
    """The module with its spec on the build its rows are written on, so that no assembly is needed to export it."""
    folder = tmp_path / "modules" / MODULE
    shutil.copytree(REPO / "modules" / MODULE, folder, ignore=lambda _, names: [
        n for n in names if n == "logs" or (n.endswith(".yaml") and POSITION.match(n[:-5]) and n != f"{ROW}.yaml")])
    (tmp_path / "corpus").mkdir()
    for key in cited_notes(tmp_path, MODULE)[0]:  # this row alone, and the notes it cites
        shutil.copy(REPO / "corpus" / f"{key}.md", tmp_path / "corpus")
    # the README gains a new section only at the module seat's next build, and until then the export refuses the module
    # for it; without a README that table is unchecked, and it says nothing about this row
    (folder / "spec" / "README.md").unlink()
    vocab = yaml.safe_load((folder / "vocab.yaml").read_text())
    vocab.setdefault("flags", []).append(MARK)
    spec = yaml.safe_load((folder / "spec" / "module_spec.yaml").read_text())
    if build := vocab.pop("rows_genome_build", None):
        spec["genome_build"] = build
    (folder / "vocab.yaml").write_text(yaml.safe_dump(vocab, sort_keys=False, allow_unicode=True))
    (folder / "spec" / "module_spec.yaml").write_text(yaml.safe_dump(spec, sort_keys=False, allow_unicode=True))
    path = folder / "rows" / f"{ROW}.yaml"
    data = yaml.safe_load(path.read_text())
    for g in data["genotypes"]:
        g.pop("flags", None)
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True))
    return tmp_path


def mark(tree: Path, genotype: str, flags: object) -> dict:
    path = tree / "modules" / MODULE / "rows" / f"{ROW}.yaml"
    row = yaml.safe_load(path.read_text())
    next(g for g in row["genotypes"] if g["genotype"] == genotype)["flags"] = flags
    path.write_text(yaml.safe_dump(row, sort_keys=False, allow_unicode=True))
    return row


def exported(tree: Path) -> dict[str, dict[str, str]]:
    text = export_module(tree, MODULE).variants or ""
    return {r["genotype"]: r for r in csv.DictReader(io.StringIO(text))}


def faults(tree: Path) -> list[tuple[str, str]]:
    return [(f.where, f.detail) for f in check_rows(tree, [MODULE])
            if f.kind in FAILING and f.path.stem == ROW and "flags" in f.where]


@pytest.mark.parametrize("written", [MARK, {"token": MARK}, {"token": MARK, "cites": ["pmid-41600767#q4"]}])
def test_the_mark_is_on_its_own_line_and_nothing_else_moves(tree: Path, written) -> None:
    before = exported(tree)
    row = mark(tree, "T/TCACCAC", [written])
    after = exported(tree)
    assert faults(tree) == [] and set(after) == {g["genotype"] for g in row["genotypes"]} == set(before)
    marked = before["T/TCACCAC"]["flags"] + FLAG_SEP + MARK
    assert after == before | {"T/TCACCAC": before["T/TCACCAC"] | {"flags": marked}}


def test_an_empty_list_changes_nothing(tree: Path) -> None:
    before = exported(tree)
    mark(tree, "T/TCACCAC", [])
    assert faults(tree) == [] and exported(tree) == before


@pytest.mark.parametrize(("flags", "why"), [
    (["no_such_flag"], "not a token of the vocabulary"), ([{"cites": []}], "required"), (MARK, "a list of"),
    (["also_in:cat_traits"], "computed by the check"), (["dosage_model_poor"], "written on the row")])
def test_a_mark_that_means_nothing_there_is_refused(tree: Path, flags, why: str) -> None:
    mark(tree, "T/T", flags)
    assert any(where.startswith("genotypes[") and why in detail for where, detail in faults(tree)), faults(tree)


def test_a_token_the_row_carries_is_refused_on_a_genotype(tree: Path) -> None:
    row = mark(tree, "T/T", [])
    mark(tree, "T/T", [row["flags"][0]["token"]])
    assert [d for _, d in faults(tree)] == [f"{row['flags'][0]['token']} is on the row, so on every genotype already"]


def test_a_cite_of_a_note_that_does_not_exist_is_found(tree: Path) -> None:
    mark(tree, "T/TCACCAC", [{"token": MARK, "cites": ["pmid-1#q1"]}])
    assert any(f.kind in FAILING and "pmid-1" in f"{f.detail} {f.where}" for f in check_rows(tree, [MODULE]))
