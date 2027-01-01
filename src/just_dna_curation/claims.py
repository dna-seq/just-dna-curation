"""`curate check claims`: a row held against its own quote, the frequencies it can be read beside, its seed and its text.

`check quotes` confirms that a quote stands in the article, and nothing compared the row with what the quote says. At
rs2394251 (thrombophilia 3.0.0 to 3.0.13) the direction was reversed while every quote was found: the frequency table
shipped in the same module and our own frozen seed both contradicted the row. At rs7594645 (cognitive_intelligence 3.0.0
and 3.0.1) the headline said "lower" over a text that said "better".

Six rules, two strengths. **A failure** is a row contradicted by something that cannot be read the other way: a stated
frequency that fits only the other letter, a headline against its own text. **A warning** is a line for a person: a
figure or a letter its cited quote does not show, "per copy" beside a quote on allele frequencies, a seed line of the
same paper pointing the other way (the seed is as often the wrong one). A row a rule cannot read is unknown and
counted, never passed. A figure found somewhere in a table line is weak evidence, and the output says so.
"""

from __future__ import annotations

import csv
import json
import math
import multiprocessing
import os
import re
from collections import Counter, defaultdict
from collections.abc import Iterator
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

import yaml

from .alleles import _ours, _shared, _trim
from .check import (_LOADER, CITE, MIDDLE_DOT, PER_COPY_CLAIM, Finding, Kind, _load_row, _number, load_corpus, module_names, non_human_build,
                    ordered, read_ahead)


class Rule(StrEnum):
    FIGURE = "figure"  # the effect's size stands in a quote the effect cites, as written or converted
    FREQUENCY = "frequency"  # the share of chromosomes a text gives a letter fits that letter
    LETTER = "letter"  # the effect letter is one a cited quote names, or its pair on the other strand
    COUNTS = "counts"  # "per copy" beside a quote that compares allele frequencies
    SEED = "seed"  # the seed's line for the same variant and paper points the same way
    HEADLINE = "headline"  # the headline and the text under it say the same


FAILS = frozenset({Rule.FREQUENCY, Rule.HEADLINE})


class Says(StrEnum):
    AGREES = "agrees"
    DIFFERS = "differs"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class Verdict:
    rule: Rule
    says: Says
    where: str
    detail: str  # for an unknown, the reason alone, so that a run can count by it


# ---------------------------------------------------------------------------------------------------------------
# The figure

NUMBER = re.compile(r"(?<![\w.])([-−–]?)\s?(\d+\.\d+|\.\d+|\d+)(?:\s?[×x*]\s?10\s?\^?\s?([-−–]?\d+)|[eE]([-−–]?\d+))?")
CONVERSIONS = (  # in the order they are tried; the first that fits names the reading
    ("as written", lambda x: x),
    ("as its logarithm or exponent", None),  # measure-dependent, below
    ("scaled by 100", lambda x: x / 100),
    ("scaled by 100", lambda x: x * 100),
)


def _half_unit(text: str) -> float:
    """Half of the last printed place: how far the true value may lie from the printed one."""
    decimals = len(text.split(".")[1]) if "." in text else 0
    return 0.5 * 10 ** -decimals


def printed_numbers(text: str) -> list[tuple[float, float]]:
    """Each number a quote prints, signed, with half its last place. A middle dot between digits is a decimal point
    (the Lancet journals), a minus may be any dash."""
    out = []
    for m in NUMBER.finditer(MIDDLE_DOT.sub(r"\1.\2", text)):
        power = m[3] or m[4]
        scale = 10.0 ** int(re.sub("[−–]", "-", power)) if power else 1.0
        out.append(((-1 if m[1] else 1) * float(m[2]) * scale, _half_unit(m[2]) * scale))
    return out


def _digits(value: float, half: float) -> int:
    """The significant digits a number was printed with."""
    return 0 if value == 0 else max(0, math.floor(math.log10(abs(value))) - math.floor(math.log10(2 * half) + 1e-9) + 1)


