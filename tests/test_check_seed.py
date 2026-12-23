"""`curate check seed`: a frozen seed against the pull it came from, cell by cell.

The fixture is a real git repository with a real commit standing for the pull, and every expected value is read
from the fixture at run time: the check reads the pull through `git show`, so a test that faked the commit would
test nothing that runs in anger."""

from __future__ import annotations

import csv
import subprocess
from pathlib import Path

import pytest

from just_dna_curation.check import Kind, exit_code
from just_dna_curation.seed_check import DECLARED, DECLARED_HEADER, PULL_RECORD, check_seed, write_cells, read_declarations

MODULE = "panel_module"
PULL_HAPLOTYPES = (
    "haplotype_name,rsid,chrom,start,ref,allele,gene,requires_callable\r\n"
    "*1,rs1,12,21176804,,T,SLCO1B1,\r\n"
    "*5,rs4149056,12,21178615,,C,SLCO1B1,\r\n"
    "*15,rs2306283,12,21176804,,G,SLCO1B1,\r\n"
)
PULL_ALLELE_FUNCTION = (
    "gene,allele,activity_value,function_status,suballele,copy_number,sv_type,hybrid_orientation\r\n"
    "SLCO1B1,*1,1.0,Normal Function,,,,\r\n"
    "SLCO1B1,*5,0.0,Poor Function,,,,\r\n"
)


def _git(tree: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(tree), *args], check=True, capture_output=True)


@pytest.fixture()
def tree(tmp_path: Path) -> Path:
    """A repository holding one module whose spec tables were committed (the pull), then frozen into seed/."""
    module = tmp_path / "modules" / MODULE
    (module / "spec").mkdir(parents=True)
    (module / "spec" / "haplotypes.csv").write_text(PULL_HAPLOTYPES, newline="")
    (module / "spec" / "allele_function.csv").write_text(PULL_ALLELE_FUNCTION, newline="")
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "config", "user.email", "seat@example.invalid")
    _git(tmp_path, "config", "user.name", "seat")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-qm", "the pull")
    commit = subprocess.run(["git", "-C", str(tmp_path), "rev-parse", "HEAD"],
                            check=True, capture_output=True, text=True).stdout.strip()
    seed = module / "seed"
    seed.mkdir()
    for name in ("haplotypes.csv", "allele_function.csv"):
        (seed / name).write_bytes((module / "spec" / name).read_bytes())
    (seed / PULL_RECORD).write_text(
        '{"registry": "https://registry.invalid", "namespace": "ns", "name": "m", "version": "0.1.0", '
        f'"commit": "{commit}"}}')
    return tmp_path


def _write(path: Path, text: str) -> None:
    path.write_text(text, newline="")


def kinds(findings) -> dict[str, int]:
    out: dict[str, int] = {}
    for f in findings:
        out[f.kind.value] = out.get(f.kind.value, 0) + 1
    return out


def test_a_seed_still_holding_the_pulls_words_has_no_differing_cell(tree: Path) -> None:
    findings, cells = check_seed(tree, [MODULE])
    assert cells == []
    assert kinds(findings) == {Kind.SEED_TABLE.value: 2}
    assert exit_code(findings) == 0


def test_a_cell_we_rewrote_is_named_with_its_key_its_column_and_both_values(tree: Path) -> None:
    seed = tree / "modules" / MODULE / "seed" / "allele_function.csv"
    _write(seed, PULL_ALLELE_FUNCTION.replace("Poor Function", "Decreased Function"))
    findings, cells = check_seed(tree, [MODULE])
    assert len(cells) == 1
    cell = cells[0][1]
    assert (cell.table, cell.key, cell.column) == ("allele_function.csv", "SLCO1B1|*5", "function_status")
    assert (cell.pull, cell.seed) == ("Poor Function", "Decreased Function")
    assert kinds(findings)[Kind.SEED_UNDECLARED.value] == 1
    # unknown, never a failure: nothing here can tell a rewrite made on purpose from a value filled by guesswork
    assert exit_code(findings) == 4


