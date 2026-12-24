"""The reference base read from an assembly on this machine (RM48), and the non-human route of `check alleles`.

The fixture is a real gzipped FASTA and a real NCBI-shaped assembly report, and every expected base is taken from
the fixture's own sequence at run time rather than written out by hand.
"""

from __future__ import annotations

import gzip
import textwrap
from pathlib import Path

import pytest
import yaml

from just_dna_curation.alleles import check_alleles, module_build, non_human_findings
from just_dna_curation.assembly import assemblies_root, bases_at, builds, contig_accession
from just_dna_curation.check import Kind

# a deterministic sequence long enough to cross several lines of the file
SEQ3 = ("ACGTTGCAAG" "CCTTAGGCTA" "TTACGGCATC" "GAGCTAACGT" "TTGCACGATA") * 5   # 250 bases
SEQ1 = ("GGGCCCTTTA" * 12)                                                      # 120 bases, another contig


def _write_build(folder: Path, assembly_name: str, contigs: dict[str, tuple[str, str]]) -> None:
    """A build as NCBI publishes one: a gzipped sequence and a report naming the assembly and placing its contigs.
    `contigs` maps the assigned molecule (`3`) to its RefSeq accession and its sequence."""
    folder.mkdir(parents=True)
    with gzip.open(folder / "GCF_000000000.1_x_genomic.fna.gz", "wt") as fh:
        for molecule, (accession, seq) in contigs.items():
            fh.write(f">{accession} Fixture chromosome {molecule}\n")
            fh.write("\n".join(textwrap.wrap(seq, 60)) + "\n")
    lines = [f"# Assembly name:  {assembly_name}", "# Organism name:  fixture", "#"]
    lines += ["\t".join(["# Sequence-Name", "Sequence-Role", "Assigned-Molecule",
                         "Assigned-Molecule-Location/Type", "GenBank-Accn", "Relationship", "RefSeq-Accn",
                         "Assembly-Unit", "Sequence-Length", "UCSC-style-name"])]
    for molecule, (accession, seq) in contigs.items():
        lines.append("\t".join([f"chr{molecule}", "assembled-molecule", molecule, "Chromosome",
                                f"CM00000{molecule}.1", "=", accession, "Primary Assembly", str(len(seq)), "na"]))
    (folder / "GCF_000000000.1_x_assembly_report.txt").write_text("\n".join(lines) + "\n")


@pytest.fixture()
def assemblies(tmp_path: Path) -> Path:
    root = tmp_path / "assemblies"
    # the folder is named nothing like the assembly, so a build matched by folder name would fail here
    _write_build(root / "some_folder", "CanFam3.1", {"3": ("NC_006585.3", SEQ3), "1": ("NC_006583.3", SEQ1)})
    return root


def test_a_build_is_known_by_the_name_its_report_states_not_its_folder(assemblies: Path) -> None:
    found = builds(assemblies)
    assert set(found) == {"CanFam3.1"}
    assert found["CanFam3.1"].sequence.name.endswith("_genomic.fna.gz")


def test_a_folder_missing_either_file_is_left_out_rather_than_guessed(assemblies: Path, tmp_path: Path) -> None:
    (assemblies / "half").mkdir()
    (assemblies / "half" / "GCF_1_x_assembly_report.txt").write_text("# Assembly name:  Felis_catus_9.0\n")
    assert set(builds(assemblies)) == {"CanFam3.1"}


def test_a_chromosome_is_mapped_to_the_name_the_sequence_goes_by(assemblies: Path) -> None:
    report = builds(assemblies)["CanFam3.1"].report
    assert contig_accession(report, "3") == "NC_006585.3"
    assert contig_accession(report, "chr3") == "NC_006585.3"
    assert contig_accession(report, "31") is None  # a chromosome this build does not place


def test_every_asked_base_comes_back_and_matches_the_fixture(assemblies: Path) -> None:
    sequence = builds(assemblies)["CanFam3.1"].sequence
    asked = {1, 59, 60, 61, 120, 137, len(SEQ3)}  # the ends of lines, where an off-by-one would show
    got = bases_at(sequence, "NC_006585.3", asked)
    assert got == {p: SEQ3[p - 1] for p in asked}


def test_a_position_past_the_end_is_absent_rather_than_guessed(assemblies: Path) -> None:
    sequence = builds(assemblies)["CanFam3.1"].sequence
    got = bases_at(sequence, "NC_006585.3", {10, len(SEQ3) + 1})
    assert got == {10: SEQ3[9]}


def test_the_contigs_do_not_bleed_into_one_another(assemblies: Path) -> None:
    sequence = builds(assemblies)["CanFam3.1"].sequence
    assert bases_at(sequence, "NC_006583.3", {5}) == {5: SEQ1[4]}
    assert bases_at(sequence, "NC_000000.1", {5}) == {}  # a contig the file does not hold


# ---------------------------------------------------------------------------------------------------------------
# the route through check alleles

