"""The reference base at a position, read from an assembly kept on this machine (ROADMAP RM48).

For a human row the reference comes from Ensembl's record for the rsid (`alleles.py`). A dog or a cat has no such
record, so until this module existed every non-human row's alleles answered `unknown` — honest, and useless. Here
the question is asked of the sequence itself: is the base this row calls the reference the base the assembly holds
at that position.

`$CURATION_ASSEMBLIES` names a folder holding one folder per build, each as NCBI publishes it: a gzipped
`*_genomic.fna.gz` beside its `*_assembly_report.txt`. The variable is set on the machine and never written into
this repository. **Nothing here guesses a build from a folder's name**: the report states its assembly's name on a
`# Assembly name:` line, and that is what a build is matched against.

Two things a reader of these files gets wrong once. The sequences name a chromosome by its RefSeq accession,
`NC_006585.3` rather than `3` or `chr3`, and the report is where that mapping lives, so a position read under the
wrong name lands on another chromosome without looking like an error. And a position lifted from one build to
another is checked here again at its destination: a lift returns a clean single mapping into the wrong genome
without complaining (measured 2026-12-24, `docs/NON_HUMAN_MODULES.md`).

Every answer here can be unknown, and unknown is said rather than folded into a no: no folder configured, no such
build, no such contig, a position past the end of the sequence, an unreadable file.
"""

from __future__ import annotations

import gzip
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

REPORT_SUFFIX = "_assembly_report.txt"
SEQUENCE_SUFFIX = "_genomic.fna.gz"
ASSEMBLY_NAME = "# Assembly name:"


@dataclass(frozen=True)
class Build:
    """One assembly on this machine: the name its own report states, and the two files it is read from."""
    name: str
    report: Path
    sequence: Path


def assemblies_root() -> Path | None:
    """The folder `$CURATION_ASSEMBLIES` names, or None where it is unset or names no directory. None is unknown:
    no reference check runs, and nothing falls back to another place."""
    value = os.environ.get("CURATION_ASSEMBLIES", "")
    if not value:
        return None
    path = Path(value)
    return path if path.is_dir() else None


def _named_file(folder: Path, suffix: str) -> Path | None:
    hits = sorted(p for p in folder.iterdir() if p.name.endswith(suffix))
    return hits[0] if len(hits) == 1 else None


