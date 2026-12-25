"""`curate check phenotypes MODULE` (RM39): a module's rows held against what people say about themselves.

openSNP's final dump holds people who published a genotype file and answered questions about themselves. This reads the
two from the folder `$CURATION_OPENSNP` names, classes the answers by the module's own `phenotypes.yaml`, and asks one
question: **does anything here contradict the rows?** It is a finding, never a score. Self-report is not the trait, so
agreement proves nothing and a mismatch is not at once our fault; what it can catch is a module backwards for everybody.

Two tests, because modules make two kinds of statement:

* `call`: the module tells each person yes or no (lactase). The people are counted: agree, disagree, could not be called.
* `lean`: the module holds many rows that each move the odds a little (migraine). No row says yes or no about anyone, so
  counting people who "match" would mean nothing. Each person's rows are summed, and those who report the trait are set
  against those who do not. The difference is divided by what it would be if every row were right, which is the sum's own
  variance: **1 is what right rows give, 0 is rows that say nothing, -1 is rows that are backwards.** The range around it
  says whether these people were enough to tell, and that can be "no".

Nothing here prints a person, and nothing it prints belongs in a module's text (D43)."""

from __future__ import annotations

import csv
import gzip
import math
import os
import re
import zipfile
import zlib
from collections import Counter, defaultdict
from collections.abc import Iterable, Iterator
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from enum import StrEnum
from functools import partial
from multiprocessing import get_context
from pathlib import Path
from statistics import NormalDist, fmean, median, variance

import yaml

RULES = "phenotypes.yaml"
FOLDER = "CURATION_OPENSNP"
SAME_PERSON = (40, 0.98)  # two accounts sharing this many read places, alike at this share of them, are one person
FEWEST = 10  # people on each side below which nothing is said
Z95 = NormalDist().inv_cdf(0.975)

_COMPLEMENT = str.maketrans("ACGT", "TGCA")
_GENETIC = re.compile(r"genetic|\bsnp\b|hetero|\brs\d+|^[acgt]{2}\b|^[acgt]/[acgt]\b")
_RSID = re.compile(r"\brs\d+\b")


class Verdict(StrEnum):
    AGAINST = "against"  # the people go the other way than the rows, beyond chance
    WITH = "with"  # they go the rows' way, beyond chance
    NOT_AGAINST = "not_against"  # no clear lean, but rows backwards for everybody are ruled out
    CANNOT_TELL = "cannot_tell"  # too few people: right rows and backwards rows would both fit


class BadRules(ValueError):
    """`phenotypes.yaml` cannot be used as written."""


@dataclass(frozen=True)
class Variant:
    rsid: str
    states: dict[str, str]  # genotype, its two letters sorted, to the state the module gives it
    effect_allele: str
    log_effect: float | None  # None where the row carries no figure

    @property
    def letters(self) -> frozenset[str]:
        return frozenset("".join(self.states))

    @property
    def mirrored(self) -> bool:
        """A/T or C/G: the file's strand cannot be read off its letters."""
        return self.letters == frozenset(c.translate(_COMPLEMENT) for c in self.letters)


@dataclass
class Result:
    trait: str
    verdict: Verdict
    lines: list[str] = field(default_factory=list)
    against_rows: list[str] = field(default_factory=list)  # rows contradicted one by one


# ---------------------------------------------------------------------------------------------------------------
# the answers

def norm(answer: str) -> str:
    return re.sub(r"\s+", " ", answer.strip().lower().replace("-", " ")).strip()


def _answer_map(question: dict) -> dict[str, str | None]:
    """answer -> class, None for one dropped on purpose. An answer in two places is refused."""
    out: dict[str, str | None] = {}
    listed = [(a, c) for c, answers in question["classes"].items() for a in answers]
    listed += [(a, None) for a in question.get("dropped") or []]
    for answer, cls in listed:
        if not isinstance(answer, str) or not (cls is None or isinstance(cls, str)):
            raise BadRules(f"{question['column']}: {answer!r} in {cls!r} is not text; quote it")
        if norm(answer) in out:
            raise BadRules(f"{question['column']}: {answer!r} is listed twice")
        out[norm(answer)] = cls
    return out


def load_rules(path: Path) -> dict:
    rules = yaml.safe_load(path.read_text(encoding="utf-8"))
    for name, trait in rules["traits"].items():
        classes = {c for q in trait["questions"] for c in q["classes"]}
        for side in ("has", "lacks"):
            if trait[side] not in classes:
                raise BadRules(f"{name}: {side}: {trait[side]!r} is no class of its questions")
        if trait["test"] not in ("call", "lean"):
            raise BadRules(f"{name}: test: {trait['test']!r} is neither call nor lean")
        for q in trait["questions"]:
            _answer_map(q)
    return rules