def test_a_declaration_says_whose_words_the_cell_holds_and_the_check_then_passes(tree: Path) -> None:
    module_seed = tree / "modules" / MODULE / "seed"
    _write(module_seed / "allele_function.csv", PULL_ALLELE_FUNCTION.replace("Poor Function", "Decreased Function"))
    (module_seed / DECLARED).write_text(
        ",".join(DECLARED_HEADER) + "\n"
        "allele_function.csv,SLCO1B1|*5,function_status,ours,D99: our reading of the function call\n")
    findings, _ = check_seed(tree, [MODULE])
    assert kinds(findings) == {Kind.SEED_TABLE.value: 2, Kind.SEED_OURS.value: 1}
    assert exit_code(findings) == 0
    declared = next(f for f in findings if f.kind is Kind.SEED_OURS)
    assert "D99: our reading of the function call" in declared.detail


def test_a_declaration_of_a_whole_column_covers_every_row_of_it(tree: Path) -> None:
    module_seed = tree / "modules" / MODULE / "seed"
    _write(module_seed / "allele_function.csv",
           PULL_ALLELE_FUNCTION.replace("Normal Function", "Normal").replace("Poor Function", "Poor"))
    (module_seed / DECLARED).write_text(
        ",".join(DECLARED_HEADER) + "\n"
        "allele_function.csv,*,function_status,ours,D99: shortened for a reader\n")
    findings, cells = check_seed(tree, [MODULE])
    assert len(cells) == 2
    assert kinds(findings)[Kind.SEED_OURS.value] == 2
    assert Kind.SEED_UNDECLARED.value not in kinds(findings)


def test_a_declaration_matching_no_difference_is_said_rather_than_left_looking_used(tree: Path) -> None:
    module_seed = tree / "modules" / MODULE / "seed"
    (module_seed / DECLARED).write_text(
        ",".join(DECLARED_HEADER) + "\n"
        "allele_function.csv,SLCO1B1|*5,function_status,ours,D99: a difference that is no longer there\n")
    findings, _ = check_seed(tree, [MODULE])
    assert kinds(findings)[Kind.STALE_DECLARATION.value] == 1
    assert exit_code(findings) == 0  # a stale declaration is a warning: it claims nothing the seed holds


def test_a_declaration_whose_whose_is_not_ours_is_malformed_rather_than_ignored(tree: Path) -> None:
    (tree / "modules" / MODULE / "seed" / DECLARED).write_text(
        ",".join(DECLARED_HEADER) + "\nallele_function.csv,*,function_status,the panel,because\n")
    findings, _ = check_seed(tree, [MODULE])
    assert kinds(findings)[Kind.MALFORMED.value] == 1
    assert exit_code(findings) == 1


def test_a_column_the_seed_added_shows_the_cells_it_filled_and_not_the_ones_it_left_empty(tree: Path) -> None:
    # requires_callable is empty in the pull on all three lines; we fill one of them
    seed = tree / "modules" / MODULE / "seed" / "haplotypes.csv"
    _write(seed, PULL_HAPLOTYPES.replace("12,21178615,,C,SLCO1B1,\r\n", "12,21178615,,C,SLCO1B1,False\r\n"))
    _, cells = check_seed(tree, [MODULE])
    assert [(c.key, c.column, c.pull, c.seed) for _, c in cells] == [
        ("SLCO1B1|*5|12|21178615", "requires_callable", "", "False")]


def test_a_row_on_one_side_only_is_a_row_rather_than_every_cell_of_it(tree: Path) -> None:
    seed = tree / "modules" / MODULE / "seed" / "haplotypes.csv"
    _write(seed, PULL_HAPLOTYPES + "*37,rs9999,12,21176900,,A,SLCO1B1,\r\n")
    _, cells = check_seed(tree, [MODULE])
    assert [(c.key, c.column, c.seed) for _, c in cells] == [
        ("SLCO1B1|*37|12|21176900", "(row)", "the seed holds it")]


def test_a_row_the_pull_had_and_the_seed_dropped_is_named_as_the_pulls(tree: Path) -> None:
    seed = tree / "modules" / MODULE / "seed" / "haplotypes.csv"
    _write(seed, PULL_HAPLOTYPES.replace("*15,rs2306283,12,21176804,,G,SLCO1B1,\r\n", ""))
    _, cells = check_seed(tree, [MODULE])
    assert [(c.key, c.column, c.pull) for _, c in cells] == [
        ("SLCO1B1|*15|12|21176804", "(row)", "the pull holds it")]