def _module(root: Path, name: str, build: str, stems: list[str]) -> Path:
    d = root / "modules" / name
    (d / "rows").mkdir(parents=True)
    (d / "spec").mkdir()
    (d / "spec" / "module_spec.yaml").write_text(yaml.safe_dump({"genome_build": build}))
    (d / "vocab.yaml").write_text("{}\n")
    for stem in stems:
        (d / "rows" / f"{stem}.yaml").write_text(yaml.safe_dump({"rsid": stem}))
    return d


def _check(root: Path, name: str) -> list:
    def refuse(_url: str) -> bytes:  # the human route must not be taken for a non-human module
        raise AssertionError("check alleles asked Ensembl about a module of another species")
    return check_alleles(root, [name], root / "cache", refuse)


def test_a_row_whose_reference_base_is_the_assemblys_passes(tmp_path: Path, assemblies: Path,
                                                            monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    pos = 137
    _module(tmp_path, "dog", "CanFam3.1", [f"3-{pos}-{SEQ3[pos - 1]}-T"])
    found = _check(tmp_path, "dog")
    assert [f.kind for f in found] == [Kind.ROW]


def test_a_row_whose_reference_base_is_not_the_assemblys_is_a_failure_naming_both(
        tmp_path: Path, assemblies: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    pos = 137
    wrong = "A" if SEQ3[pos - 1] != "A" else "C"
    _module(tmp_path, "dog", "CanFam3.1", [f"3-{pos}-{wrong}-T"])
    rules = [f for f in _check(tmp_path, "dog") if f.kind is Kind.RULE]
    assert len(rules) == 1
    assert wrong in rules[0].detail and SEQ3[pos - 1] in rules[0].detail


def test_with_no_assemblies_configured_the_answer_is_unknown_once(tmp_path: Path,
                                                                  monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CURATION_ASSEMBLIES", raising=False)
    _module(tmp_path, "dog", "CanFam3.1", ["3-137-A-T", "3-50-C-G"])
    found = _check(tmp_path, "dog")
    unknown = [f for f in found if f.kind is Kind.NO_REFERENCE]
    assert len(unknown) == 1 and "2 row(s)" in unknown[0].detail
    assert len([f for f in found if f.kind is Kind.ROW]) == 2  # the rows are still counted as read
    assert not [f for f in found if f.kind is Kind.RULE]       # and nothing passes or fails


def test_a_build_nobody_holds_is_unknown_and_says_what_is_held(tmp_path: Path, assemblies: Path,
                                                               monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    _module(tmp_path, "cat", "Felis_catus_9.0", ["A1-10-A-T"])
    unknown = [f for f in _check(tmp_path, "cat") if f.kind is Kind.NO_REFERENCE]
    assert len(unknown) == 1 and "CanFam3.1" in unknown[0].detail


def test_a_chromosome_the_build_does_not_place_is_unknown_rather_than_a_failure(
        tmp_path: Path, assemblies: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    _module(tmp_path, "dog", "CanFam3.1", ["31-10-A-T"])
    found = _check(tmp_path, "dog")
    assert [f.kind for f in found if f.kind is not Kind.ROW] == [Kind.NO_REFERENCE]
    assert "31" in [f for f in found if f.kind is Kind.NO_REFERENCE][0].detail


def test_a_human_module_still_takes_the_human_route(tmp_path: Path, assemblies: Path,
                                                    monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    _module(tmp_path, "human", "GRCh38", ["rs1234"])
    asked: list[str] = []

    def get(url: str) -> bytes:
        asked.append(url)
        raise OSError("no network in a test")

    found = check_alleles(tmp_path, ["human"], tmp_path / "cache", get)
    assert asked, "a human module must still be asked of the human record"
    assert [f.kind for f in found] == [Kind.NO_RECORD]


def test_the_build_is_read_from_the_spec(tmp_path: Path) -> None:
    d = _module(tmp_path, "dog", "CanFam3.1", [])
    assert module_build(d) == "CanFam3.1"
    assert module_build(tmp_path / "modules" / "nothing") is None


def test_the_variable_naming_no_directory_is_unknown_rather_than_another_place(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(tmp_path / "not_here"))
    assert assemblies_root() is None


def test_rows_are_checked_in_one_pass_over_the_sequence(assemblies: Path, tmp_path: Path,
                                                        monkeypatch: pytest.MonkeyPatch) -> None:
    # three rows on one chromosome must open the sequence once, not once per row: these files are hundreds of
    # megabytes, and a read per row is the difference between seconds and an hour
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    import just_dna_curation.alleles as mod
    opened: list[str] = []
    real = mod.bases_at
    monkeypatch.setattr(mod, "bases_at", lambda seq, acc, pos: (opened.append(acc), real(seq, acc, pos))[1])
    d = _module(tmp_path, "dog", "CanFam3.1", [f"3-{p}-{SEQ3[p - 1]}-T" for p in (10, 137, 200)])
    found = non_human_findings(d, "dog", "CanFam3.1", assemblies)
    assert opened == ["NC_006585.3"]
    assert not [f for f in found if f.kind is not Kind.ROW]
