"""The reference base read from an assembly on this machine (RM48), and the non-human route of `check alleles`.

The fixture is a real gzipped FASTA and a real NCBI-shaped assembly report, and every expected base is taken from
the fixture's own sequence at run time rather than written out by hand.
"""

from __future__ import annotations

import gzip
import textwrap
from typing import Callable
from pathlib import Path

import pytest
import yaml

from just_dna_curation.alleles import check_alleles, indel_findings, module_build, non_human_findings, rows_build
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
    _write_build(root / "some_folder", "FixtureAsm1.0", {"3": ("NC_006585.3", SEQ3), "1": ("NC_006583.3", SEQ1)})
    return root


def test_a_build_is_known_by_the_name_its_report_states_not_its_folder(assemblies: Path) -> None:
    found = builds(assemblies)
    assert set(found) == {"FixtureAsm1.0"}
    assert found["FixtureAsm1.0"].sequence.name.endswith("_genomic.fna.gz")


def test_a_folder_missing_either_file_is_left_out_rather_than_guessed(assemblies: Path, tmp_path: Path) -> None:
    (assemblies / "half").mkdir()
    (assemblies / "half" / "GCF_1_x_assembly_report.txt").write_text("# Assembly name:  Felis_catus_9.0\n")
    assert set(builds(assemblies)) == {"FixtureAsm1.0"}


def test_a_chromosome_is_mapped_to_the_name_the_sequence_goes_by(assemblies: Path) -> None:
    report = builds(assemblies)["FixtureAsm1.0"].report
    assert contig_accession(report, "3") == "NC_006585.3"
    assert contig_accession(report, "chr3") == "NC_006585.3"
    assert contig_accession(report, "31") is None  # a chromosome this build does not place


def test_every_asked_base_comes_back_and_matches_the_fixture(assemblies: Path) -> None:
    sequence = builds(assemblies)["FixtureAsm1.0"].sequence
    asked = {1, 59, 60, 61, 120, 137, len(SEQ3)}  # the ends of lines, where an off-by-one would show
    got = bases_at(sequence, "NC_006585.3", asked)
    assert got == {p: SEQ3[p - 1] for p in asked}


def test_a_position_past_the_end_is_absent_rather_than_guessed(assemblies: Path) -> None:
    sequence = builds(assemblies)["FixtureAsm1.0"].sequence
    got = bases_at(sequence, "NC_006585.3", {10, len(SEQ3) + 1})
    assert got == {10: SEQ3[9]}


def test_the_contigs_do_not_bleed_into_one_another(assemblies: Path) -> None:
    sequence = builds(assemblies)["FixtureAsm1.0"].sequence
    assert bases_at(sequence, "NC_006583.3", {5}) == {5: SEQ1[4]}
    assert bases_at(sequence, "NC_000000.1", {5}) == {}  # a contig the file does not hold


# ---------------------------------------------------------------------------------------------------------------
# the route through check alleles

def _module(root: Path, name: str, build: str, stems: list[str], species: int | None = None) -> Path:
    d = root / "modules" / name
    (d / "rows").mkdir(parents=True)
    (d / "spec").mkdir()
    spec = {"genome_build": build} | ({"species": species} if species else {})
    (d / "spec" / "module_spec.yaml").write_text(yaml.safe_dump(spec))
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
    _module(tmp_path, "dog", "FixtureAsm1.0", [f"3-{pos}-{SEQ3[pos - 1]}-T"])
    found = _check(tmp_path, "dog")
    assert [f.kind for f in found] == [Kind.ROW]