@dataclass
class Answers:
    said: dict[str, str] = field(default_factory=dict)  # user -> class
    conflict: int = 0  # people whose answers fall in two classes
    dropped: Counter = field(default_factory=Counter)  # by the rules, or because it cites genetics
    unlisted: Counter = field(default_factory=Counter)  # an answer the rules do not name


def read_answers(path: Path, questions: list[dict]) -> Answers:
    maps = {q["column"]: _answer_map(q) for q in questions}
    given: dict[str, set[tuple[str, str]]] = defaultdict(set)  # a person has a line per file: one answer, once
    with path.open(encoding="utf-8", errors="replace", newline="") as fh:
        reader = csv.DictReader(fh, delimiter=";")
        if missing := [c for c in maps if c not in (reader.fieldnames or [])]:
            raise BadRules(f"{path.name} has no column {missing}")
        for row in reader:
            for column in maps:
                if answer := norm(row[column] or ""):
                    given[row["user_id"]].add((column, answer))
    out = Answers()
    for user, answers in given.items():
        classes = set()
        for column, answer in answers:
            if _GENETIC.search(answer):
                out.dropped["cites genetics"] += 1
            elif answer not in maps[column]:
                out.unlisted[answer] += 1
            elif (cls := maps[column][answer]) is None:
                out.dropped["unclear, by the rules"] += 1
            else:
                classes.add(cls)
        if len(classes) == 1:
            out.said[user] = classes.pop()
        out.conflict += len(classes) > 1
    return out


# ---------------------------------------------------------------------------------------------------------------
# the genotype files

def pair(genotype: str) -> str | None:
    """Two letters, sorted. One letter, a no-call, a gain or a loss is None: unread, never "not carried"."""
    g = re.sub(r"[/|\s]", "", genotype.upper())
    return "".join(sorted(g)) if re.fullmatch(r"[ACGT]{2}", g) else None


def _lines(path: Path) -> Iterator[str]:
    if zipfile.is_zipfile(path):  # some contributors uploaded the archive itself
        with zipfile.ZipFile(path) as z:
            for name in z.namelist():
                with z.open(name) as member:
                    for raw in member:
                        yield raw.decode("utf-8", "replace")
        return
    with path.open("rb") as fh:
        packed = fh.read(2) == b"\x1f\x8b"  # gzip, under a name that says .txt
    with (gzip.open if packed else open)(path, "rt", encoding="utf-8", errors="replace") as fh:
        yield from fh


def parse(line: str, want: frozenset[str]) -> tuple[str, str] | None:
    """(rsid, genotype) of one line of any of the dump's file kinds, by the line's shape and never the file's name."""
    if line.startswith("#") or not any(rs in want for rs in _RSID.findall(line)):
        return None
    body = line.rstrip("\r\n")
    p = [x.strip().strip('"') for x in (body.split("\t") if "\t" in body else body.split(",") if "," in body else body.split())]
    vcf = len(p) >= 10
    rsid = next((i for i in re.split(r"[,;]", p[2] if vcf else p[0]) if i.strip() in want), None)
    if rsid is None:
        return None
    if vcf:
        alleles = [p[3], *p[4].split(",")]
        try:
            called = [alleles[int(i)] for i in re.split(r"[/|]", p[9].split(":")[0])]
        except (ValueError, IndexError):  # "./.": not called
            return None
        return rsid.strip(), "/".join(called)
    if len(p) == 5 and len(p[3]) == 1 and len(p[4]) == 1:  # AncestryDNA: a column per copy
        return rsid.strip(), p[3] + p[4]
    return rsid.strip(), p[-1]


def read_file(path: Path, want: frozenset[str]) -> dict[str, str] | None:
    """rsid -> two letters. None: the file could not be read. A place the file gives two ways is left out."""
    seen: dict[str, set[str]] = defaultdict(set)
    try:
        for line in _lines(path):
            if (hit := parse(line, want)) and (letters := pair(hit[1])):
                seen[hit[0]].add(letters)
    except (OSError, EOFError, zlib.error, zipfile.BadZipFile, RuntimeError):
        return None
    return {rs: g.pop() for rs, g in seen.items() if len(g) == 1}