def _declared_name(report: Path) -> str | None:
    """The assembly's name as its own report states it, never the folder's name."""
    try:
        with report.open(encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if line.startswith(ASSEMBLY_NAME):
                    return line[len(ASSEMBLY_NAME):].strip() or None
                if not line.startswith("#"):
                    return None
    except OSError:
        return None
    return None


def builds(root: Path) -> dict[str, Build]:
    """Every build under that folder, by the name its report states. A folder missing either file, or whose report
    names no assembly, is left out rather than guessed at."""
    found: dict[str, Build] = {}
    for folder in sorted(p for p in root.iterdir() if p.is_dir()):
        report = _named_file(folder, REPORT_SUFFIX)
        sequence = _named_file(folder, SEQUENCE_SUFFIX)
        if report is None or sequence is None:
            continue
        name = _declared_name(report)
        if name and name not in found:
            found[name] = Build(name, report, sequence)
    return found


def contig_names(report: Path, chrom: str) -> list[str]:
    """Every name a chromosome goes by in a sequence file of this assembly, best first: the RefSeq accession, the
    GenBank one, and the UCSC-style name the report's last column carries.

    One assembly is distributed under three naming conventions — `NC_000001.11`, `CM000663.2` and `chr1` — and
    which one a file uses is a property of where it came from, not of the assembly. Reading only the first means
    a file that is right there cannot be read."""
    want = chrom[3:] if chrom.lower().startswith("chr") else chrom
    try:
        with report.open(encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if line.startswith("#"):
                    continue
                cells = line.rstrip("\n").split("\t")
                if len(cells) < 7 or cells[2] != want or cells[1] != "assembled-molecule":
                    continue
                names = [cells[6], cells[4]] + ([cells[9]] if len(cells) > 9 else [])
                return [n for n in names if n and n != "na"]
    except OSError:
        return []
    return []


def contig_accession(report: Path, chrom: str) -> str | None:
    """The sequence name a chromosome goes by in the sequence file (`3` -> `NC_006585.3`), or None where the report
    does not place it. The report's columns are tab separated: the assigned molecule is the third, the RefSeq
    accession the seventh, the GenBank accession the fifth where RefSeq has none."""
    want = chrom[3:] if chrom.lower().startswith("chr") else chrom
    try:
        with report.open(encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if line.startswith("#"):
                    continue
                cells = line.rstrip("\n").split("\t")
                if len(cells) < 7 or cells[2] != want or cells[1] != "assembled-molecule":
                    continue
                for cell in (cells[6], cells[4]):
                    if cell and cell != "na":
                        return cell
                return None
    except OSError:
        return None
    return None


def chromosome_of(report: Path, name: str) -> str | None:
    """The chromosome a sequence name stands for (`NC_051807.1` -> `3`), or None where the report places none.

    The way back from `contig_names`: a chain may name its target by accession, and a table must never carry
    one, since a chromosome cell reading `NC_051807.1` is a chromosome no reader's file has."""
    try:
        with report.open(encoding="utf-8", errors="replace") as fh:
            for line in fh:
                cells = line.rstrip("\n").split("\t")
                if line.startswith("#") or len(cells) < 7 or cells[1] != "assembled-molecule":
                    continue
                bare = name[3:] if name.lower().startswith("chr") else name
                if cells[2] == bare or name in (cells[6], cells[4], cells[9] if len(cells) > 9 else ""):
                    return cells[2]
    except OSError:
        return None
    return None


def stretches(build: "Build", asks: set[tuple[str, int, int]]) -> dict[tuple[str, int, int], str]:
    """The sequence of each (chromosome, first position, length), the file read once for all of them. A stretch the
    assembly does not hold whole is absent rather than short: a deletion's reference is every letter of it, not its first.

    It read the file once per chromosome until 2026-12-29, each time from its first letter, so an export of the dog's
    rows on two dozen chromosomes took 45 minutes and grew with every chromosome a batch added."""
    places: dict[str, tuple[list[str], set[int]]] = {}
    for chrom, first, length in sorted(asks):
        names = places[chrom][0] if chrom in places else contig_names(build.report, chrom)
        if names:
            places.setdefault(chrom, (names, set()))[1].update(range(first, first + length))
    bases = bases_in_one_pass(build.sequence, places)
    found: dict[tuple[str, int, int], str] = {}
    for ask in asks:
        text = "".join(bases.get((ask[0], q), "") for q in range(ask[1], ask[1] + ask[2]))
        if len(text) == ask[2]:
            found[ask] = text
    return found


def bases_at(sequence: Path, accession: "str | list[str]", positions: set[int]) -> dict[int, str]:
    """The base at each 1-based position of that sequence, in one pass, upper-cased; a position the sequence does
    not reach is absent from the answer rather than guessed. Reading stops at the end of the record, so a contig
    early in the file costs a fraction of it.

    One pass per contig per run, never one per row: these files are hundreds of megabytes compressed, and a row at
    a time would read the genome once for every row."""
    names = {accession} if isinstance(accession, str) else set(accession)
    wanted = sorted(p for p in positions if p >= 1)  # a position below 1 is not a position; it would index from
    if not wanted:                                   # the end of the line and answer a base that is not there
        return {}
    last = wanted[-1]
    at = 0  # the first wanted position not yet passed; the scan walks it forward, never over the whole list a line
    found: dict[int, str] = {}
    try:
        with gzip.open(sequence, "rt") as fh:
            inside = False
            seen = 0
            for line in fh:
                if line.startswith(">"):
                    if inside:
                        break
                    inside = line[1:].split()[0] in names
                    continue
                if not inside:
                    continue
                text = line.strip()
                start = seen + 1
                seen += len(text)
                while at < len(wanted) and wanted[at] <= seen:
                    found[wanted[at]] = text[wanted[at] - start].upper()
                    at += 1
                if seen >= last:
                    break
    except (OSError, EOFError):
        return found
    return found


def bases_in_one_pass(sequence: Path, asks: dict[str, tuple[list[str], set[int]]]) -> dict[tuple[str, int], str]:
    """The bases of several contigs, the file read once: {our name for it: (its names in the file, positions)}.

    `bases_at` opens the file for each contig and reads up to it, which for a human chromosome 20 is most of three
    billion letters. Asked for sixteen chromosomes that took over four minutes; this reads them all in one pass."""
    ours = {name: key for key, (names, _) in asks.items() for name in names}
    left = {key: sorted(p for p in places if p >= 1) for key, (_, places) in asks.items()}
    left = {key: places for key, places in left.items() if places}
    found: dict[tuple[str, int], str] = {}
    try:
        with gzip.open(sequence, "rb") as fh:
            key, wanted, at, seen = None, [], 0, 0
            for line in fh:
                if line[:1] == b">":
                    left.pop(key, None)
                    if not left:
                        break
                    key = ours.get(line[1:].split()[0].decode())
                    wanted, at, seen = left.get(key, []), 0, 0
                    continue
                if at >= len(wanted):
                    continue
                text = line.strip()
                start, seen = seen + 1, seen + len(text)
                while at < len(wanted) and wanted[at] <= seen:
                    found[(key, wanted[at])] = chr(text[wanted[at] - start]).upper()
                    at += 1
                if at == len(wanted):
                    left.pop(key)
                    if not left:
                        break
    except (OSError, EOFError):
        return found
    return found


def left_aligned(bases: "Callable[[int, int], str]", position: int, ref: str, alt: str) -> tuple[int, str, str]:
    """One variant in its canonical spelling: trimmed of the letters both alleles share, then shifted as far left
    as the reference allows (RM51).

    `bases(start, end)` returns the reference from `start` to `end`, both 1-based and inclusive, so this works
    for any assembly without knowing where the sequence lives.

    **Why this matters more than it looks.** In a repeat, one deletion can be written at several positions, and
    every spelling is correct about the biology. Variant callers pick the leftmost, so a row written anywhere
    else matches no file ever produced — and it fails by finding nothing, which reads exactly like a person or an
    animal who does not carry it. Measured 2026-12-24 on a dog row: the same four-base deletion written at
    13726596 and at 13726593, the same sequence afterwards, and only one of the two could ever match.
    """
    ref, alt = ref.upper(), alt.upper()
    while len(ref) > 1 and len(alt) > 1 and ref[-1] == alt[-1]:   # a letter both alleles end with says nothing
        ref, alt = ref[:-1], alt[:-1]
    while ref[:1] == alt[:1] and len(ref) > 1 and len(alt) > 1:   # nor one they both start with, past the anchor
        ref, alt, position = ref[1:], alt[1:], position + 1
    while len(ref) == 1 or len(alt) == 1:                         # only a pure insertion or deletion can shift
        if position <= 1 or ref[-1] != alt[-1]:
            break
        before = bases(position - 1, position - 1)
        if len(before) != 1:
            break                                                  # the sequence could not be read: stop here
        ref, alt = before + ref[:-1], before + alt[:-1]
        position -= 1
    return position, ref, alt


def held_as(known: dict[str, Build], build: str) -> Build | None:
    """The build on this machine that answers for the one a module names, or None.

    An exact name first. Failing that, **a patch of the same assembly**: `GRCh38.p14` answers for `GRCh38`,
    because a patch release adds scaffolds and never moves a primary chromosome's coordinates, which is all this
    module reads. A build that merely starts with the same letters is not accepted — only the `.p<N>` form — so
    `GRCh37` never answers for `GRCh38` and `CanFam3.1` never answers for `CanFam3`.
    """
    exact = known.get(build)
    if exact is not None:
        return exact
    patches = sorted(name for name in known if re.fullmatch(re.escape(build) + r"\.p\d+", name))
    return known[patches[-1]] if patches else None