def _fits(size: float, half: float, low: float, high: float) -> bool:
    low, high = min(low, high), max(low, high)
    return low - half * 1.001 <= size <= high + half * 1.001


def figure_reading(size: float, ratio: bool, texts: list[str]) -> tuple[str, bool] | None:
    """How a quote shows the figure, and whether it shows it for the other letter (the inverse of a ratio, a beta with
    its sign turned); None where no number of the quotes gives it. A number of one digit is taken at its printed value and
    not as a rounding: a rounding to one digit fits nearly anything."""
    half = min(_half_unit(repr(size)) if "e" not in repr(size) else abs(size) * 1e-6, 0.005 if ratio else math.inf)
    numbers = [n for t in texts for n in printed_numbers(t)]
    numbers = [(x, h if _digits(x, h) >= 2 else 0.0) for x, h in numbers if x]
    for turned in (False, True):
        for name, convert in CONVERSIONS:
            for x, h in numbers:
                ends = (x - h, x + h)
                if convert is None:
                    if ratio:
                        if max(map(abs, ends)) > 20:
                            continue
                        ends = tuple(math.exp(e) for e in ends)
                    elif min(ends) > 0:
                        ends = tuple(math.log(e) for e in ends)
                    else:
                        continue
                else:
                    if ratio and name == "as written" and x == 1:
                        continue  # "1.0" is every small effect rounded away
                    ends = tuple(convert(e) for e in ends)
                if turned:
                    if ratio and min(ends) <= 0:
                        continue
                    ends = tuple((1 / e if ratio else -e) for e in ends)
                if _fits(size, half, *ends):
                    return name, turned
    return None


def cited_quotes(cites: object, notes: dict) -> list[str]:
    out = []
    for cite in cites if isinstance(cites, list) else []:
        m = CITE.match(str(cite))
        if m and m["note"] in notes and m["quote"] in notes[m["note"]].quotes:
            out.append(notes[m["note"]].quotes[m["quote"]].text)
    return out


def _studies(row: dict) -> list[dict]:
    return [s for s in row.get("studies") or [] if isinstance(s, dict)]


def _effect(row: dict) -> dict:
    return row["effect"] if isinstance(row.get("effect"), dict) else {}


def _counts_the_other(row: dict) -> bool:
    """The row says that its study printed the other letter: `oriented_from`, or a study entry under another letter."""
    effect = _effect(row)
    mine = effect.get("effect_allele")
    return effect.get("oriented_from") is not None or any(
        s.get("effect_allele") not in (None, mine) for s in _studies(row))


def figure(row: dict, notes: dict) -> Iterator[Verdict]:
    effect = _effect(row)
    size = _number(effect.get("effect_size"))
    if size is None:
        return
    at = "effect.effect_size"
    texts = cited_quotes(effect.get("cites"), notes)
    if not any(printed_numbers(t) for t in texts):
        yield Verdict(Rule.FIGURE, Says.UNKNOWN, at, "the effect cites no quote that holds a number")
        return
    ratio = effect.get("effect_measure") in ("OR", "HR")
    if ratio and size <= 0:
        yield Verdict(Rule.FIGURE, Says.UNKNOWN, at, "the ratio is not above zero")
        return
    got = figure_reading(size, ratio, texts)
    if got is None:
        yield Verdict(Rule.FIGURE, Says.DIFFERS, at, f"{size:g} stands in none of the quotes the effect cites, as "
                      "written, as a logarithm, inverted or scaled by 100")
    elif got[1] and not _counts_the_other(row):
        yield Verdict(Rule.FIGURE, Says.DIFFERS, at, f"the quote gives {size:g} only for the other letter "
                      f"({'inverted' if ratio else 'with its sign turned'}, {got[0]}), and the row does not say that its "
                      f"study counted another letter than {effect.get('effect_allele')}")
    else:
        yield Verdict(Rule.FIGURE, Says.AGREES, at, got[0] + (", for the other letter" if got[1] else ""))