def test_two_lines_sharing_a_key_pair_in_file_order_rather_than_reading_as_four_differences(tree: Path) -> None:
    twice = PULL_HAPLOTYPES + "*1,rs2,12,21176804,,A,SLCO1B1,\r\n"  # a second line under the same gene and position
    module = tree / "modules" / MODULE
    _write(module / "spec" / "haplotypes.csv", twice)
    _git(tree, "add", "-A")
    _git(tree, "commit", "-qm", "the pull, with a locus of two lines")
    commit = subprocess.run(["git", "-C", str(tree), "rev-parse", "HEAD"],
                            check=True, capture_output=True, text=True).stdout.strip()
    record = module / "seed" / PULL_RECORD
    record.write_text(record.read_text().replace(record.read_text().split('"commit": "')[1].split('"')[0], commit))
    _write(module / "seed" / "haplotypes.csv", twice.replace(",,A,SLCO1B1,", ",,G,SLCO1B1,"))
    _, cells = check_seed(tree, [MODULE])
    assert [(c.key, c.column, c.pull, c.seed) for _, c in cells] == [
        ("SLCO1B1|*1|12|21176804", "allele", "A", "G")]


def test_a_module_that_records_no_pull_says_so_and_compares_nothing(tree: Path) -> None:
    (tree / "modules" / MODULE / "seed" / PULL_RECORD).unlink()
    findings, cells = check_seed(tree, [MODULE])
    assert cells == []
    assert kinds(findings) == {Kind.NO_PULL.value: 1}
    assert exit_code(findings) == 4  # unknown, never a pass: nothing was compared
    assert PULL_RECORD in findings[0].detail


def test_a_pull_record_missing_its_commit_is_unknown_rather_than_read_as_far_as_it_goes(tree: Path) -> None:
    (tree / "modules" / MODULE / "seed" / PULL_RECORD).write_text(
        '{"registry": "r", "namespace": "ns", "name": "m", "version": "0.1.0"}')
    findings, _ = check_seed(tree, [MODULE])
    assert kinds(findings) == {Kind.NO_PULL.value: 1}
    assert "commit" in findings[0].detail


def test_a_commit_this_clone_does_not_hold_leaves_the_table_uncompared(tree: Path) -> None:
    (tree / "modules" / MODULE / "seed" / PULL_RECORD).write_text(
        '{"registry": "r", "namespace": "ns", "name": "m", "version": "0.1.0", '
        '"commit": "0123456789012345678901234567890123456789"}')
    findings, cells = check_seed(tree, [MODULE])
    assert cells == []
    assert kinds(findings) == {Kind.NO_PULL.value: 2}  # one per frozen table, each naming the file it wanted
    assert exit_code(findings) == 4


def test_the_listing_carries_whole_values_and_says_unknown_where_nothing_declares_the_cell(tree: Path, tmp_path: Path) -> None:
    long_text = "a reader's sentence without a comma in it " * 8  # a comma would need quoting in the fixture
    _write(tree / "modules" / MODULE / "seed" / "allele_function.csv",
           PULL_ALLELE_FUNCTION.replace("Poor Function", long_text))
    _, cells = check_seed(tree, [MODULE])
    out = tmp_path / "cells.csv"
    declarations = {MODULE: read_declarations(tree / "modules" / MODULE / "seed")[0]}
    write_cells(out, cells, declarations)
    rows = list(csv.DictReader(out.open(newline="")))
    assert [r["whose"] for r in rows] == ["unknown"]
    assert rows[0]["seed"] == long_text  # the terminal line shortens it; the listing never does
    assert rows[0]["pull"] == "Poor Function"


def test_a_pull_record_left_without_a_commit_is_read_from_the_commit_that_added_it(tree: Path) -> None:
    """RM33: `curate pull` cannot know the commit it will land in, so it writes none rather than guessing one.
    The commit that added the record is that commit, and git holds it, so nobody has to remember it."""
    record = tree / "modules" / MODULE / "seed" / PULL_RECORD
    record.write_text('{"registry": "r", "namespace": "ns", "name": "m", "version": "0.1.0", "commit": ""}')
    _git(tree, "add", "-A")
    _git(tree, "commit", "-qm", "the seed, frozen")
    added = subprocess.run(["git", "-C", str(tree), "log", "--diff-filter=A", "-1", "--format=%H", "--",
                            f"modules/{MODULE}/seed/{PULL_RECORD}"],
                           check=True, capture_output=True, text=True).stdout.strip()
    findings, cells = check_seed(tree, [MODULE])
    assert cells == []
    assert Kind.NO_PULL.value not in kinds(findings)
    assert any(added[:8] in f.where or added[:8] in (f.detail or "") for f in findings), \
        "the resolved commit is shown, so a reader can see which pull was compared against"