def genotype_files(folder: Path) -> dict[str, list[Path]]:
    files: dict[str, list[Path]] = defaultdict(list)
    for path in sorted(folder.rglob("user*_file*")):
        if m := re.match(r"user(\d+)_file\d+_", path.name):
            files[m.group(1)].append(path)
    return files


def merged(calls: Iterable[dict[str, str]]) -> dict[str, str]:
    """One person's files together; a place two files disagree on is left out."""
    seen: dict[str, set[str]] = defaultdict(set)
    for one in calls:
        for rs, g in one.items():
            seen[rs].add(g)
    return {rs: g.pop() for rs, g in seen.items() if len(g) == 1}


def one_account_each(people: dict[str, dict[str, str]]) -> set[str]:
    """The accounts to leave out because an earlier one is the same person (or an identical twin)."""
    least, alike = SAME_PERSON
    kept: list[str] = []
    out: set[str] = set()
    for user in sorted(people, key=lambda u: (len(u), u)):
        mine = people[user]
        for other in kept:
            theirs, shared, differ = people[other], 0, 0
            for rs, g in mine.items():
                if rs in theirs:
                    shared += 1
                    differ += theirs[rs] != g
                    if differ > 3 and differ > (1 - alike) * len(mine):
                        break
            else:
                if shared >= least and differ <= (1 - alike) * shared:
                    out.add(user)
                    break
        else:
            kept.append(user)
    return out


# ---------------------------------------------------------------------------------------------------------------
# the module's rows, as a reader gets them

def module_variants(variants_csv: Path, category: str) -> tuple[list[Variant], int]:
    """The section's variants keyed on an rsid, and how many are not (a file is read by rsid alone)."""
    rows: dict[str, list[dict]] = defaultdict(list)
    unnamed = set()
    with variants_csv.open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            if r["category"] != category:
                continue
            if r["rsid"]:
                rows[r["rsid"]].append(r)
            else:
                unnamed.add((r["chrom"], r["start"], r["ref"], r["alts"]))
    out = []
    for rsid, lines in sorted(rows.items()):
        states = {g: r["state"] for r in lines if (g := pair(r["genotype"]))}
        size, measure = lines[0]["effect_size"], lines[0]["effect_measure"]
        log_effect = None
        if size:
            log_effect = math.log(float(size)) if measure in ("OR", "HR", "RR") else float(size)
        out.append(Variant(rsid, states, lines[0]["effect_allele"], log_effect))
    return out, len(unnamed)


def on_rows_strand(letters: str, v: Variant) -> str | None:
    """The file's letters as the row writes them, turned over where only the other strand fits."""
    if v.letters.issuperset(letters):
        return letters
    other = "".join(sorted(letters.translate(_COMPLEMENT)))
    return other if v.letters.issuperset(other) else None


# ---------------------------------------------------------------------------------------------------------------
# the two tests

def _verdict(low: float, high: float, backwards: float) -> Verdict:
    if high < 0:
        return Verdict.AGAINST
    if low > 0:
        return Verdict.WITH
    return Verdict.NOT_AGAINST if low > backwards else Verdict.CANNOT_TELL


