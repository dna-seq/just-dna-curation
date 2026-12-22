"""The README's heritability table against `vocab.yaml` (RM30): read both, write neither. The fixture is eyes_ears,
which has nine sections, figures of both kinds, a section with no figure and a note that a generator once deleted."""

from __future__ import annotations

import re
import shutil
from pathlib import Path

import pytest
import yaml

from just_dna_curation.check import Kind, check_heritability_table, load_vocab

REPO = Path(__file__).resolve().parent.parent
MODULE = "eyes_ears"


@pytest.fixture()
def folder(tmp_path: Path) -> Path:
    m = tmp_path / MODULE
    (m / "spec").mkdir(parents=True)
    shutil.copy(REPO / "modules" / MODULE / "spec" / "README.md", m / "spec" / "README.md")
    shutil.copy(REPO / "modules" / MODULE / "vocab.yaml", m / "vocab.yaml")
    return m


def run(folder: Path):
    vocab, bad = load_vocab(folder / "vocab.yaml", MODULE)
    assert vocab is not None and not bad
    raw = yaml.safe_load((folder / "vocab.yaml").read_text())
    return check_heritability_table(folder, MODULE, vocab, raw)


def failures(folder: Path) -> list[tuple[str, str]]:
    return [(f.where, f.detail) for f in run(folder) if f.kind is Kind.RULE]


def readme(folder: Path) -> str:
    return (folder / "spec" / "README.md").read_text()


def write(folder: Path, text: str) -> None:
    (folder / "spec" / "README.md").write_text(text, encoding="utf-8")


def section_text(folder: Path) -> str:
    """Only the heritability section: the README holds other tables whose rows start with the same words."""
    return readme(folder).split("## How heritable is it", 1)[1].split("\n## ", 1)[0]


def edit_section(folder: Path, old: str, new: str) -> None:
    before = section_text(folder)
    assert old in before, old
    write(folder, readme(folder).replace(before, before.replace(old, new)))


def test_the_real_table_matches_its_vocabulary(folder: Path) -> None:
    assert failures(folder) == []
    checked = {f.where for f in run(folder) if f.kind is Kind.ROW}
    sections = {v["category"] for v in yaml.safe_load((folder / "vocab.yaml").read_text())["groups"].values()
                if v.get("category")}
    assert checked == sections  # every section the vocabulary reports was checked


def test_a_figure_the_table_does_not_state_fails(folder: Path) -> None:
    v = yaml.safe_load((folder / "vocab.yaml").read_text())
    entry = next(h for h in v["heritability"] if h["trait"] == "otosclerosis")
    entry["value"] = "0.55–0.65"  # the vocabulary moves and the README does not
    (folder / "vocab.yaml").write_text(yaml.safe_dump(v, sort_keys=False, allow_unicode=True))
    bad = failures(folder)
    assert len(bad) == 1 and "55, 65" in bad[0][1] and "otosclerosis" in bad[0][1]


def test_a_section_with_no_row_fails(folder: Path) -> None:
    v = yaml.safe_load((folder / "vocab.yaml").read_text())
    section = v["groups"]["vertigo_lead"]["category"]
    row = next(ln for ln in section_text(folder).splitlines() if ln.startswith(f"| {section} "))
    edit_section(folder, row + "\n", "")
    bad = failures(folder)
    assert [w for w, _ in bad] == [section] and "no row for it" in bad[0][1]


def test_a_row_for_a_section_no_group_reports_fails(folder: Path) -> None:
    edit_section(folder, "| Keratoconus |", "| Keratoconus of the left elbow |")
    bad = dict(failures(folder))
    assert "the table has a row for a section no group of vocab.yaml reports" in bad["Keratoconus of the left elbow"]
    assert "no row for it" in bad["Keratoconus"]


def test_a_section_the_vocabulary_gives_no_figure_must_say_so(folder: Path) -> None:
    v = yaml.safe_load((folder / "vocab.yaml").read_text())
    section = v["groups"]["keratoconus_lead"]["category"]
    assert "keratoconus_lead" in v["heritability_unknown"]
    row = next(ln for ln in section_text(folder).splitlines() if ln.startswith(f"| {section} "))
    edit_section(folder, row, row.replace("not yet found", "about 50 %"))
    bad = dict(failures(folder))
    assert "says neither 'not yet found' nor 'not applicable'" in bad[section]


def test_a_section_whose_question_does_not_apply_may_say_not_applicable(folder: Path) -> None:
    """A section reading one person's tested pair of gene versions has no population figure to find, so the row
    says the question does not apply rather than that nobody has looked yet (the curator, 2026-12-22)."""
    v = yaml.safe_load((folder / "vocab.yaml").read_text())
    section = v["groups"]["keratoconus_lead"]["category"]
    row = next(ln for ln in section_text(folder).splitlines() if ln.startswith(f"| {section} "))
    edit_section(folder, row, row.replace("not yet found", "not applicable"))
    assert "not yet found" not in next(
        ln for ln in section_text(folder).splitlines() if ln.startswith(f"| {section} "))
    assert failures(folder) == []


def test_a_rounded_share_is_accepted(folder: Path) -> None:
    """0.425 is written "about 43 %": the check compares numbers, not strings."""
    assert any("0.425" == str(h.get("value")) for h in yaml.safe_load((folder / "vocab.yaml").read_text())["heritability"])
    assert "42.5" not in readme(folder)
    assert failures(folder) == []


def test_the_note_a_generator_would_have_deleted_is_untouched(folder: Path) -> None:
    """The check never writes, so the limitation that a regeneration once dropped cannot be lost to it."""
    before = readme(folder)
    assert "no figure was found for corneal resistance factor" in before
    run(folder)
    assert readme(folder) == before


def test_a_readme_without_the_table_is_unknown_not_a_pass(folder: Path) -> None:
    write(folder, re.sub(r"## How heritable is it.*?(?=\n## )", "", readme(folder), flags=re.S))
    found = run(folder)
    assert [f.kind for f in found] == [Kind.UNVERIFIED]
    assert "cannot be checked" in found[0].detail


def test_a_module_with_no_readme_is_not_checked(tmp_path: Path) -> None:
    (tmp_path / "spec").mkdir()
    shutil.copy(REPO / "modules" / MODULE / "vocab.yaml", tmp_path / "vocab.yaml")
    assert run(tmp_path) == []