def test_a_row_whose_reference_base_is_not_the_assemblys_is_a_failure_naming_both(
        tmp_path: Path, assemblies: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    pos = 137
    wrong = "A" if SEQ3[pos - 1] != "A" else "C"
    _module(tmp_path, "dog", "FixtureAsm1.0", [f"3-{pos}-{wrong}-T"])
    rules = [f for f in _check(tmp_path, "dog") if f.kind is Kind.RULE]
    assert len(rules) == 1
    assert wrong in rules[0].detail and SEQ3[pos - 1] in rules[0].detail


def test_with_no_assemblies_configured_the_answer_is_unknown_once(tmp_path: Path,
                                                                  monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CURATION_ASSEMBLIES", raising=False)
    _module(tmp_path, "dog", "FixtureAsm1.0", ["3-137-A-T", "3-50-C-G"])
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
    assert len(unknown) == 1 and "FixtureAsm1.0" in unknown[0].detail


def test_a_chromosome_the_build_does_not_place_is_unknown_rather_than_a_failure(
        tmp_path: Path, assemblies: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    _module(tmp_path, "dog", "FixtureAsm1.0", ["31-10-A-T"])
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


def _publishes_elsewhere(root: Path, stems: list[str]) -> Path:
    """A module whose spec publishes on an assembly this machine does not hold, its rows standing on the fixture's."""
    d = _module(root, "dog", "NewerAsm2.0", stems)
    (d / "vocab.yaml").write_text(yaml.safe_dump({"rows_genome_build": "FixtureAsm1.0"}))
    return d


def test_the_rows_stand_on_the_vocabularys_build_where_it_names_one(tmp_path: Path) -> None:
    d = _publishes_elsewhere(tmp_path, [])
    assert (module_build(d), rows_build(d)) == ("NewerAsm2.0", "FixtureAsm1.0")
    plain = _module(tmp_path, "cat", "FixtureAsm1.0", [])
    assert rows_build(plain) == module_build(plain) == "FixtureAsm1.0"
    assert rows_build(tmp_path / "modules" / "nothing") is None


def test_a_row_is_held_against_the_build_it_stands_on_not_the_one_the_spec_publishes_on(
        tmp_path: Path, assemblies: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    right, other = 137, 150
    wrong = "A" if SEQ3[other - 1] != "A" else "C"
    _publishes_elsewhere(tmp_path, [f"3-{right}-{SEQ3[right - 1]}-T", f"3-{other}-{wrong}-T"])
    found = _check(tmp_path, "dog")
    # read on the fixture: the right base passes and the wrong one fails; "no such build" would be the old answer
    assert Kind.NO_REFERENCE not in [f.kind for f in found]
    assert [f.path.stem.split("-")[1] for f in found if f.kind is Kind.RULE] == [str(other)]


def test_an_indel_row_is_held_against_the_build_it_stands_on(tmp_path: Path, assemblies: Path,
                                                             monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    pos = 137
    _publishes_elsewhere(tmp_path, [f"3-{pos}-{SEQ3[pos - 1:pos + 1]}-{SEQ3[pos - 1]}"])
    found = [f for f in indel_findings(tmp_path, ["dog"], None, None) if f.kind is not Kind.ROW]
    # whatever it says of the spelling, it read the fixture: "NewerAsm2.0 is not held" would be the old answer
    assert not [f for f in found if "NewerAsm2.0" in f.detail]
    assert Kind.NO_REFERENCE not in [f.kind for f in found]


def test_the_build_is_read_from_the_spec(tmp_path: Path) -> None:
    d = _module(tmp_path, "dog", "FixtureAsm1.0", [])
    assert module_build(d) == "FixtureAsm1.0"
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
    import just_dna_curation.assembly as mod
    opened: list[Path] = []
    real = mod.gzip.open
    monkeypatch.setattr(mod.gzip, "open", lambda *a, **k: opened.append(a[0]) or real(*a, **k))
    d = _module(tmp_path, "dog", "FixtureAsm1.0", [f"3-{p}-{SEQ3[p - 1]}-T" for p in (10, 137, 200)])
    found = non_human_findings(d, "dog", "FixtureAsm1.0", assemblies)
    assert opened == [builds(assemblies)["FixtureAsm1.0"].sequence]
    assert not [f for f in found if f.kind is not Kind.ROW]


# ---------------------------------------------------------------------------------------------------------------
# the species' own record for a row's site (RM48): no network in any of these; `get` is given by the test

def _cat_build(assemblies: Path) -> None:
    """A second build on disk, named as the one Ensembl keys its cat records on, so no lift is needed."""
    _write_build(assemblies / "cat_folder", "Felis_catus_9.0", {"A1": ("NC_058368.1", SEQ3)})


def _answer(records: list[dict]) -> Callable[[str], bytes]:
    import json
    def get(_url: str) -> bytes:
        return json.dumps(records).encode()
    return get


def test_a_record_with_the_rows_pair_is_reported_with_its_name(tmp_path: Path, assemblies: Path,
                                                               monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    _cat_build(assemblies)
    pos, ref = 137, SEQ3[136]
    alt = "T" if ref != "T" else "A"
    d = _module(tmp_path, "cat", "Felis_catus_9.0", [f"A1-{pos}-{ref}-{alt}"], species=9685)
    get = _answer([{"id": "rs999", "alleles": [ref, alt], "consequence_type": "missense_variant",
                    "source": "EVA", "start": pos}])
    found = check_alleles(tmp_path, ["cat"], tmp_path / "cache", get)
    computed = [f for f in found if f.kind is Kind.COMPUTED]
    assert len(computed) == 1
    assert "rs999" in computed[0].detail and "EVA" in computed[0].detail and "missense" in computed[0].detail


def test_records_at_the_site_that_do_not_carry_the_pair_are_said_so_rather_than_claimed(
        tmp_path: Path, assemblies: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    _cat_build(assemblies)
    pos, ref = 137, SEQ3[136]
    alt = "T" if ref != "T" else "A"
    other = "C" if ref != "C" and alt != "C" else "G"
    d = _module(tmp_path, "cat", "Felis_catus_9.0", [f"A1-{pos}-{ref}-{alt}"], species=9685)
    get = _answer([{"id": "rs111", "alleles": [ref, other], "consequence_type": "intron_variant",
                    "source": "EVA", "start": pos}])
    computed = [f for f in check_alleles(tmp_path, ["cat"], tmp_path / "cache", get) if f.kind is Kind.COMPUTED]
    assert len(computed) == 1 and "rs111" not in computed[0].detail
    assert "no record is this change" in computed[0].detail


def test_a_lookup_that_could_not_be_made_is_unknown_once(tmp_path: Path, assemblies: Path,
                                                         monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    _cat_build(assemblies)
    stems = [f"A1-{p}-{SEQ3[p - 1]}-T" for p in (10, 137)]
    _module(tmp_path, "cat", "Felis_catus_9.0", stems, species=9685)

    def get(_url: str) -> bytes:
        raise OSError("no network in a test")

    found = check_alleles(tmp_path, ["cat"], tmp_path / "cache", get)
    unknown = [f for f in found if f.kind is Kind.NO_REFERENCE]
    assert len(unknown) == 1 and "2 row(s)" in unknown[0].detail
    assert not [f for f in found if f.kind is Kind.COMPUTED]


def test_a_species_with_no_such_database_is_not_a_finding(tmp_path: Path, assemblies: Path,
                                                          monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    pos = 137
    _module(tmp_path, "bird", "FixtureAsm1.0", [f"3-{pos}-{SEQ3[pos - 1]}-T"], species=9031)

    def get(_url: str) -> bytes:
        raise AssertionError("a species Ensembl is not asked about must not be asked about")

    assert [f.kind for f in check_alleles(tmp_path, ["bird"], tmp_path / "cache", get)] == [Kind.ROW]


def test_a_lift_landing_on_another_base_is_refused_rather_than_used(tmp_path: Path, assemblies: Path,
                                                                    monkeypatch: pytest.MonkeyPatch) -> None:
    # the lesson of 2026-12-24: a lift returns a clean single mapping into the wrong assembly without complaining,
    # so the base at the destination is the guard, and a mismatch stops the lookup
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    _cat_build(assemblies)
    import just_dna_curation.species as sp
    monkeypatch.setattr(sp, "chain_for", lambda root, build, target: assemblies / "pretend.chain.gz")
    monkeypatch.setattr(sp, "lift", lambda chain, chrom, pos: ("A1", 11, "+"))   # 11 holds a different base than 10
    pos = 10
    assert SEQ3[10] != SEQ3[9], "the fixture must differ at those two places for this test to mean anything"
    _module(tmp_path, "cat", "FixtureAsm1.0", [f"3-{pos}-{SEQ3[pos - 1]}-T"], species=9685)

    def get(_url: str) -> bytes:
        raise AssertionError("a lift that failed its base check must not be followed by a lookup")

    found = check_alleles(tmp_path, ["cat"], tmp_path / "cache", get)
    refused = [f for f in found if f.kind is Kind.NO_REFERENCE]
    assert len(refused) == 1 and "the lift is not used" in refused[0].detail


def test_the_species_is_known_from_the_build_where_nothing_else_states_it(tmp_path: Path, assemblies: Path,
                                                                         monkeypatch: pytest.MonkeyPatch) -> None:
    # the pinned library names no assemblies and the spec cannot carry a species, so a dog module would otherwise
    # have no database to ask; our own table decides which one, and the answer is still checked by base and alleles
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(assemblies))
    _write_build(assemblies / "cat2", "Felis_catus_9.0", {"A1": ("NC_058368.1", SEQ3)})
    import just_dna_curation.cli as cli
    monkeypatch.setattr(cli, "assembly_taxon", lambda _build: None)
    pos, ref = 137, SEQ3[136]
    alt = "T" if ref != "T" else "A"
    _module(tmp_path, "cat", "Felis_catus_9.0", [f"A1-{pos}-{ref}-{alt}"])   # no species in the spec
    get = _answer([{"id": "rs777", "alleles": [ref, alt], "consequence_type": "missense_variant",
                    "source": "EVA", "start": pos}])
    computed = [f for f in check_alleles(tmp_path, ["cat"], tmp_path / "cache", get) if f.kind is Kind.COMPUTED]
    assert len(computed) == 1 and "rs777" in computed[0].detail


# ---------------------------------------------------------------------------------------------------------------
# an indel row in its canonical spelling (RM51)

def test_the_real_dog_case_normalises_to_what_a_caller_writes() -> None:
    """The row that started this: `14-13726595-TATCT-T` and the public file's `13726593 GCTAT>G` are one event,
    and only the leftmost spelling can ever match."""
    from just_dna_curation.assembly import left_aligned
    seq, lo = "TTTGCAAAGCTATCTGTCATGTTTCCAA", 13726585
    window = lambda s, e: seq[s - lo:e - lo + 1]
    assert left_aligned(window, 13726595, "TATCT", "T") == (13726593, "GCTAT", "G")
    assert left_aligned(window, 13726593, "GCTAT", "G") == (13726593, "GCTAT", "G")   # a fixed point


def test_a_substitution_is_left_exactly_as_it_is() -> None:
    from just_dna_curation.assembly import left_aligned
    seq, lo = "ACGTACGTACGT", 100
    window = lambda s, e: seq[s - lo:e - lo + 1]
    assert left_aligned(window, 104, "A", "G") == (104, "A", "G")


def test_letters_both_alleles_share_are_trimmed() -> None:
    from just_dna_curation.assembly import left_aligned
    seq, lo = "TTTTTTTTTTGGCC", 100
    window = lambda s, e: seq[s - lo:e - lo + 1]
    # CTT>CT is a one-letter deletion dressed up; it says nothing with its shared letters on
    at, ref, alt = left_aligned(window, 108, "CTT", "CT")
    assert len(ref) == 2 and len(alt) == 1


def test_a_shift_stops_where_the_sequence_cannot_be_read() -> None:
    # the window is deliberately short: the row may be shiftable further left, and the answer must not pretend
    from just_dna_curation.assembly import left_aligned
    seq, lo = "AAAAA", 100
    window = lambda s, e: seq[s - lo:e - lo + 1] if s >= lo else ""
    at, ref, alt = left_aligned(window, 102, "AA", "A")
    assert at >= lo and ref[0] == "A"


def test_a_patch_of_the_same_assembly_answers_for_it(assemblies: Path) -> None:
    """A patch adds scaffolds and never moves a primary chromosome's coordinates, so GRCh38.p14 answers for a
    module written on GRCh38. Anything looser would let GRCh37 answer for GRCh38."""
    from just_dna_curation.assembly import builds, held_as
    _write_build(assemblies / "human", "GRCh38.p14", {"1": ("NC_000001.11", SEQ1)})
    known = builds(assemblies)
    assert held_as(known, "GRCh38") is not None
    assert held_as(known, "GRCh38.p14") is not None
    assert held_as(known, "GRCh37") is None
    assert held_as(known, "GRCh3") is None


def test_a_contig_is_found_under_any_name_its_report_gives(assemblies: Path, tmp_path: Path) -> None:
    """One assembly ships under three naming conventions, and which one a file uses says where the file came
    from rather than which assembly it is. A file that is right there must not be unreadable over a name."""
    from just_dna_curation.assembly import bases_at, builds, contig_names
    build = builds(assemblies)["FixtureAsm1.0"]
    names = contig_names(build.report, "3")
    assert "NC_006585.3" in names
    # the sequence calls it NC_006585.3; asking with every name it may go by still reads it, in one pass
    assert bases_at(build.sequence, names + ["chr3"], {10}) == {10: SEQ3[9]}
    assert bases_at(build.sequence, ["chr3", "3"], {10}) == {}          # none of these is in this file


def test_one_pass_reads_what_one_pass_per_contig_reads(assemblies: Path) -> None:
    from just_dna_curation.assembly import bases_at, bases_in_one_pass, builds
    build = builds(assemblies)["FixtureAsm1.0"]
    asks = {"3": (["chr3", "NC_006585.3"], {1, 10, 70, 137, len(SEQ3), len(SEQ3) + 1, 0}),
            "1": (["NC_006583.3"], {5, 6}), "9": (["NC_000000.1"], {5})}
    want = {(key, p): b for key, (names, places) in asks.items() for p, b in bases_at(build.sequence, names, places).items()}
    assert bases_in_one_pass(build.sequence, asks) == want and len(want) == 7


def test_stretches_on_several_chromosomes_open_the_file_once(assemblies: Path, monkeypatch) -> None:
    """The dog export read a whole genome once per chromosome, 45 minutes of it (the curator, 2026-12-29)."""
    from just_dna_curation import assembly
    build = assembly.builds(assemblies)["FixtureAsm1.0"]
    asks = {("3", 1, 5), ("3", 60, 80), ("1", 5, 2), ("3", len(SEQ3) - 1, 2), ("3", len(SEQ3), 2), ("9", 5, 1)}
    names = {c: assembly.contig_names(build.report, c) for c in ("1", "3")}
    want = {}
    for chrom, first, length in asks:  # one read per stretch, by the function that opens the file each time
        held = assembly.bases_at(build.sequence, names.get(chrom, []), set(range(first, first + length)))
        if len(held) == length:
            want[(chrom, first, length)] = "".join(held[p] for p in sorted(held))
    opened, real = [], assembly.gzip.open
    monkeypatch.setattr(assembly.gzip, "open", lambda *a, **k: opened.append(a[0]) or real(*a, **k))
    assert assembly.stretches(build, asks) == want and set(want) == asks - {("3", len(SEQ3), 2), ("9", 5, 1)}
    assert opened == [build.sequence]


def test_every_module_carried_to_another_assembly_has_a_chain_named_for_its_pair() -> None:
    """A module whose rows stand on one assembly and publish on another is carried by a named chain; the first
    cat export was refused for want of the line, with the file on disk."""
    from just_dna_curation.species import CHAINS, chain_for
    modules = Path(__file__).resolve().parents[1] / "modules"
    pairs = set()
    for vocab in sorted(modules.glob("*/vocab.yaml")):
        stands = (yaml.safe_load(vocab.read_text()) or {}).get("rows_genome_build")
        publishes = module_build(vocab.parent)
        if stands and publishes and stands != publishes:
            pairs.add((stands, publishes))
    assert pairs, "no module is carried between assemblies: the test reads nothing"
    assert pairs <= set(CHAINS), sorted(pairs - set(CHAINS))


def test_a_named_chain_is_found_where_its_file_is_and_nowhere_else(tmp_path: Path) -> None:
    from just_dna_curation.species import CHAINS, chain_for
    (tmp_path / "chains").mkdir()
    for (stands, publishes), name in sorted(CHAINS.items()):
        assert chain_for(tmp_path, stands, publishes) is None
        (tmp_path / "chains" / name).write_bytes(b"")
        assert chain_for(tmp_path, stands, publishes) == tmp_path / "chains" / name
    assert chain_for(tmp_path, "Felis_catus_9.0", "ROS_Cfam_1.0") is None