def lean(variants: list[Variant], has: list[dict[str, str]], lacks: list[dict[str, str]]) -> Result:
    """Many rows, each a small step in the odds: the two groups' sums compared (the module's docstring)."""
    usable = [v for v in variants if v.log_effect is not None and not v.mirrored and len(v.letters) == 2
              and v.effect_allele in v.letters]
    res = Result("", Verdict.CANNOT_TELL)
    res.lines.append(f"rows: {len(variants)} in the section, {len(usable)} usable; left out "
                     f"{sum(v.mirrored for v in variants)} whose two letters mirror each other, "
                     f"{len(variants) - len(usable) - sum(v.mirrored for v in variants)} for another reason")
    copies = [[{v.rsid: g.count(v.effect_allele) for v in usable
                if v.rsid in p and (g := on_rows_strand(p[v.rsid], v))} for p in side] for side in (has, lacks)]
    on_file = {rs for side in copies for p in side for rs in p}
    kept = [[p for p in side if p] for side in copies]  # a place not read adds nothing to a sum, and is never "not carried"
    n1, n0 = map(len, kept)
    res.lines.append(f"places on at least one file: {len(on_file)} of {len(usable)}")
    res.lines.append(f"people compared: {n1} who report it, {n0} who do not; could not be called (none of those "
                     f"places read): {sum(map(len, copies)) - n1 - n0}")
    if n1 or n0:
        res.lines.append(f"of those places, half of the people's files hold {median(len(p) for side in kept for p in side):g} or fewer")
    if min(n1, n0) < FEWEST:
        res.lines.append(f"fewer than {FEWEST} people on a side: nothing is computed")
        return res
    spread = math.sqrt(1 / n1 + 1 / n0)
    went = right_would = 0.0
    tested = []
    mean = {}
    for v in usable:
        a, b = ([p[v.rsid] for p in side if v.rsid in p] for side in kept)
        if a or b:
            mean[v.rsid] = fmean(a + b)
        if min(len(a), len(b)) < FEWEST or (var := variance(a + b)) == 0:
            continue
        se = math.sqrt(var * (1 / len(a) + 1 / len(b)))
        z = math.copysign(1, v.log_effect) * (fmean(a) - fmean(b)) / se
        went += z > 0
        right_would += NormalDist().cdf(abs(v.log_effect) * var / se)
        tested.append((v.rsid, z))
    line = NormalDist().inv_cdf(1 - 0.025 / max(1, len(tested)))
    res.against_rows = [f"{rs} (z {z:.1f})" for rs, z in tested if z < -line]
    sums = [[sum(v.log_effect * (p[v.rsid] - mean[v.rsid]) for v in usable if v.rsid in p) for p in side] for side in kept]
    within = ((n1 - 1) * variance(sums[0]) + (n0 - 1) * variance(sums[1])) / (n1 + n0 - 2)
    if within == 0:
        res.lines.append("everybody has the same sum: nothing to compare")
        return res
    slope, half = (fmean(sums[0]) - fmean(sums[1])) / within, Z95 * spread / math.sqrt(within)
    res.verdict = _verdict(slope - half, slope + half, -1.0)
    res.lines.append(f"the rows together: {slope:+.2f}, 95 % range {slope - half:+.2f} to {slope + half:+.2f} "
                     "(+1 if every row is right, 0 if they say nothing, -1 if they are all backwards)")
    res.lines.append(f"row by row: {went:.0f} go the row's way, {len(tested) - went:.0f} the other way, "
                     f"{len(variants) - len(tested)} could not be tested; if every row were right, about "
                     f"{right_would:.0f} of {len(tested)} would go its way among this few people")
    return res


def call(variants: list[Variant], state: str, says: dict[str, str], has: str, lacks: str,
         people: list[tuple[str, dict[str, str]]]) -> Result:
    """The module's yes or no for each person, beside what they said."""
    table: Counter = Counter()
    uncalled = incomplete = 0
    for said, genotypes in people:
        read = {v.rsid: v.states.get(g) for v in variants
                if v.rsid in genotypes and (g := on_rows_strand(genotypes[v.rsid], v))}
        read = {rs: s for rs, s in read.items() if s is not None}
        if not read:
            uncalled += 1
            continue
        yes = state in read.values()
        incomplete += not yes and len(read) < len(variants)
        table["yes" if yes else "no", said] += 1
    res = Result("", Verdict.CANNOT_TELL)
    for c in ("yes", "no"):
        cells = {s: n for (k, s), n in sorted(table.items()) if k == c}
        res.lines.append(f"the module says '{says[c]}': {sum(cells.values())} people, of whom "
                         + (", ".join(f"{n} said {s}" for s, n in cells.items()) or "none"))
    agree = table["yes", has] + table["no", lacks]
    against = table["yes", lacks] + table["no", has]
    res.lines.append(f"people: {agree} agree, {against} disagree, {sum(table.values()) - agree - against} in between, "
                     f"{uncalled} could not be called")
    res.lines.append(f"of the 'no' calls, {incomplete} rest on a file that lacks at least one of the "
                     f"{len(variants)} places, so they are 'not found', not 'not carried'")
    n1, n0 = (table[c, has] + table[c, lacks] for c in ("yes", "no"))
    if min(n1, n0) < FEWEST:
        res.lines.append(f"fewer than {FEWEST} people on a side: nothing is computed")
        return res
    p1, p0 = (table["yes", has] + 1) / (n1 + 2), (table["no", has] + 1) / (n0 + 2)  # Agresti-Caffo
    half = Z95 * math.sqrt(p1 * (1 - p1) / (n1 + 2) + p0 * (1 - p0) / (n0 + 2))
    res.verdict = _verdict(p1 - p0 - half, p1 - p0 + half, -math.inf)
    if res.verdict is Verdict.NOT_AGAINST:  # no expected size to rule out here, so no clear lean is no answer
        res.verdict = Verdict.CANNOT_TELL
    res.lines.append(f"'{has}' is more often said after a yes than after a no by {100 * (p1 - p0):+.0f} points, "
                     f"95 % range {100 * (p1 - p0 - half):+.0f} to {100 * (p1 - p0 + half):+.0f}")
    return res