# ---------------------------------------------------------------------------------------------------------------
# The frequency

SHARE = re.compile(r"\bon (?:only )?(?:about |around |roughly |some |nearly |under |over )?(\d+(?:\.\d+)?) ?% of chromosomes")
NAMED = re.compile(r"\b([ACGT]+)(?= version\b| is\b| was\b| allele\b|,| \(| the (?:\w+ )?(?:more|less) common)")
GNOMAD = {"EUR": "nfe", "EAS": "eas", "AFR": "afr", "SAS": "sas", "AMR": "amr"}  # a row's ancestry code -> gnomAD's group
FAR, NEAR = 0.15, 0.05  # a study's people differ from the reference's; only a share that fits the other letter counts


def stated_shares(text: str) -> list[tuple[str, float]]:
    """Each (letter, share) a text gives: the last letter its sentence names before "on about N % of chromosomes"."""
    out = []
    for m in SHARE.finditer(text):
        before = re.split(r"(?<=[.;:?!])\s", text[:m.start()])[-1]
        named = NAMED.findall(before)
        if named:
            out.append((named[-1], float(m[1]) / 100))
    return out


def shipped_shares(folder: Path) -> dict[tuple[str, str], dict[str, float]]:
    """(rsid, gnomAD group) -> each letter's share there, from the module's own `spec/frequencies.csv`."""
    path = folder / "spec" / "frequencies.csv"
    alts: dict[tuple[str, str], dict[str, float]] = defaultdict(dict)
    refs: dict[tuple[str, str], set[str]] = defaultdict(set)
    if path.is_file():
        with path.open(encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                count, total = _number(r.get("allele_count")), _number(r.get("allele_number"))
                if r.get("rsid") and count is not None and total:
                    at = r["rsid"], r["population"]
                    alts[at][r["alt"]] = count / total
                    refs[at].add(r["ref"])
    # an rsid listed under two reference spellings has no one remainder to give its reference
    return {k: {**v, next(iter(refs[k])): max(0.0, 1 - sum(v.values()))} for k, v in alts.items() if len(refs[k]) == 1}


def kept_shares(rsid: str, cache: Path | None) -> dict[str, float]:
    """The 1000 Genomes European shares `check alleles` already keeps, read and never fetched; {} where none is kept."""
    if cache is None:
        return {}
    for path in (_ours(cache, rsid), _shared(cache, rsid)):
        try:
            kept = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        record = kept if "alleles" in kept else _trim(kept) if "mappings" in kept else None
        if record and record.get("eur"):
            return record["eur"]
    return {}


def study_ancestry(row: dict) -> str | None:
    """The one group the row's anchor study is compared with: Europeans where it has them or says nothing, its own group
    where it is all of one other, None where it is a mixture of others, which no table here stands for."""
    anchor = next((s for s in _studies(row) if s.get("role") == "anchor"), {})
    codes = {str(c) for c in anchor.get("ancestry") or []}
    return "EUR" if not codes or "EUR" in codes else next(iter(codes)) if len(codes) == 1 else None


def frequency(row: dict, shipped: dict[tuple[str, str], dict[str, float]], cache: Path | None) -> Iterator[Verdict]:
    said = {s: f"genotypes[{g.get('genotype')}].conclusion" for g in reversed(row.get("genotypes") or [])
            if isinstance(g, dict) for s in stated_shares(str(g.get("conclusion") or ""))}
    if not said:
        return
    rsid, group = str(row.get("rsid") or ""), study_ancestry(row)
    sources = [("the module's own gnomAD table gives", shipped.get((rsid, GNOMAD.get(group or "", ""))) or {})]
    if group == "EUR":
        sources.append(("the 1000 Genomes give", kept_shares(rsid, cache)))
    for (letter, share), where in sorted(said.items()):
        known = [(name, held[letter]) for name, held in sources if letter in held]
        if not known:
            yield Verdict(Rule.FREQUENCY, Says.UNKNOWN, where, "no frequency of that letter in the study's group is held here")
            continue
        against = [f"{name} {q:.0%}" for name, q in known if abs(share - q) > FAR and abs(1 - share - q) < NEAR]
        yield (Verdict(Rule.FREQUENCY, Says.DIFFERS, where, f"the text puts {letter} on {share:.0%} of chromosomes and "
                       f"{' and '.join(against)}, which fits only the other letter: read the study's letter on the other "
                       "strand") if against
               else Verdict(Rule.FREQUENCY, Says.AGREES, where, f"{letter} {share:.0%}"))


# ---------------------------------------------------------------------------------------------------------------
# The letter, and what the figure counts

OTHER_STRAND = str.maketrans("ACGT", "TGCA")
LETTERS = re.compile(r"(?<![A-Za-z0-9])[ACGT](?![A-Za-z0-9'’])")
GLUED = re.compile(r"(?<![A-Za-z0-9])(?:rs|[cgm]\.)?\d+[-_:]?([ACGT])(?:[>/:_-]([ACGT]))?(?![A-Za-z0-9])"  # 1424C>T, rs1-A; never FCGR2A
                   r"|(?<![A-Za-z0-9])([ACGT])(?:[>/]|\d+)?([ACGT])(?![A-Za-z0-9])")  # A/G, AG, G20210A
SMALL = re.compile(r"(?<![A-Za-z0-9'’])(?:([cgt])(?![A-Za-z0-9'’])|(a)(?=\t|[:/]|\s+[-−–]?\d)(?!\s+[-−–]?[\d.,]+\s*(?:%|[-–]?\s*[a-z]{2})))")
# a table's small letters; "a" is also a word, in "a study" and in "a 28 percent reduction"


def named_letters(text: str) -> set[str]:
    return set(LETTERS.findall(text)) | {x.upper() for p in (GLUED, SMALL) for m in p.findall(text) for x in m if x}


def letter(row: dict, notes: dict) -> Iterator[Verdict]:
    effect = _effect(row)
    mine = effect.get("effect_allele")
    if not isinstance(mine, str) or _number(effect.get("effect_size")) is None:
        return
    at = "effect.effect_allele"
    if mine not in ("A", "C", "G", "T"):
        yield Verdict(Rule.LETTER, Says.UNKNOWN, at, "an insertion or deletion, which papers spell in many ways")
        return
    named = set().union(*map(named_letters, cited_quotes(effect.get("cites"), notes)), set())
    if not named:
        yield Verdict(Rule.LETTER, Says.UNKNOWN, at, "the quotes the effect cites name no letter")
    elif mine in named:
        yield Verdict(Rule.LETTER, Says.AGREES, at, "named")
    elif mine.translate(OTHER_STRAND) in named:
        yield Verdict(Rule.LETTER, Says.AGREES, at, "named by its pair on the other strand")
    elif _counts_the_other(row):
        yield Verdict(Rule.LETTER, Says.AGREES, at, "the study counted the other letter, and the row says so")
    else:
        yield Verdict(Rule.LETTER, Says.DIFFERS, at, f"the effect counts {mine} and the quotes it cites name only "
                      f"{', '.join(sorted(named))}")


ALLELE_FREQUENCY = re.compile(r"\ballel\w* frequenc\w+[^.]{0,80}?\b(?:higher|lower|greater|increased|decreased|differ\w*)\b"
                              r"|\b(?:higher|lower|greater|increased|decreased)\b[^.]{0,40}?\ballel\w* frequenc", re.I)


def counts(row: dict, notes: dict) -> Iterator[Verdict]:
    """A row says per copy in its effect or, where it has none, in its genotypes' words (ACTN3's 1.28, 2026-12-25)."""
    effect, tier = _effect(row), row.get("tier") if isinstance(row.get("tier"), dict) else {}
    words = " ".join(str(g.get(k) or "") for g in row.get("genotypes") or [] if isinstance(g, dict)
                     for k in ("phenotype", "conclusion"))
    if effect.get("effect_model") != "per_allele" and not PER_COPY_CLAIM.search(words):
        return
    for text in cited_quotes([*(effect.get("cites") or []), *(tier.get("cites") or [])], notes):
        if m := ALLELE_FREQUENCY.search(text):
            yield Verdict(Rule.COUNTS, Says.DIFFERS, "effect.effect_model", f"the row says per copy and the quote compares "
                          f"how common the letter is ({m[0]!r}): often sound, so read whether the paper fits a model per copy")
            return


# ---------------------------------------------------------------------------------------------------------------
# The seed

IN_WORDS = re.compile(r"effect allele ([ACGT]+)\b(?:, beta ([-−]?\d*\.?\d+))?")


def seed_lines(folder: Path) -> dict[tuple[str, str], list[dict]]:
    path, out = folder / "seed" / "studies.csv", defaultdict(list)
    if path.is_file():
        with path.open(encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                out[r.get("rsid") or "", r.get("pmid") or ""].append(r)
    return out


SAME_FIGURE = 0.2  # how far apart, as a share of the larger, two sizes of one result may be printed


def _signed(size: float | None, measure: object) -> float:
    """The effect on a scale where turning the letter round turns the sign; 0 where there is none to read."""
    if size is None or measure not in ("OR", "HR", "beta"):
        return 0.0
    return size if measure == "beta" else math.log(size) if size > 0 else 0.0


def _pair(row: dict) -> set[str]:
    return {a for g in row.get("genotypes") or [] if isinstance(g, dict) for a in str(g.get("genotype") or "").split("/") if a}


def trait_codes(folder: Path) -> dict[str, str]:
    """Each trait of the vocabulary with the ontology code its seed lines carry; {} for a module of one trait."""
    try:
        traits = (yaml.load((folder / "vocab.yaml").read_text(encoding="utf-8"), _LOADER) or {}).get("traits")
    except (OSError, yaml.YAMLError):
        return {}
    return {str(k): v for k, v in traits.items() if isinstance(v, str)} if isinstance(traits, dict) else {}


def seed(row: dict, lines: dict[tuple[str, str], list[dict]], codes: dict[str, str]) -> Iterator[Verdict]:
    """The row's direction against the seed's for the same variant and paper. One paper often reports several traits, so
    only a seed line of the row's trait that carries the row's own figure, either way round, is the same result."""
    effect = _effect(row)
    mine, at = effect.get("effect_allele"), "effect"
    own = _signed(_number(effect.get("effect_size")), effect.get("effect_measure"))
    papers = {m["note"].removeprefix("pmid-") for c in effect.get("cites") or [] if (m := CITE.match(str(c)))}
    held = [x for p in sorted(papers) for x in lines.get((str(row.get("rsid") or ""), p), [])]
    if not held or not own or not isinstance(mine, str):
        return
    pair, code, told = _pair(row) | {mine}, codes.get(str(row.get("trait"))), []
    for line in held:
        if code and line.get("trait_efo_id") and code not in line["trait_efo_id"]:
            continue
        words = IN_WORDS.findall(line.get("conclusion") or "")
        told.append((line.get("effect_allele") or (words[0][0] if words else ""),
                     _signed(_number(line.get("effect_size")), line.get("effect_measure"))))
        # one line may tell of several traits: its cells hold the first, its words all of them
        told += [(a, float(beta.replace("−", "-"))) for a, beta in words if beta]
    near: list[tuple[float, bool]] = []
    for theirs, size in told:
        if theirs not in pair and theirs.translate(OTHER_STRAND) in pair:
            theirs = theirs.translate(OTHER_STRAND)
        apart = abs(abs(size) - abs(own)) / max(abs(size), abs(own))
        if theirs in pair and apart <= SAME_FIGURE:
            near.append((round(apart, 3), (size if theirs == mine else -size) * own > 0))
    same = {agrees for apart, agrees in near if apart == min(near)[0]}  # the closest figure is the row's own
    if len(same) != 1:
        yield Verdict(Rule.SEED, Says.UNKNOWN, at, "the seed's lines for this paper point both ways" if same else
                      "no seed line for this paper and trait gives a letter and the row's own figure")
    elif same == {True}:
        yield Verdict(Rule.SEED, Says.AGREES, at, "the same way")
    else:
        yield Verdict(Rule.SEED, Says.DIFFERS, at, f"the row has {mine} going {'up' if own > 0 else 'down'} and the seed's "
                      f"line with the same figure from the same paper has it going {'down' if own > 0 else 'up'}: one of "
                      "the two is turned round")


# ---------------------------------------------------------------------------------------------------------------
# The headline

UP = {"better": 1, "higher": 1, "more": 1, "worse": -1, "lower": -1, "less": -1, "fewer": -1}
# "less common" tells of the letter and not of the effect; "Lower number" is what a blood pressure reading is called
WAY = re.compile(r"\b(better|higher|more|worse|lower|less|fewer)\b(?! common| number)", re.I)
ONE_LETTER = re.compile(r"\b[ACGT]+\b")
WENT_WITH = re.compile(r"(?:\b(?:copy|copies) of (?:the )?(?:(?:\w+ )?(?:more|less) common )?([ACGT]+)\b(?: version)?|\b([ACGT]+) (?:version|copy)\b)"
                       r"(?: \([^)]*\))? (?:went|goes|go|was linked|is linked) (?:with|to) ((?:[^.;:]|\.(?=\d)){0,70})")
TIMES = re.compile(r"^(?:about )?(\d+(?:\.\d+)?) times the (?:odds|risk)")


def text_way(text: str) -> tuple[str, int] | None:
    """The letter a text's first statement of an effect is about, and which way it goes. The first alone: a row's later
    sentences often tell of another trait of the same place."""
    m = WENT_WITH.search(text)
    if m is None:
        return None
    if times := TIMES.match(m[3]):
        way = (float(times[1]) > 1) - (float(times[1]) < 1)
    else:
        said = WAY.search(m[3])
        way = UP[said[1].lower()] if said else 0
    return (m[1] or m[2], way) if way else None


ONE_COPY_ONLY = re.compile(r"two copies (?:were|was|have|has) not (?:been )?(?:studied|measured)"
                           r"|measured in (?:people|carriers) (?:carrying|with|of) one copy", re.I)
A_FIGURE = re.compile(r"\d(?:\.\d+)?\s?×|×\s?\d|\bOR \d")


def headline(row: dict) -> Iterator[Verdict]:
    for g in row.get("genotypes") or []:
        if not isinstance(g, dict):
            continue
        head, text = str(g.get("phenotype") or ""), str(g.get("conclusion") or "")
        at = f"genotypes[{g.get('genotype')}].phenotype"
        said, letters = WAY.search(head), set(ONE_LETTER.findall(head))
        if said and len(letters) == 1:  # the headline's own letter: a row with no figure has no effect block to name one
            mine, told = letters.pop(), text_way(text)
            if told is None:
                yield Verdict(Rule.HEADLINE, Says.UNKNOWN, at, "the text's first statement gives no letter a direction")
            elif UP[said[1].lower()] == told[1] * (1 if told[0] == mine else -1):
                yield Verdict(Rule.HEADLINE, Says.AGREES, at, said[1].lower())
            else:
                yield Verdict(Rule.HEADLINE, Says.DIFFERS, at, f"the headline {head!r} says {said[1].lower()} and the text "
                              f"under it has {told[0]} going {'up' if told[1] > 0 else 'down'}")
        copies = str(g.get("genotype") or "").split("/")
        if len(copies) == 2 and copies[0] == copies[1] and A_FIGURE.search(head) and (m := ONE_COPY_ONLY.search(text)):
            yield Verdict(Rule.HEADLINE, Says.DIFFERS, at, f"the headline {head!r} gives two copies a figure and the text "
                          f"says {m[0]!r}")


# ---------------------------------------------------------------------------------------------------------------
# The run

def row_verdicts(row: dict, notes: dict, shipped: dict, lines: dict, codes: dict, cache: Path | None) -> list[Verdict]:
    return [*figure(row, notes), *frequency(row, shipped, cache), *letter(row, notes), *counts(row, notes),
            *seed(row, lines, codes), *headline(row)]


_RUN: tuple = ()  # what a worker reads, inherited when it is forked: the notes are too many to send to each


def _read(job: tuple[str, list[Path]]) -> list[tuple[Path, list[Verdict] | str]]:
    files, notes, shipped, lines, codes, cache = _RUN
    module, paths = job
    out: list[tuple[Path, list[Verdict] | str]] = []
    for path in paths:
        row = _load_row(path, files)
        if isinstance(row, str):
            out.append((path, row))
        elif row.get("verdict") == "dropped":
            out.append((path, []))
        else:
            out.append((path, row_verdicts(row, notes, shipped[module], lines[module], codes[module], cache)))
    return out


def check_claims(root: Path, modules: list[str] | None, cache: Path | None) -> tuple[list[Finding], Counter]:
    """The findings, and how many times each rule agreed, differed or could not say, per module."""
    global _RUN
    if not (root / "modules").is_dir():
        raise FileNotFoundError(f"no modules directory: {root / 'modules'}")
    names = sorted(set(modules)) if modules else module_names(root)
    files = read_ahead([*(p for n in names for p in (root / "modules" / n / "rows").glob("*.yaml")),
                        *(root / "corpus").glob("*.md")])
    notes, _ = load_corpus(root / "corpus", files)
    found: list[Finding] = []
    tally: Counter = Counter()
    unread: dict[tuple[str, Path, Rule, str], int] = Counter()
    shipped, lines, codes, jobs = {}, {}, {}, []
    for name in names:
        folder = root / "modules" / name
        if not folder.is_dir():
            found.append(Finding(Kind.NO_MODULE, name, folder, "", "no such module"))
            continue
        human = non_human_build(folder) is None  # no European share says anything about a dog's letter
        shipped[name], lines[name] = shipped_shares(folder) if human else {}, seed_lines(folder)
        codes[name] = trait_codes(folder)
        paths = sorted((folder / "rows").glob("*.yaml"))
        jobs += [(name, paths[i:i + 100]) for i in range(0, len(paths), 100)]
    _RUN = (files, notes, shipped, lines, codes, cache)
    workers = min(8, len(os.sched_getaffinity(0)), len(jobs))
    try:
        if workers > 1:
            with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
                read = list(pool.map(_read, jobs))
        else:
            read = [_read(job) for job in jobs]
    finally:
        _RUN = ()
    for (name, _), rows in zip(jobs, read):
        for path, verdicts in rows:
            if isinstance(verdicts, str):
                found.append(Finding(Kind.MALFORMED, name, path, "", verdicts))
                continue
            found.append(Finding(Kind.ROW, name, path))
            for v in verdicts:
                tally[name, v.rule, v.says] += 1
                if v.says is Says.DIFFERS:
                    found.append(Finding(Kind.RULE if v.rule in FAILS else Kind.CLAIM, name, path, v.where,
                                         f"{v.rule.value}: {v.detail}"))
                elif v.says is Says.UNKNOWN:
                    unread[name, root / "modules" / name / "rows", v.rule, v.detail] += 1
    found += [Finding(Kind.CLAIM_UNREAD, name, path, rule.value, f"{n} not read: {why}")
              for (name, path, rule, why), n in unread.items()]
    return ordered(found), tally


COVERAGE = ("read: each row's figure and letter against the quotes its effect cites, the share of chromosomes its text "
            "states against the module's gnomAD table and the 1000 Genomes records kept here, its direction against its "
            "seed, its headline against its text. A figure found somewhere in a table line is weak evidence: the line "
            "holds many numbers. Not read: star-allele pairs, the README, and a claim no figure or letter carries.")