# ---------------------------------------------------------------------------------------------------------------
# a module

SAYS = {
    Verdict.AGAINST: "CONTRADICTED: these people go the other way than the module's rows. Reproduce it, then read the rows.",
    Verdict.WITH: "nothing here contradicts the module: these people go the way its rows say.",
    Verdict.NOT_AGAINST: "nothing here contradicts the module: no clear lean, but rows backwards for everybody are ruled out.",
    Verdict.CANNOT_TELL: "CANNOT TELL: too few people for this trait. Neither a pass nor a failure.",
}


def exit_code(results: list[Result]) -> int:
    if any(r.verdict is Verdict.AGAINST or r.against_rows for r in results):
        return 1
    return 4 if not results or any(r.verdict is Verdict.CANNOT_TELL for r in results) else 0


def dump_files(folder: Path) -> tuple[Path, dict[str, list[Path]]]:
    answers = sorted(folder.glob("phenotypes_*.csv"))
    if len(answers) != 1:
        raise FileNotFoundError(f"{folder}: {len(answers)} files named phenotypes_*.csv, one is needed")
    files = genotype_files(folder)
    if not files:
        raise FileNotFoundError(f"{folder}: no genotype file named user<N>_file<N>_*")
    return answers[0], files


def check_module(root: Path, module: str, folder: Path, jobs: int | None = None) -> list[Result]:
    home = root / "modules" / module
    for needed in (home / RULES, home / "spec" / "variants.csv"):
        if not needed.is_file():
            raise FileNotFoundError(f"{needed}: not there, so {module} cannot be checked against people's answers")
    rules = load_rules(home / RULES)
    answers_csv, files = dump_files(folder)
    with (home / "spec" / "variants.csv").open(encoding="utf-8", newline="") as fh:
        want = frozenset(r["rsid"] for r in csv.DictReader(fh) if r["rsid"])  # all of them: they tell accounts apart
    answers = {name: read_answers(answers_csv, t["questions"]) for name, t in rules["traits"].items()}
    users = sorted({u for a in answers.values() for u in a.said if u in files})
    paths = [p for u in users for p in files[u]]
    with ProcessPoolExecutor(jobs or len(os.sched_getaffinity(0)), mp_context=get_context("spawn")) as pool:
        read = dict(zip(paths, pool.map(partial(read_file, want=want), paths, chunksize=4), strict=True))
    people = {u: merged(c for p in files[u] if (c := read[p])) for u in users}
    unread_files = sum(c is None for c in read.values())
    people = {u: g for u, g in people.items() if g}
    twice = one_account_each(people)

    results = []
    for name, t in rules["traits"].items():
        a = answers[name]
        variants, unnamed = module_variants(home / "spec" / "variants.csv", t["category"])
        if not variants:
            raise BadRules(f"{name}: no row of {module} with an rsid is in the section {t['category']!r}")
        mine = {u: people[u] for u in sorted(a.said) if u in people and u not in twice}
        if t["test"] == "lean":
            res = lean(variants, *([g for u, g in mine.items() if a.said[u] == t[side]] for side in ("has", "lacks")))
        else:
            res = call(variants, t["state"], t["says"], t["has"], t["lacks"], [(a.said[u], g) for u, g in mine.items()])
        res.trait = name
        no_file = sum(u not in files for u in a.said)
        head = [f"answers: {len(a.said)} people with one clear answer ("
                + ", ".join(f"{c} {n}" for c, n in sorted(Counter(a.said.values()).items()))
                + f"); {a.conflict} gave two that disagree; answers dropped: "
                + (", ".join(f"{n} {why}" for why, n in sorted(a.dropped.items())) or "none"),
                f"their files: {no_file} have none, {len(a.said) - no_file - sum(u in people for u in a.said)} have none "
                f"that could be read, {sum(u in twice for u in a.said)} are a second account of someone counted"]
        if a.unlisted:
            head.append("answers the rules do not name, so left out: "
                        + "; ".join(f"{n} {ans!r}" for ans, n in sorted(a.unlisted.items(), key=lambda kv: (-kv[1], kv[0]))))
        if unnamed:
            head.append(f"{unnamed} variants of the section carry no rsid and cannot be looked up in these files")
        if unread_files:
            head.append(f"{unread_files} genotype files could not be opened")
        res.lines = head + res.lines
        results.append(res)
    return results
