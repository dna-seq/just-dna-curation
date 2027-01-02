"""The checks of docs/FORMATS.md: every row against its module's `vocab.yaml` and the shared shape, every cite
against the corpus, every note's quote against its article's cached text.

Each finding is a result with its kind, never a bare bool. A quote that could not be checked (no cached text) is
unknown, never a pass and never a failure; a module whose vocabulary is missing is an input missing, never a pass.
Ported from longevity-loci's `loci check` (the note grammar, the quote normalisation, `located`) and made
module-aware: nothing about one module is written here, every closed list is read from the module's vocabulary."""

from __future__ import annotations

import csv
import glob
import json
import math
import re
import unicodedata
from collections import Counter, defaultdict
from itertools import product
from collections.abc import Callable, Iterable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import date
from enum import StrEnum
from pathlib import Path

import yaml
from just_dna_format.base import field_vocabularies, genotype_allele_ok
from just_dna_format.normalize import parse_p_value
from just_dna_format.pgx import DiplotypeRow, PharmVariantRow
from just_dna_format.spec import StudyRow, VariantRow

from just_dna_curation.headline import abstract_unit


class Kind(StrEnum):
    OK = "ok"  # a cite resolves to a quote the corpus holds
    ROW = "row"  # a row was read and checked (counted, so a row with nothing to cite is not "nothing checked")
    MALFORMED = "malformed"  # a file does not parse, or is not the shape its format says
    MISNAMED = "misnamed"  # a row's file name does not name what it holds
    MISSING = "missing"  # a required field is absent or empty
    RULE = "rule"  # a rule of docs/FORMATS.md is broken
    VOCAB = "vocab"  # a value the module's vocabulary does not hold
    NO_NOTE = "no_note"  # a cite names a note the corpus does not hold
    NO_QUOTE = "no_quote"  # a cite names a quote id its note does not hold
    NO_MODULE = "no_module"  # a module named on the command line has no folder: input missing
    NO_VOCAB = "no_vocab"  # a module has rows and no vocab.yaml: input missing
    UNKNOWN_FIELD = "unknown_field"  # a field the format does not name, perhaps a typo (a warning)
    UNVERIFIED = "unverified"  # a label nothing in the row lets the check compare (a warning)
    COMPUTED = "computed"  # information the check computes (eur_only_evidence, also_in), neither pass nor fail
    LOCATED = "located"
    NOT_FOUND = "not_found"  # the cached text is there and the quote is not in it
    NO_TEXT = "no_text"  # no cached text for the note: unknown, not checked
    SHALLOW_TEXT = "shallow_text"  # not in the cached text, which its sidecar says is only the abstract: unknown
    NO_RECORD = "no_record"  # the variant's GRCh38 record could not be read (check alleles): unknown, not checked
    NO_REFERENCE = "no_reference"  # a row's assembly, or its place on it, could not be read: unknown, not checked
    SEED_TABLE = "seed_table"  # a frozen table was compared against its pull (check seed)
    SEED_OURS = "seed_ours"  # a differing cell the module declares as ours, with its reason
    SEED_UNDECLARED = "seed_undeclared"  # a differing cell, and nothing says whose words it holds: unknown
    NO_PULL = "no_pull"  # the module records no pull to compare its seed against: unknown, not checked
    CLAIM = "claim"  # a row its own quote or seed does not bear out as read: a line for a person (check claims, a warning)
    CLAIM_UNREAD = "claim_unread"  # rows a rule of check claims could not read, counted by reason: unknown
    STALE_DECLARATION = "stale_declaration"  # a declaration of ours matching no difference (a warning)


FAILING = frozenset({Kind.MALFORMED, Kind.MISNAMED, Kind.MISSING, Kind.RULE, Kind.VOCAB, Kind.NO_NOTE,
                     Kind.NO_QUOTE, Kind.NOT_FOUND})
INPUT_MISSING = frozenset({Kind.NO_MODULE, Kind.NO_VOCAB})
UNKNOWN = frozenset({Kind.NO_TEXT, Kind.SHALLOW_TEXT, Kind.NO_RECORD, Kind.SEED_UNDECLARED, Kind.NO_PULL,
                     Kind.NO_REFERENCE, Kind.CLAIM_UNREAD})
WARNING = frozenset({Kind.UNKNOWN_FIELD, Kind.UNVERIFIED, Kind.STALE_DECLARATION, Kind.CLAIM})
INFO = frozenset({Kind.COMPUTED, Kind.SEED_OURS})
PASSING = frozenset({Kind.OK, Kind.ROW, Kind.LOCATED, Kind.SEED_TABLE})


@dataclass(frozen=True)
class Finding:
    kind: Kind
    module: str  # "" for a note checked for no module
    path: Path
    where: str = ""
    detail: str = ""

    def sort_key(self) -> tuple[str, str, str, str, str]:
        return (self.module, str(self.path), self.kind.value, self.where, self.detail)


def ordered(findings: list[Finding]) -> list[Finding]:
    """Sorted by module, file, kind, then place and detail: the order they are printed in."""
    return sorted(findings, key=Finding.sort_key)


# ---------------------------------------------------------------------------------------------------------------
# Notes

DEPTHS = ["abstract", "full_text", "supplement", "record"]  # shallowest first
READING = re.compile(
    r"^## Reading (?P<date>\d{4}-\d{2}-\d{2}), (?P<depth>abstract|full_text|supplement|record)"
    r"(?:, (?P<module>[a-z][a-z0-9_]*))?\s*$"
)
QUOTE_LINE = re.compile(r"^> \[(?P<qid>q\d+)\] (?P<text>.*)$")
CITE = re.compile(r"^(?P<note>(?:pmid|doi|db)-[^#\s]+)#(?P<quote>q\d+)$")


@dataclass(frozen=True)
class Quote:
    qid: str
    text: str
    reading: date
    depth: str


_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)  # libyaml's, some ten times faster, where it is built in


def read_ahead(paths: Iterable[Path]) -> dict[Path, str]:
    """The text of each file, read several at a time. On a network disk a small file is mostly waiting: an export read
    8,428 rows twice, one after another, and that was two thirds of its time (2026-12-29).

    A file that cannot be read is absent, so whoever needs it reads it again and meets the error itself. The texts
    belong to one run and are passed along: nothing is kept between runs, so an edited file is never read stale."""
    def read(path: Path) -> str | None:
        try:
            return path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return None
    paths = list(paths)
    with ThreadPoolExecutor(16) as pool:
        return {p: t for p, t in zip(paths, pool.map(read, paths)) if t is not None}


def rows_and_notes(root: Path) -> dict[Path, str]:
    """Every module's rows and every note, as `read_ahead` gives them: what a check or an export of any module reads."""
    return read_ahead([*sorted((root / "modules").glob("*/rows/*.yaml")), *sorted((root / "corpus").glob("*.md"))])


def text_of(path: Path, texts: dict[Path, str] | None) -> str:
    held = texts.get(path) if texts else None
    return path.read_text(encoding="utf-8") if held is None else held


@dataclass
class Note:
    path: Path
    key: str
    title: str | None
    depth: str
    quotes: dict[str, Quote] = field(default_factory=dict)


def _front_matter(text: str) -> tuple[dict, list[str]]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("a note opens with a '---' front matter block")
    try:
        end = lines.index("---", 1)
    except ValueError:
        raise ValueError("the front matter block is not closed by '---'") from None
    head = yaml.load("\n".join(lines[1:end]), _LOADER) or {}
    if not isinstance(head, dict):
        raise ValueError("the front matter is not a mapping")
    return head, lines[end + 1 :]


def load_note(path: Path, texts: dict[Path, str] | None = None) -> Note:
    """A note: front matter, then readings (`## Reading YYYY-MM-DD, <depth>[, <module>]`, oldest first), each
    holding one-line `> [qN] text` quotes."""
    head, body = _front_matter(text_of(path, texts))
    key = head.get("key")
    if key != path.stem:
        raise ValueError(f"key is {key!r}; the file is named {path.stem!r}")
    depth = head.get("depth")
    if depth not in DEPTHS:
        raise ValueError(f"depth is {depth!r}, not one of {', '.join(DEPTHS)}")
    if key.startswith("db-"):
        absent = [k for k in ("database", "release", "url", "accessed") if not head.get(k)]
    else:
        absent = [k for k in ("title", "year", "title_checked") if not head.get(k)]
        if not (head.get("pmid") or head.get("doi")):
            absent.append("pmid or doi")
    if absent:
        raise ValueError(f"front matter lacks {', '.join(absent)}")
    title = head.get("title")
    note = Note(path=path, key=key, title=str(title) if title else None, depth=depth)
    reading: date | None = None
    reading_depth = ""
    deepest: str | None = None
    after_quote = False
    for n, line in enumerate(body, start=1):
        if line.startswith("## Reading"):
            m = READING.match(line)
            if m is None:
                raise ValueError(f"body line {n}: a reading heading is '## Reading YYYY-MM-DD, <depth>, <module>': {line!r}")
            day = date.fromisoformat(m["date"])
            if reading is not None and day < reading:
                raise ValueError(f"body line {n}: readings go oldest first; {day} follows {reading}")
            reading, reading_depth = day, m["depth"]
            if deepest is None or DEPTHS.index(reading_depth) > DEPTHS.index(deepest):
                deepest = reading_depth
            after_quote = False
        elif m := QUOTE_LINE.match(line):
            if reading is None:
                raise ValueError(f"quote {m['qid']} stands before any reading heading")
            if m["qid"] in note.quotes:
                raise ValueError(f"quote id {m['qid']} is used twice")
            text = normalise(m["text"]).strip('"').strip()
            if not text:
                raise ValueError(f"quote {m['qid']} is empty")
            if note.title and text.rstrip(".").casefold() in normalise(note.title).casefold():
                raise ValueError(f"quote {m['qid']} is the article's title or a piece of it, which locates nothing")
            note.quotes[m["qid"]] = Quote(m["qid"], m["text"].strip(), reading, reading_depth)
            after_quote = True
        elif line.startswith(">") and after_quote:
            raise ValueError(f"body line {n}: a quote is one line; a quote's continuation is not checked")
        else:
            after_quote = False
    if deepest is not None and depth != deepest:
        raise ValueError(f"depth is {depth}; the deepest reading is {deepest}")
    return note


def load_corpus(corpus: Path, texts: dict[Path, str] | None = None) -> tuple[dict[str, Note], dict[str, str]]:
    """The notes that parse, by key, and the reason each that does not parse was refused, by key."""
    if not corpus.is_dir():
        raise FileNotFoundError(f"no corpus directory: {corpus}")
    notes: dict[str, Note] = {}
    broken: dict[str, str] = {}
    for path in sorted(corpus.glob("*.md")):
        try:
            notes[path.stem] = load_note(path, texts)
        except (ValueError, yaml.YAMLError, UnicodeDecodeError) as e:
            broken[path.stem] = str(e).replace("\n", " ")[:240]
    return notes, broken


# ---------------------------------------------------------------------------------------------------------------
# A module's vocabulary

@dataclass
class Vocab:
    tiers: list[str]
    neutral_tiers: set[str]
    groups: set[str]
    directions: set[str]
    scales: dict[str, dict]  # name -> its entry; a scale whose formula is null is legacy
    traits: set[str] | None  # None: the module scores one trait (trait_efo_id)
    significant: float | None
    suggestive: float | None
    flags_plain: set[str]
    flags_valued: set[str]  # each without its trailing ':'
    priorities: dict[str, str] = field(default_factory=dict)  # tier -> the priority its tier entry names
    seed_text_fixes: list[dict] = field(default_factory=list)  # {field, from, to, reason[, rsids]}, in order
    seed_values: dict | None = None  # {prefix, outcome, reason[, higher, lower]}: kept seed lines' headline and a sentence from their effect
    study_units: dict[tuple[str, str], str] = field(default_factory=dict)  # (pmid, measure) -> the unit the paper states
    study_ancestry: list[tuple[str, str, list[str]]] = field(default_factory=list)  # (pmid, population, codes)
    heritability: list[dict] = field(default_factory=list)  # {trait, kind (twin | family | snp | of_heritable | region), value, cites, groups[, short, note]}
    heritability_unknown: dict[str, str] = field(default_factory=dict)  # group -> why its heritability is not known
    headline: dict[str, dict] = field(default_factory=dict)  # trait -> {name, unit, higher, lower}: export-written headlines
    phenotypes: dict[str, str] = field(default_factory=dict)  # a diplotype row's phenotype -> its `says` line
    phenotype_text: dict[str, dict] = field(default_factory=dict)  # phenotype -> {headline, conclusion, cites}: the
    # reader's words for a drug-less line, written once and applied by the export to every such line of that phenotype
    clinical_contexts: dict[str, dict] = field(default_factory=dict)  # context key -> {exports, says}
    recommendation_strengths: list[str] = field(default_factory=list)  # the strengths a context entry may use
    release_drugs: list[str] | None = None  # the drugs a panel module's export writes; None: every drug the seed has
    waiting_drugs: tuple[str, ...] = ()  # drugs whose rows are written and wait for a later release: checked, not exported

    def legacy(self, scale: str) -> bool:
        return scale in self.scales and self.scales[scale].get("formula") is None and not self.unweighted(scale)

    def unweighted(self, scale: str) -> bool:
        """A scale that weighs nothing (`compute: none`): no weight is computed or written."""
        return scale in self.scales and self.scales[scale].get("compute") == "none"

    def scale_of_group(self, group: str) -> str | None:
        """The one scale whose `groups` lists the group, or None when none or several do."""
        hits = sorted(n for n, s in self.scales.items() if group in (s.get("groups") or []))
        return hits[0] if len(hits) == 1 else None


def _names(value: object) -> list[str] | None:
    """Names from a list of names, a list of {name: ...} maps, or a map keyed by name; None for any other shape."""
    if isinstance(value, dict):
        return [str(k) for k in value]
    if isinstance(value, list):
        out = []
        for item in value:
            if isinstance(item, str):
                out.append(item)
            elif isinstance(item, dict) and isinstance(item.get("name"), str):
                out.append(item["name"])
            else:
                return None
        return out
    return None


def _number(value: object) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        if isinstance(value, str):
            try:
                return float(value)
            except ValueError:
                return None
        return None
    return float(value)


def check_scales(vocab: Vocab) -> list[str]:
    """Each scale with a formula and no usable `compute`, named; a legacy scale (formula null) needs none."""
    return _scale_problems(vocab.scales)


def _scale_problems(scales: dict[str, dict]) -> list[str]:
    """The problems of each scale's compute, cap and rounding, read by `check rows` and by the export alike."""
    bad = []
    for name, s in sorted(scales.items()):
        if s.get("formula") is None or s.get("compute") == "none":
            continue
        c = s.get("compute")
        if c is None:
            bad.append(f"weight scale {name}: a formula and no compute (one of neg_log_or, neg_beta, beta_over: K)")
        elif isinstance(c, dict) and set(c) == {"beta_over"}:
            k = _number(c["beta_over"])
            if k is None or k == 0:
                bad.append(f"weight scale {name}: beta_over takes a non-zero number, not {c['beta_over']!r}")
        elif c not in ("neg_log_or", "neg_beta"):
            bad.append(f"weight scale {name}: compute {c!r} is not one of neg_log_or, neg_beta, beta_over: K")
        cap = s.get("cap")
        if cap is not None and not (isinstance(cap, list) and len(cap) == 2 and all(_number(x) is not None for x in cap)
                                    and _number(cap[0]) <= _number(cap[1])):
            bad.append(f"weight scale {name}: cap {cap!r} is not [lo, hi]")
        r = s.get("rounding")
        if r is not None and (isinstance(r, bool) or not isinstance(r, int) or r < 0):
            bad.append(f"weight scale {name}: rounding {r!r} is not a number of decimal places")
    return bad


PRIORITIES = ("high", "medium", "low")
# a guideline's strength for a pair in a context; none: the source declined to advise, a finding of its own, exported
# as just-dna-format's no_recommendation
RECOMMENDATION_STRENGTHS = ("strong", "moderate", "optional", "none")
# a figure the study states as a limit rather than as an estimate: "under 20 %" is not 20 %, and it is not the
# range 0 to 20 % either, because zero appears in no quote. Written as the figure plus which side it bounds, so a
# bar can be drawn as a ceiling instead of as a measurement (the curator on bones_joints_pain, 654664334)
HERITABILITY_BOUNDS = ("at_most", "at_least")
HERITABILITY_KINDS = ("twin", "family", "snp", "of_heritable", "region")  # twin or family studies: all genetic variation;
# snp: the share of the differences between people that common variants explain; of_heritable: the share of what is
# inherited that common variants explain, whose denominator is the twin figure rather than the population (D41);
# region: the share of the differences between people that one named stretch of the genome explains (D42)
TEXT_FIX_FIELDS = ("conclusion", "phenotype", "negatives", "statistical_test")  # the seed's prose columns a text fix may touch (statistical_test: studies.csv)  # the published seeds' values of variants.csv's priority


def load_vocab(path: Path, module: str) -> tuple[Vocab | None, list[Finding]]:
    """The vocabulary, tolerant of the shapes the curator writes (tiers as names or {name, holds} maps, groups and
    weight scales as maps). A shape it cannot read is a finding on vocab.yaml; None when it cannot be used at all."""
    bad: list[Finding] = []

    def rule(where: str, detail: str) -> None:
        bad.append(Finding(Kind.RULE, module, path, where, detail))

    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (yaml.YAMLError, UnicodeDecodeError) as e:
        return None, [Finding(Kind.MALFORMED, module, path, detail=str(e).replace("\n", " ")[:240])]
    if not isinstance(raw, dict):
        return None, [Finding(Kind.MALFORMED, module, path, detail="the vocabulary is not a mapping")]
    tiers = _names(raw.get("tiers"))
    if not tiers:
        rule("tiers", "a list of tier names, or of {name, holds} maps, best first")
        tiers = []
    priorities: dict[str, str] = {}
    for entry in raw.get("tiers") if isinstance(raw.get("tiers"), list) else []:
        if isinstance(entry, dict) and "priority" in entry:
            if entry["priority"] in PRIORITIES:
                priorities[str(entry.get("name"))] = entry["priority"]
            else:
                rule(f"tiers.{entry.get('name')}.priority", f"{entry['priority']!r} is not one of {', '.join(PRIORITIES)}")
    fixes: list[dict[str, str]] = []
    raw_fixes = raw.get("seed_text_fixes") or []
    if not isinstance(raw_fixes, list):
        rule("seed_text_fixes", "a list of {field, from, to, reason[, rsids]}")
        raw_fixes = []
    for i, fx in enumerate(raw_fixes):
        where = f"seed_text_fixes[{i}]"
        if not isinstance(fx, dict) or set(fx) - {"field", "from", "to", "reason", "rsids"}:
            rule(where, "a map of field, from, to, reason and optionally rsids, nothing else")
        elif fx.get("field") not in TEXT_FIX_FIELDS:
            rule(f"{where}.field", f"{fx.get('field')!r} is not one of {', '.join(TEXT_FIX_FIELDS)}")
        elif not isinstance(fx.get("from"), str) or not fx["from"]:
            rule(f"{where}.from", "the literal text to replace, not empty")
        elif not isinstance(fx.get("to"), str):
            rule(f"{where}.to", "the literal text put in its place (empty deletes it)")
        elif not isinstance(fx.get("reason"), str) or not fx["reason"].strip():
            rule(f"{where}.reason", "why the seed's text is wrong, required")
        elif "rsids" in fx and (not isinstance(fx["rsids"], list) or not fx["rsids"]
                                or not all(isinstance(r, str) and r.strip() for r in fx["rsids"])
                                or len(set(fx["rsids"])) != len(fx["rsids"])):
            rule(f"{where}.rsids", "a non-empty list of distinct rsids the fix is scoped to")
        else:
            fixes.append({k: fx[k] for k in ("field", "from", "to", "reason", "rsids") if k in fx})
    seed_values = raw.get("seed_values")
    if seed_values is not None:
        keys = set(seed_values) if isinstance(seed_values, dict) else set()
        if not isinstance(seed_values, dict) or keys not in ({"prefix", "outcome", "reason"},
                                                             {"prefix", "outcome", "reason", "higher", "lower"}) \
                or not all(isinstance(v, str) and v.strip() for v in seed_values.values()):
            rule("seed_values", "a map of prefix, outcome and reason (and optionally both higher and lower), each a "
                                "non-empty text, nothing else")
            seed_values = None
        elif "higher" in keys and max(len(seed_values["higher"].split()), len(seed_values["lower"].split())) > 2:
            rule("seed_values.higher", "higher and lower at most two words each, so the headline stays within six")
            seed_values = None
        elif len(seed_values["prefix"].split()) > 2:
            rule("seed_values.prefix", "at most two words (the finding), so the headline stays within six")
            seed_values = None
    study_units: dict[tuple[str, str], str] = {}
    raw_units = raw.get("study_units") or []
    if not isinstance(raw_units, list):
        rule("study_units", "a list of {pmid, measure, unit, cites}")
        raw_units = []
    for i, su in enumerate(raw_units):
        where = f"study_units[{i}]"
        if not isinstance(su, dict) or set(su) != {"pmid", "measure", "unit", "cites"}:
            rule(where, "a map of pmid, measure, unit and cites, nothing else")
        elif su["measure"] not in ("OR", "HR", "beta"):
            rule(f"{where}.measure", f"{su['measure']!r} is not OR, HR or beta: the unit goes only on lines of that measure")
        elif not re.fullmatch(r"\d+", str(su["pmid"])):
            rule(f"{where}.pmid", f"{su['pmid']!r} is not a PubMed id")
        elif not isinstance(su["unit"], str) or "per" not in su["unit"]:
            rule(f"{where}.unit", "the unit as the paper states it, naming what it is per (e.g. per copy of the effect allele)")
        elif not isinstance(su["cites"], list) or not su["cites"] or not all(
                isinstance(c, str) and re.fullmatch(rf"pmid-{su['pmid']}#q\d+", c) for c in su["cites"]):
            rule(f"{where}.cites", f"the quotes of pmid-{su['pmid']} that state the model, as pmid-{su['pmid']}#qN")
        elif (str(su["pmid"]), su["measure"]) in study_units:
            rule(f"{where}.pmid", "this paper and measure named twice")
        else:
            study_units[(str(su["pmid"]), su["measure"])] = su["unit"]
    headline: dict[str, dict] = {}
    raw_head = raw.get("headline") or {}
    if not isinstance(raw_head, dict):
        rule("headline", "a map of trait to {name, unit, higher, lower}")
        raw_head = {}
    for trait, h in raw_head.items():
        where = f"headline.{trait}"
        if not isinstance(h, dict) or not {"name", "higher", "lower"} <= set(h) or set(h) - {"name", "unit", "higher", "lower"}:
            rule(where, "a map of name, higher, lower and optionally unit, nothing else")
        elif not all(isinstance(h[k], str) and h[k].strip() for k in h):
            rule(where, "each a non-empty text")
        else:
            headline[str(trait)] = {k: h[k].strip() for k in h}
    study_ancestry: list[tuple[str, str, list[str]]] = []
    raw_anc = raw.get("study_ancestry") or []
    if not isinstance(raw_anc, list):
        rule("study_ancestry", "a list of {pmid, population, ancestry, cites}")
        raw_anc = []
    for i, sa in enumerate(raw_anc):
        where = f"study_ancestry[{i}]"
        if not isinstance(sa, dict) or set(sa) != {"pmid", "population", "ancestry", "cites"}:
            rule(where, "a map of pmid, population, ancestry and cites, nothing else")
        elif not re.fullmatch(r"\d+", str(sa["pmid"])):
            rule(f"{where}.pmid", f"{sa['pmid']!r} is not a PubMed id")
        elif not isinstance(sa["population"], str) or not sa["population"].strip():
            rule(f"{where}.population", "the study line's population text, or its part before the first ';' or ':'")
        elif not isinstance(sa["ancestry"], list) or not sa["ancestry"] or any(a not in ANCESTRIES for a in sa["ancestry"]):
            rule(f"{where}.ancestry", f"a non-empty list of {', '.join(ANCESTRIES)}")
        elif not isinstance(sa["cites"], list) or not sa["cites"] or not all(
                isinstance(c, str) and re.fullmatch(rf"pmid-{sa['pmid']}#q\d+", c) for c in sa["cites"]):
            rule(f"{where}.cites", f"the quotes of pmid-{sa['pmid']} that state the population, as pmid-{sa['pmid']}#qN")
        else:
            study_ancestry.append((str(sa["pmid"]), sa["population"].strip(), list(sa["ancestry"])))
    heritability: list[dict] = []
    raw_h = raw.get("heritability") or []
    if not isinstance(raw_h, list):
        rule("heritability", "a list of {trait, kind, value, cites, groups[, short, note]}")
        raw_h = []
    for i, h in enumerate(raw_h):
        where = f"heritability[{i}]"
        if not isinstance(h, dict) or not {"trait", "kind", "value", "cites"} <= set(h) \
                or set(h) - {"trait", "kind", "value", "cites", "groups", "short", "note", "bound"}:
            rule(where, "a map of trait, kind, value, cites, groups and optionally short, note and bound, nothing else")
        elif not isinstance(h["trait"], str) or not h["trait"].strip():
            rule(f"{where}.trait", "the trait as the report names it")
        elif h["kind"] not in HERITABILITY_KINDS:
            rule(f"{where}.kind", f"one of {', '.join(HERITABILITY_KINDS)}")
        elif not re.fullmatch(r"0?\.\d+(?:[–-]0?\.\d+)?|[01]", str(h["value"]).strip()):
            rule(f"{where}.value", f"{h['value']!r}: a share of variance from 0 to 1, or a range of two (0.3–0.5)")
        elif not isinstance(h["cites"], list) or not h["cites"] or not all(isinstance(c, str) and CITE.match(c) for c in h["cites"]):
            rule(f"{where}.cites", "the quotes that state the value, as pmid-N#qN")
        elif "groups" in h and (not isinstance(h["groups"], list) or not h["groups"]
                                or not all(isinstance(g, str) for g in h["groups"])):
            rule(f"{where}.groups", "the report sections (groups) the value is shown under, a non-empty list")
        elif "bound" in h and h["bound"] not in HERITABILITY_BOUNDS:
            rule(f"{where}.bound", f"one of {', '.join(HERITABILITY_BOUNDS)}, for a figure that is a ceiling or a "
                                   f"floor rather than an estimate")
        elif "bound" in h and re.search(r"[–-]", str(h["value"]).strip().lstrip("-")):
            # "at most 0.3 to 0.5" names no single thing: a bound is one-ended by construction, and a study that
            # reports an interval has reported an estimate, not a bound (the curator, 654664334)
            rule(f"{where}.bound", f"a bound states one figure; {h['value']!r} is a range")
        elif "short" in h and (not isinstance(h["short"], str) or not h["short"].strip()):
            rule(f"{where}.short", "the few words a reader meets beside the bar, written for a reader")
        elif "short" in h and _invented(str(h["short"]), h["value"]):
            # the note is the curator's record and may carry any number the paper states; `short` is the reader's
            # cell, so a figure in it that `value` does not state is a number nobody checked (the curator, 654535336)
            rule(f"{where}.short", f"{h['short']!r} states a share that value ({h['value']}) does not")
        else:
            heritability.append({k: h[k] for k in h})
    raw_hu = raw.get("heritability_unknown") or {}
    heritability_unknown: dict[str, str] = {}
    if not isinstance(raw_hu, dict) or not all(isinstance(r, str) and r.strip() for r in raw_hu.values()):
        rule("heritability_unknown", "a map from a group to why its heritability is not known, in plain words")
    else:
        heritability_unknown = {str(g): r.strip() for g, r in raw_hu.items()}
    neutral = _names(raw.get("neutral_tiers") or []) or []
    for t in neutral:
        if t not in tiers:
            rule("neutral_tiers", f"{t!r} is not a tier")
    groups = _names(raw.get("groups"))
    if not groups:
        rule("groups", "a map from each group's name to its method and category")
        groups = []
    directions = _names(raw.get("directions"))
    if not directions:
        rule("directions", "a list of the values a row's direction takes")
        directions = []
    scales: dict[str, dict] = {}
    raw_scales = raw.get("weight_scales")
    if not isinstance(raw_scales, dict) or not raw_scales:
        rule("weight_scales", "a map from each scale's name to its formula (null for a legacy scale)")
    else:
        for name, entry in raw_scales.items():
            if not isinstance(entry, dict) or ("formula" not in entry and entry.get("compute") != "none"):
                rule(f"weight_scales.{name}", "a map with a formula (null for a legacy scale), or compute: none")
                continue
            for g in entry.get("groups") or []:
                if g not in groups:
                    rule(f"weight_scales.{name}.groups", f"{g!r} is not a group")
            scales[str(name)] = entry
    for problem in _scale_problems(scales):
        name, _, detail = problem.partition(": ")
        rule("weight_scales." + name.removeprefix("weight scale "), detail)
    has_traits, has_efo = "traits" in raw, "trait_efo_id" in raw
    traits: set[str] | None = None
    if has_traits == has_efo:
        rule("traits", "exactly one of trait_efo_id (one trait) and traits (several)")
    if has_traits:
        if not isinstance(raw["traits"], dict) or not raw["traits"]:
            rule("traits", "a map from each trait name to its EFO or MONDO id")
            traits = set()
        else:
            traits = {str(k) for k in raw["traits"]}
    significant = suggestive = None
    sig = raw.get("significance")
    if not isinstance(sig, dict):
        rule("significance", "a map with the p-value bounds significant (and suggestive)")
    else:
        significant, suggestive = _number(sig.get("significant")), _number(sig.get("suggestive"))
        if significant is None:
            rule("significance.significant", f"not a number: {sig.get('significant')!r}")
        if "suggestive" in sig and suggestive is None:
            rule("significance.suggestive", f"not a number: {sig.get('suggestive')!r}")
        if significant is not None and suggestive is not None and not significant < suggestive:
            rule("significance", f"significant ({significant:g}) is not below suggestive ({suggestive:g})")
    # every report section says how heritable its trait is, or why that is not known (Anton, 2026-12-20: "odd ratios on
    # which heretability?")
    named = {g: k for k, h in enumerate(heritability) for g in h.get("groups") or []}
    for g in sorted(named):
        if g not in groups:
            rule(f"heritability[{named[g]}].groups", f"{g!r} is not a group")
    for g in sorted(heritability_unknown):
        if g not in groups:
            rule(f"heritability_unknown.{g}", f"{g!r} is not a group")
        elif g in named:
            rule(f"heritability_unknown.{g}", f"heritability[{named[g]}] gives {g!r} a value")
    for g in sorted(set(groups) - set(named) - set(heritability_unknown)):
        rule(f"heritability.{g}", f"no heritability entry names group {g!r} and heritability_unknown does not say why")
    # a section carrying several figures draws several bars, one under the other, and `short` is the only text
    # telling them apart: lipidmetabolism showed a reader two bars both reading "Chinese adult twins", one of them
    # HDL and one triglycerides, with nothing on the page saying which (just-dna-lite/report-ui-builder, 654595170)
    for g in sorted(groups):
        seen: dict[str, int] = {}
        for k, h in enumerate(heritability):
            if g not in (h.get("groups") or []) or "short" not in h:
                continue
            cell = " ".join(str(h["short"]).lower().split())
            if cell in seen:
                rule(f"heritability[{k}].short", f"{h['short']!r} is also heritability[{seen[cell]}]'s cell "
                                                 f"in section {g!r}: two bars there would read the same")
            else:
                seen[cell] = k
    flags = raw.get("flags") or []
    if not isinstance(flags, list) or not all(isinstance(f, str) and f.strip(":") for f in flags):
        rule("flags", "a list of tokens; a token ending in ':' takes a value")
        flags = []
    # a module with diplotype rows: the phenotypes a pair may be given, why the drug is considered, how firmly
    phenotypes: dict[str, str] = {}
    phenotype_text: dict[str, dict] = {}
    raw_ph = raw.get("phenotypes")
    if raw_ph is not None:
        if not isinstance(raw_ph, dict) or not raw_ph:
            rule("phenotypes", "a map from each phenotype to {says: <the most a row may claim it means>}")
        else:
            for k, v in raw_ph.items():
                says = v.get("says") if isinstance(v, dict) else None
                if not isinstance(says, str) or not says.strip():
                    rule(f"phenotypes.{k}", "a map with says: the most a row may claim it means")
                    continue
                phenotypes[str(k)] = says
                # the reader's words for a line that names no drug: written once here, not once per allele pair
                written = {f: v.get(f) for f in ("headline", "conclusion") if f in v}
                if not written:
                    continue
                missing = [f for f in ("headline", "conclusion") if not isinstance(written.get(f), str) or not written[f].strip()]
                if missing:
                    rule(f"phenotypes.{k}", f"{', '.join(missing)}: a phenotype that writes the reader's words writes "
                                            "both a headline and a conclusion")
                    continue
                if len(written["headline"].split()) > 6:
                    rule(f"phenotypes.{k}.headline", f"{len(written['headline'].split())} words; at most six")
                if OR_ACRONYM.search(written["headline"]):
                    rule(f"phenotypes.{k}.headline", "names OR or HR: write the multiple, \"1.08× odds/copy\"")
                for f, text in written.items():
                    marker = MARKDOWN_IN_READER_TEXT.search(text)
                    if marker:
                        rule(f"phenotypes.{k}.{f}",
                             f"carries the Markdown {marker.group(0)!r}: the report prints it as the characters "
                             "themselves, so a reader sees the asterisks. Write the emphasis out in words")
                cites = v.get("cites")
                if not isinstance(cites, list) or not cites or not all(isinstance(c, str) and CITE.match(c) for c in cites):
                    rule(f"phenotypes.{k}.cites", "required: the quotes the reader's words rest on, <note key>#<quote id>")
                    continue
                phenotype_text[str(k)] = {**written, "cites": list(cites)}
                # a label two genes share ("Indeterminate") needs each gene's own words: `genes: {GENE: {headline,
                # conclusion, cites}}` overrides the phenotype's for that gene's lines, kept under "GENE\tphenotype"
                per_gene = v.get("genes")
                if per_gene is not None and not isinstance(per_gene, dict):
                    rule(f"phenotypes.{k}.genes", "a map from a gene to {headline, conclusion, cites}")
                    per_gene = None
                for gene, gv in (per_gene or {}).items():
                    where = f"phenotypes.{k}.genes.{gene}"
                    if not isinstance(gv, dict) or not all(isinstance(gv.get(f), str) and gv[f].strip()
                                                           for f in ("headline", "conclusion")):
                        rule(where, "both a headline and a conclusion")
                        continue
                    if len(gv["headline"].split()) > 6:
                        rule(f"{where}.headline", f"{len(gv['headline'].split())} words; at most six")
                    gc = gv.get("cites")
                    if not isinstance(gc, list) or not gc or not all(isinstance(c, str) and CITE.match(c) for c in gc):
                        rule(f"{where}.cites", "required: the quotes the reader's words rest on, <note key>#<quote id>")
                        continue
                    phenotype_text[f"{gene}\t{k}"] = {"headline": gv["headline"], "conclusion": gv["conclusion"],
                                                      "cites": list(gc)}
    clinical_contexts: dict[str, dict] = {}
    raw_cc = raw.get("clinical_contexts")
    if raw_cc is not None:
        if not isinstance(raw_cc, dict) or not raw_cc:
            rule("clinical_contexts", "a map from each context key to {exports, says}")
        else:
            exported: dict[str, str] = {}
            for k, v in raw_cc.items():
                if not isinstance(v, dict) or not all(isinstance(v.get(f), str) and v[f].strip() for f in ("exports", "says")):
                    rule(f"clinical_contexts.{k}", "a map with exports (the spec table's string) and says (the reader's words)")
                    continue
                ex = " ".join(v["exports"].split())
                if ex in exported:
                    rule(f"clinical_contexts.{k}", f"exports {ex!r}, as {exported[ex]} does: two keys, one context")
                exported[ex] = str(k)
                clinical_contexts[str(k)] = {"exports": ex, "says": v["says"]}
    strengths: list[str] = []
    raw_rs = raw.get("recommendation_strengths")
    if raw_rs is not None:
        if not isinstance(raw_rs, list) or not raw_rs or not all(isinstance(x, str) for x in raw_rs):
            rule("recommendation_strengths", f"a list drawn from {', '.join(RECOMMENDATION_STRENGTHS)}")
        else:
            for x in raw_rs:
                if x not in RECOMMENDATION_STRENGTHS:
                    rule("recommendation_strengths", f"{x!r} is not one of {', '.join(RECOMMENDATION_STRENGTHS)}")
            strengths = [x for x in raw_rs if x in RECOMMENDATION_STRENGTHS]
    release_drugs: list[str] | None = None
    raw_rd = raw.get("release_drugs")
    if raw_rd is not None:
        if not isinstance(raw_rd, list) or not raw_rd or not all(isinstance(x, str) and x.strip() for x in raw_rd):
            rule("release_drugs", "a list of the drugs this release exports, lower-cased")
        else:
            release_drugs = sorted({x.strip() for x in raw_rd})
            for x in release_drugs:
                if x != x.lower():
                    rule("release_drugs", f"{x!r}: lower-cased, as a row's drug is")
    waiting_drugs: list[str] = []
    raw_wd = raw.get("waiting_drugs")
    if raw_wd is not None:
        if not isinstance(raw_wd, list) or not all(isinstance(x, str) and x.strip() for x in raw_wd):
            rule("waiting_drugs", "a list of the drugs whose rows wait for a later release, lower-cased")
        elif release_drugs is None:
            rule("waiting_drugs", "only beside release_drugs: without that list every drug is exported and none waits")
        else:
            waiting_drugs = sorted({x.strip() for x in raw_wd})
            for x in waiting_drugs:
                if x != x.lower():
                    rule("waiting_drugs", f"{x!r}: lower-cased, as a row's drug is")
                if x in release_drugs:
                    rule("waiting_drugs", f"{x} is in release_drugs too: a drug is released or it waits")
    vocab = Vocab(
        tiers=tiers, neutral_tiers=set(neutral), groups=set(groups), directions=set(directions), scales=scales,
        traits=traits, significant=significant, suggestive=suggestive,
        flags_plain={f for f in flags if not f.endswith(":")}, flags_valued={f[:-1] for f in flags if f.endswith(":")}, priorities=priorities,
        seed_text_fixes=fixes, seed_values=seed_values, study_units=study_units, study_ancestry=study_ancestry, heritability=heritability,
        heritability_unknown=heritability_unknown, headline=headline,
        phenotypes=phenotypes, phenotype_text=phenotype_text, clinical_contexts=clinical_contexts,
        recommendation_strengths=strengths,
        release_drugs=release_drugs, waiting_drugs=tuple(waiting_drugs),
    )
    return vocab, bad


# ---------------------------------------------------------------------------------------------------------------
# Rows

VERDICTS = ("kept", "re-tiered", "dropped", "added")
EFFECT_MEASURES = ("OR", "HR", "beta")
EFFECT_MODELS = ("per_allele", "carrier", "unknown")  # unknown: the paper states no dosage model (model-reviewer 649825800)
STATES = ("risk", "protective", "neutral")
QUOTE_ABSENT = ("not_found", "unchecked", "other_claim", "licence_unclear")
ROLES = ("anchor", "replication", "null", "other")
ANCESTRIES = ("AFR", "AMR", "EAS", "EUR", "SAS")
SIGNIFICANCE = ("significant", "suggestive", "not_significant", "unknown")
INDEPENDENT = (True, False, "unknown")
COMPUTED_FLAGS = ("also_in", "eur_only_evidence")


def format_vocabularies(model) -> dict[str, frozenset[str]]:
    """Every closed vocabulary the format binds to one of `model`'s fields, read from the library.

    The list is never copied here. A hand-kept copy is what let `sample_unit: people` pass this check
    and refuse at export: the field had no list on our side at all, and the lists we do keep can drift
    from the library's the day it adds a member (`tests/test_format_vocabularies.py` holds each of ours
    against the library's). An open vocabulary (`closed: false`) is a set of suggestions, so a value
    outside it is legal and is not reported."""
    out: dict[str, frozenset[str]] = {}
    for name, marker in field_vocabularies(model).items():
        if marker.get("closed", True):
            out[name] = frozenset(str(o) for o in marker.get("options") or ())
    return out


STUDY_VOCABULARIES = format_vocabularies(StudyRow)
VARIANT_VOCABULARIES = format_vocabularies(VariantRow)
DIPLOTYPE_VOCABULARIES = format_vocabularies(DiplotypeRow)
PHARM_VOCABULARIES = format_vocabularies(PharmVariantRow)
# Two reasons a field is left out of the sweep, and both matter.
#
# Checked field by field above, with their own message or their own shape (a list, a bool), so the sweep
# would report one wrong value twice:
CHECKED_BY_HAND = frozenset({"ancestry", "effect_measure", "stat_significance", "direction", "clin_sig"})
# Translated by the export on the way out, so the authored word is ours and never reaches the format:
# `recommendation_strength: none` is written as the format's `no_recommendation` (export.diplotype_lines),
# and sweeping it would fail ten rows of a module that has been in production since 20 Dec. A field only
# belongs here while the export really does translate it.
TRANSLATED_ON_EXPORT = frozenset({"recommendation_strength"})  # tests/test_format_vocabularies.py holds the production rows against this
NOT_SWEPT = CHECKED_BY_HAND | TRANSLATED_ON_EXPORT
RSID = re.compile(r"^rs\d+$")
POSITION_NAME = re.compile(r"^(?:chr)?(?:[1-9]|1\d|2[0-2]|X|Y|MT?)-[1-9]\d*-[ACGTN]+-[ACGTN]+$")
# A module of another species names a row by that species' own chromosome: a cat's run A1 to F2 and a dog's 1 to
# 38, which the human rule above refuses. The name's shape is all this rule reads; whether the assembly holds such a
# contig is `check alleles`'s question, answered from the assembly's own report and never from a list kept here.
OTHER_POSITION_NAME = re.compile(r"^(?:chr)?[A-Za-z0-9]+-[1-9]\d*-[ACGTN]+-[ACGTN]+$")
HUMAN_BUILDS = frozenset({"GRCh38", "GRCh37", "hg38", "hg19"})
ALLELE = re.compile(r"^[ACGTN]+$")


def non_human_build(folder: Path) -> str | None:
    """The non-human assembly a module's rows stand on, or None for a human module or one that states no build.

    Read from the module's own files: `vocab.yaml`'s `rows_genome_build` where it has one, else the spec's
    `genome_build`. A module that states neither is held to the human rule, the stricter one."""
    for name, key in (("vocab.yaml", "rows_genome_build"), ("spec/module_spec.yaml", "genome_build")):
        path = folder / name
        if not path.is_file():
            continue
        try:
            value = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get(key)
        except yaml.YAMLError:
            continue
        if value:
            return None if str(value) in HUMAN_BUILDS else str(value)
    return None

ROW_FIELDS = frozenset({"rsid", "gene", "group", "trait", "verdict", "verdict_reason", "tier", "previous_tier",
                        "effect", "genotypes", "flags", "clinvar", "negatives", "studies"})
STUDY_FIELDS = frozenset({"note", "quote", "quote_absent", "role", "trait", "population", "ancestry",
                          "independent_of_anchor", "p_value", "p_value_num", "stat_significance", "effect_allele",
                          "effect_size", "effect_measure", "effect_unit", "ci", "study_design", "statistical_test",
                          "analysis_note",  # the curator's own record of the analysis: read here, exported nowhere
                          "proxy_rsid", "sample_size", "sample_unit", "n_cases", "curator"})
EFFECT_FIELDS = frozenset({"effect_allele", "effect_size", "effect_measure", "effect_unit", "effect_model",
                           "oriented_from", "direction", "weight_scale", "cites"})
GENOTYPE_FIELDS = frozenset({"genotype", "state", "phenotype", "conclusion", "weight", "effect_size",
                             "actionability", "conclusion_concise", "flags"})
# a diplotype row (docs/FORMATS.md): keyed on gene, allele pair and drug, one entry per clinical context
DIPLOTYPE_ROW_FIELDS = (ROW_FIELDS - {"rsid", "effect", "genotypes", "clinvar"}) | {"diplotype", "drug", "phenotype_call", "contexts"}
CONTEXT_FIELDS = frozenset({"clinical_context", "recommendation_strength", "state", "phenotype", "conclusion", "response"})
# a pharm-variant row (docs/FORMATS.md): keyed on one place of a gene and a drug, one entry per genotype and kind of effect
PHARM_ROW_FIELDS = (ROW_FIELDS - {"rsid", "effect", "genotypes", "clinvar"}) | {"pharm_variant", "drug", "calls"}
CALL_FIELDS = frozenset({"genotype", "phenotype_category", "annotation_id", "evidence_level", "requires_callable",
                         "phenotype", "conclusion", "response"})


def row_kind(row: dict) -> str:
    """`diplotype`, `pharm` or `variant`: which of the three row shapes of docs/FORMATS.md a row is written in."""
    return "diplotype" if "diplotype" in row else "pharm" if "pharm_variant" in row else "variant"


def pharm_file_stem(gene: str, rsid: str, drug: str) -> str:
    """`dpyd_rs3918290_fluorouracil`: the gene, the place and the drug; lower-cased, any other run of characters one
    underscore."""
    return "_".join(re.sub(r"[^a-z0-9]+", "_", x.lower()).strip("_") for x in (gene, rsid, drug))


def pharm_key(row: dict) -> tuple[str, str, str] | None:
    """(gene, rsid, drug) of a pharm-variant row, or None when the row does not state them."""
    d = row.get("pharm_variant")
    if not isinstance(d, dict):
        return None
    parts = (d.get("gene"), d.get("rsid"), row.get("drug"))
    return parts if all(isinstance(x, str) and x.strip() for x in parts) else None  # type: ignore[return-value]


def diplotype_file_stem(gene: str, a: str, b: str, drug: str) -> str:
    """`cyp2c19_17_2_clopidogrel`: the gene, both alleles without their star, the drug; lower-cased, any other run of
    characters one underscore."""
    return "_".join(re.sub(r"[^a-z0-9]+", "_", x.lower().replace("*", "")).strip("_") for x in (gene, a, b, drug))


def diplotype_key(row: dict) -> tuple[str, str, str, str] | None:
    """(gene, haplotype_a, haplotype_b, drug) of a diplotype row, or None when the row does not state them."""
    d = row.get("diplotype")
    if not isinstance(d, dict):
        return None
    parts = (d.get("gene"), d.get("haplotype_a"), d.get("haplotype_b"), row.get("drug"))
    return parts if all(isinstance(x, str) and x.strip() for x in parts) else None  # type: ignore[return-value]


def _flag_tokens(flags: object) -> set[str]:
    """The tokens of a `flags` list, written as {token, cites} or bare."""
    tokens = [f.get("token") if isinstance(f, dict) else f for f in (flags if isinstance(flags, list) else [])]
    return {t.strip() for t in tokens if isinstance(t, str)}


def _check_flags(c: "_RowCheck", flags: object, vocab: Vocab, at: str, of_row: set[str] | None = None) -> None:
    """A row's `flags`, or with `of_row` (the row's own tokens) one genotype's, which the export adds to the row's on
    that line alone. A token the row carries already is on every line; and the two that say which copies a figure
    belongs to are read on the row, so on a genotype they would be written and change nothing."""
    if not flags:
        return
    if not isinstance(flags, list):
        c.add(Kind.MALFORMED, at, "a list of {token, cites}")
        return
    for i, f in enumerate(flags):
        where = f"{at}[{i}]"
        entry = f if isinstance(f, dict) else {"token": f}
        token = entry.get("token")
        if not isinstance(token, str) or not token.strip():
            c.add(Kind.MISSING, f"{where}.token", "required")
            continue
        name, colon, value = token.partition(":")
        name = name.strip()
        if name in COMPUTED_FLAGS:
            c.add(Kind.RULE, where, f"{name} is computed by the check, never written")
            continue
        if colon:
            if name not in vocab.flags_valued:
                c.add(Kind.VOCAB, where, f"{name}: is not a value-taking token of the vocabulary")
            elif not value.strip():
                c.add(Kind.RULE, where, f"{name}: takes a value")
        elif name in vocab.flags_valued:
            c.add(Kind.RULE, where, f"{name}: takes a value, written {name}:<value>")
        elif name not in vocab.flags_plain:
            c.add(Kind.VOCAB, where, f"{name!r} is not a token of the vocabulary")
        if of_row is not None and token.strip() in of_row:
            c.add(Kind.RULE, where, f"{token.strip()} is on the row, so on every genotype already")
        if of_row is not None and name in NO_VALUE_PER_GENOTYPE:
            c.add(Kind.RULE, where, f"{name} is written on the row: it says what holds for all its genotypes")
        if isinstance(f, dict):
            c.take_cites(f, f"{where}.", required=False)


def _check_diplotype(c: "_RowCheck", path: Path, row: dict, vocab: Vocab, dropped: bool) -> None:
    """What a diplotype row has in place of rsid, effect and genotypes: the pair, the drug, the phenotype call and one
    entry per clinical context."""
    from just_dna_format.pgx import validate_haplotype_name
    for k in ("effect", "genotypes", "rsid"):
        if k in row:
            c.add(Kind.RULE, k, "a diplotype row carries diplotype, drug, phenotype_call and contexts instead")
    d = row.get("diplotype")
    if not isinstance(d, dict):
        c.add(Kind.MALFORMED, "diplotype", "a map with gene, haplotype_a and haplotype_b")
        return
    c.unknown_fields(d, frozenset({"gene", "haplotype_a", "haplotype_b"}), "diplotype.")
    names = []
    for k in ("haplotype_a", "haplotype_b"):
        v = c.need(d, k, "diplotype.")
        if isinstance(v, str):
            try:
                validate_haplotype_name(v, k)
                names.append(v)
            except ValueError as e:
                c.add(Kind.RULE, f"diplotype.{k}", str(e).splitlines()[0])
        elif v is not None:
            c.add(Kind.RULE, f"diplotype.{k}", f"{v!r} is not a string: quote a star allele, '*2'")
    if len(names) == 2 and names[0] > names[1]:
        c.add(Kind.RULE, "diplotype", f"{names[0]}/{names[1]}: just-dna-format keys the pair sorted as text, "
                                      f"{names[1]}/{names[0]}")
    gene = c.need(d, "gene", "diplotype.")
    if isinstance(gene, str) and isinstance(row.get("gene"), str) and gene != row["gene"]:
        c.add(Kind.RULE, "diplotype.gene", f"{gene}, but the row's gene is {row['gene']}")
    drug = c.need(row, "drug", "")
    if drug is not None and (not isinstance(drug, str) or drug != drug.strip().lower()):
        c.add(Kind.RULE, "drug", f"{drug!r}: one medicine, lower-cased")
    elif isinstance(drug, str) and vocab.release_drugs is not None and drug not in vocab.release_drugs \
            and drug not in vocab.waiting_drugs and not dropped:
        c.add(Kind.RULE, "drug", f"{drug} is not in vocab.yaml release_drugs ({', '.join(vocab.release_drugs)}) "
                                 "nor in waiting_drugs: the export would leave this row out without saying so")
    key = diplotype_key(row)
    if key is not None and len(names) == 2 and path.stem != diplotype_file_stem(*key):
        c.add(Kind.MISNAMED, "", f"holds {key[0]} {key[1]}/{key[2]} {key[3]}; the file is named {path.name}, "
                                 f"not {diplotype_file_stem(*key)}.yaml")
    call = row.get("phenotype_call")
    if call is None:
        if not dropped:
            c.add(Kind.MISSING, "phenotype_call", "required")
    elif not isinstance(call, dict):
        c.add(Kind.MALFORMED, "phenotype_call", "a map with phenotype and cites")
    else:
        c.unknown_fields(call, frozenset({"phenotype", "cites"}), "phenotype_call.")
        c.closed(c.need(call, "phenotype", "phenotype_call."), vocab.phenotypes, "phenotype_call.phenotype", Kind.VOCAB)
        c.take_cites(call, "phenotype_call.", required=True)
    contexts = row.get("contexts")
    if contexts is None:
        if not dropped:
            c.add(Kind.MISSING, "contexts", "required")
        return
    if not isinstance(contexts, list) or not contexts:
        c.add(Kind.MALFORMED, "contexts", "a list, one entry per clinical context the row has read")
        return
    seen: set[str] = set()
    for i, e in enumerate(contexts):
        where = f"contexts[{i}]."
        if not isinstance(e, dict):
            c.add(Kind.MALFORMED, f"contexts[{i}]", "a map")
            continue
        c.unknown_fields(e, CONTEXT_FIELDS, where)
        cc = c.need(e, "clinical_context", where)
        if c.closed(cc, vocab.clinical_contexts, f"{where}clinical_context", Kind.VOCAB):
            if cc in seen:
                c.add(Kind.RULE, f"{where}clinical_context", f"{cc} is written twice")
            seen.add(cc)
        c.closed(c.need(e, "recommendation_strength", where), vocab.recommendation_strengths,
                 f"{where}recommendation_strength", Kind.VOCAB)
        c.closed(c.need(e, "state", where), STATES, f"{where}state")
        c.format_vocab(e, DIPLOTYPE_VOCABULARIES, where)
        headline = c.need(e, "phenotype", where)
        if isinstance(headline, str):
            if len(headline.split()) > 6:
                c.add(Kind.RULE, f"{where}phenotype", f"{len(headline.split())} words; at most six")
            if OR_ACRONYM.search(headline):
                c.add(Kind.RULE, f"{where}phenotype", "names OR or HR: write the multiple, \"1.08× odds/copy\"")
        c.need(e, "conclusion", where)


def _check_pharm(c: "_RowCheck", path: Path, row: dict, vocab: Vocab, dropped: bool) -> None:
    """What a pharm-variant row has in place of rsid, effect and genotypes: the place, the drug and one entry per
    genotype and kind of effect."""
    for k in ("effect", "genotypes", "rsid"):
        if k in row:
            c.add(Kind.RULE, k, "a pharm-variant row carries pharm_variant, drug and calls instead")
    d = row.get("pharm_variant")
    if not isinstance(d, dict):
        c.add(Kind.MALFORMED, "pharm_variant", "a map with gene and rsid")
        return
    c.unknown_fields(d, frozenset({"gene", "rsid"}), "pharm_variant.")
    rsid = c.need(d, "rsid", "pharm_variant.")
    if rsid is not None and (not isinstance(rsid, str) or not RSID.match(rsid)):
        c.add(Kind.RULE, "pharm_variant.rsid", f"{rsid!r} is not rs<digits>")
    gene = c.need(d, "gene", "pharm_variant.")
    if isinstance(gene, str) and isinstance(row.get("gene"), str) and gene != row["gene"]:
        c.add(Kind.RULE, "pharm_variant.gene", f"{gene}, but the row's gene is {row['gene']}")
    drug = c.need(row, "drug", "")
    if drug is not None and (not isinstance(drug, str) or drug != drug.strip().lower()):
        c.add(Kind.RULE, "drug", f"{drug!r}: one medicine, lower-cased")
    elif isinstance(drug, str) and vocab.release_drugs is not None and drug not in vocab.release_drugs \
            and drug not in vocab.waiting_drugs and not dropped:
        c.add(Kind.RULE, "drug", f"{drug} is not in vocab.yaml release_drugs ({', '.join(vocab.release_drugs)}) "
                                 "nor in waiting_drugs: the export would leave this row out without saying so")
    key = pharm_key(row)
    if key is not None and path.stem != pharm_file_stem(*key):
        c.add(Kind.MISNAMED, "", f"holds {key[0]} {key[1]} {key[2]}; the file is named {path.name}, "
                                 f"not {pharm_file_stem(*key)}.yaml")
    calls = row.get("calls")
    if calls is None:
        if not dropped:
            c.add(Kind.MISSING, "calls", "required")
        return
    if not isinstance(calls, list) or not calls:
        c.add(Kind.MALFORMED, "calls", "a list, one entry per genotype and kind of effect the row has read")
        return
    seen: set[tuple[str, str, str]] = set()
    for i, e in enumerate(calls):
        where = f"calls[{i}]."
        if not isinstance(e, dict):
            c.add(Kind.MALFORMED, f"calls[{i}]", "a map")
            continue
        c.unknown_fields(e, CALL_FIELDS, where)
        genotype = c.need(e, "genotype", where)
        if genotype is not None:
            alleles = genotype.split("/") if isinstance(genotype, str) else []
            if not 1 <= len(alleles) <= 2 or not all(ALLELE.match(a) for a in alleles):
                c.add(Kind.RULE, f"{where}genotype", f"{genotype!r}: one or two alleles of A, C, G, T, joined by a slash")
            elif alleles != sorted(alleles):
                c.add(Kind.RULE, f"{where}genotype", f"{genotype}: just-dna-format keys a genotype sorted, "
                                                     f"{'/'.join(sorted(alleles))}")
        category = c.need(e, "phenotype_category", where)
        c.format_vocab(e, PHARM_VOCABULARIES, where)
        annotation = e.get("annotation_id")
        if annotation is not None and not isinstance(annotation, str):
            c.add(Kind.RULE, f"{where}annotation_id", f"{annotation!r} is not a string: quote the source's accession")
        if "requires_callable" in e and not isinstance(e["requires_callable"], bool):
            c.add(Kind.RULE, f"{where}requires_callable", "true or false")
        k = (str(genotype), str(category), str(annotation or ""))
        if genotype is not None and category is not None:
            if k in seen:
                c.add(Kind.RULE, f"{where}genotype", f"{genotype} {category} is written twice"
                                                     + (f" for annotation {annotation}" if annotation else ""))
            seen.add(k)
        headline = c.need(e, "phenotype", where)
        if isinstance(headline, str):
            if len(headline.split()) > 6:
                c.add(Kind.RULE, f"{where}phenotype", f"{len(headline.split())} words; at most six")
            if OR_ACRONYM.search(headline):
                c.add(Kind.RULE, f"{where}phenotype", "names OR or HR: write the multiple, \"1.08× odds/copy\"")
        c.need(e, "conclusion", where)


def expected_significance(p: float, vocab: Vocab) -> str | None:
    """The label the module's bounds give a p-value: significant below its bound, suggestive below its bound,
    otherwise not_significant. None when the vocabulary has no usable significant bound."""
    if vocab.significant is None:
        return None
    if p < vocab.significant:
        return "significant"
    if vocab.suggestive is not None and p < vocab.suggestive:
        return "suggestive"
    return "not_significant"


def _present(value: object) -> bool:
    return value is not None and not (isinstance(value, (str, list, dict)) and not value)


class _RowCheck:
    """One row's findings, its cites collected to resolve against the corpus afterwards."""

    def __init__(self, module: str, path: Path, vocab: Vocab) -> None:
        self.module, self.path, self.vocab = module, path, vocab
        self.findings: list[Finding] = []
        self.cites: list[tuple[str, str]] = []  # (where, cite)
        # (where, the database records the tier cites): a text saying "each copy" on a row with no effect entry, which
        # stands only where one of those records states a per-copy figure; settled once the corpus is read
        self.per_copy_pending: list[tuple[str, list[str]]] = []

    def add(self, kind: Kind, where: str, detail: str) -> None:
        self.findings.append(Finding(kind, self.module, self.path, where, detail))

    def need(self, mapping: dict, key: str, where: str) -> object:
        value = mapping.get(key)
        if not _present(value):
            self.add(Kind.MISSING, f"{where}{key}", "required")
            return None
        return value

    def closed(self, value: object, allowed, where: str, kind: Kind = Kind.RULE) -> bool:
        if value is None:
            return False
        if value not in allowed:
            shown = ", ".join(sorted(str(a) for a in allowed)) or "(none)"
            self.add(kind, where, f"{value!r} is not one of {shown}")
            return False
        return True

    def format_vocab(self, mapping: dict, vocabularies: dict[str, frozenset[str]], where: str) -> None:
        """Each value the format draws from a closed list, against the library's own list for that field.

        The export parses every line through the format's models, so a value outside one of these is a
        refusal there and nothing is written. Reporting it here names the row and the field instead of
        the whole module."""
        for key, allowed in sorted(vocabularies.items()):
            if key in NOT_SWEPT or key not in mapping:
                continue
            value = mapping[key]
            if value is None or value == "":
                continue
            self.closed(str(value), allowed, f"{where}{key}")

    def unknown_fields(self, mapping: dict, known: frozenset[str], where: str) -> None:
        for k in sorted(set(map(str, mapping)) - known):
            self.add(Kind.UNKNOWN_FIELD, f"{where}{k}", "a field docs/FORMATS.md does not name")

    def take_cites(self, mapping: dict, where: str, required: bool) -> None:
        cites = mapping.get("cites")
        if cites is None or cites == []:
            if required:
                self.add(Kind.MISSING, f"{where}cites", "required: the quotes this rests on")
            return
        if not isinstance(cites, list):
            self.add(Kind.MALFORMED, f"{where}cites", "a list of <note key>#<quote id>")
            return
        for c in cites:
            if not isinstance(c, str) or not CITE.match(c):
                self.add(Kind.RULE, f"{where}cites", f"{c!r} is not <note key>#<quote id>")
            else:
                self.cites.append((f"{where}cites", c))


_NUM = r"\d+(?:\.\d+)?(?:\s*[eE]\s*[-−–]?\d+|\s*[×x·]\s*10\s*\^?\s*[-−–]?\d+)?"
P_IN_TEXT = re.compile(r"(?<![\w.])[Pp](?:[- ]value)?\s*(?:=|of)\s*(" + _NUM + r")")
SIGNED_IN_TEXT = re.compile(r"(?<![\w.])([+−–-])\s?(\d+\.\d+)(?:\s+per\s+([ACGT]+)\s+copy)?")
# an odds ratio as printed: "OR 1.08", "odds ratio of 1.08", or the multiple a headline writes since 2026-12-20
# ("1.08×/copy", "4.22× the odds")
OR_IN_TEXT = re.compile(r"(?<![\w.])(?:OR|odds ratio)\s*(?:=|of)?\s*(\d+\.\d+)|(?<![\w.])(\d+\.\d+)\s*×(?!\s*10)")
#: Markdown a reader meets as the characters themselves. 84 conclusions across three modules shipped `**like
#: this**` and the report printed the asterisks (the model-reviewer, 2026-12-23, reading both Bones files).
#: **Paired markers only, and never a lone asterisk**: a star allele is written `*25`, and `*1/*3` holds two
#: asterisks that an italic pattern would read as emphasis around `1/`, which would refuse every pharmacogenomic
#: row in the repository. Curator-facing text (`verdict_reason`) is not checked and may hold Markdown freely:
#: 21 rows do, and they are written for whoever checks our work, not for a reader.
MARKDOWN_IN_READER_TEXT = re.compile(r"\*\*.+?\*\*|__.+?__|`[^`]+`", re.S)
OR_ACRONYM = re.compile(r"\b(?:OR|HR)\b")  # a headline never names the measure (Anton, 2026-12-20: "do you fucking really
                                            # think that users understand what OR acronym is")


def _parse_number(text: str) -> tuple[float, int] | None:
    """A number as printed, and its significant digits (what the text claims to know)."""
    t = re.sub(r"\s+", "", text).replace("−", "-").replace("–", "-")
    m = re.fullmatch(r"(\d+(?:\.\d+)?)(?:[eE](-?\d+)|[×x·]10\^?(-?\d+))?", t)
    if not m:
        return None
    mantissa, exp = m.group(1), m.group(2) or m.group(3)
    digits = len(mantissa.replace(".", "").lstrip("0")) or 1
    return float(mantissa) * (10 ** int(exp) if exp else 1), digits


def _agrees(printed: float, digits: int, actual: float, decimals: int | None = None) -> bool:
    """The printed value is the actual one rounded as printed (decimals for a fixed-point effect, else significant
    digits); a printed value with more precision than the field is held to the field."""
    if decimals is not None:
        return abs(round(actual, decimals) - printed) < 10 ** -decimals / 2 + 1e-12
    if actual == 0:
        return printed == 0
    return float(f"{actual:.{digits}g}") == float(f"{printed:.{digits}g}")


def text_number_problems(text: str, row: dict) -> list[str]:
    """Each p-value, signed effect and odds ratio a genotype's text prints, held against the row's own fields: a number
    the text prints that no field carries is one typed in, not copied (docs/FORMATS.md, the real-values rule)."""
    studies = [s for s in row.get("studies") or [] if isinstance(s, dict)]
    effects = [e for e in [row.get("effect")] + studies if isinstance(e, dict)]
    ps = [v for v in (_number(s.get("p_value_num", s.get("p_value"))) for s in studies) if v is not None]
    signed = [(e.get("effect_allele"), v) for e in effects
              if e.get("effect_measure") == "beta" and (v := _number(e.get("effect_size"))) is not None]
    ors = [v for e in effects if e.get("effect_measure") in ("OR", "HR") and (v := _number(e.get("effect_size")))]
    problems: list[str] = []
    for m in P_IN_TEXT.finditer(text):
        got = _parse_number(m.group(1))
        if got and not any(_agrees(got[0], got[1], p) for p in ps):
            problems.append(f"prints P = {m.group(1)}, which no study of the row carries ({', '.join(f'{p:.3g}' for p in ps) or 'none'})")
    for m in SIGNED_IN_TEXT.finditer(text):
        sign = -1.0 if m.group(1) in "−–-" else 1.0
        value, decimals, allele = sign * float(m.group(2)), len(m.group(2).split(".")[1]), m.group(3)
        if allele:  # per copy of a named allele: the effect allele's beta, or its negative for the other allele
            wanted = [b if allele == ea else -b for ea, b in signed if isinstance(ea, str)]
        else:  # a genotype against another: one or two copies' worth, either sign
            wanted = [k * b for _, b in signed for k in (1, -1, 2, -2)]
        if not any(_agrees(value, 0, w, decimals) for w in wanted):
            where = f" per {allele} copy" if allele else ""
            problems.append(f"prints {m.group(0).strip()}, which no beta of the row gives{where}")
    for m in OR_IN_TEXT.finditer(text):
        number = m.group(1) or m.group(2)
        printed = float(number); decimals = len(number.split(".")[1])
        if not any(_agrees(printed, 0, o, decimals) or _agrees(printed, 0, 1 / o, decimals) for o in ors):
            problems.append(f"prints odds {number}, which no odds or hazard ratio of the row (or its inverse) gives")
    return problems


COPIES_IN_HEADLINE = re.compile(r"\b([ACGT]+) cop(?:y|ies)\b")


def row_effect_allele(row: dict) -> str | None:
    """The allele the row's effect is stated for: its own effect's, else its anchor study's; None when neither names one."""
    effect = row.get("effect")
    if isinstance(effect, dict) and isinstance(effect.get("effect_allele"), str):
        return effect["effect_allele"]
    anchor = next((s for s in row.get("studies") or [] if isinstance(s, dict) and s.get("role") == "anchor"), None)
    return anchor.get("effect_allele") if anchor and isinstance(anchor.get("effect_allele"), str) else None


def headline_allele_problems(headline: str, row: dict) -> list[str]:
    """Each allele a headline counts copies of that is not the row's effect allele: the report bolds the effect allele
    beside the headline, and a count of the other one reads as a contradiction (docs/FORMATS.md, the real-values rule)."""
    allele = row_effect_allele(row)
    if allele is None:
        return []
    return [f"counts {m.group(0)}; the row's effect allele is {allele}, whose copies the headline counts"
            for m in COPIES_IN_HEADLINE.finditer(headline) if m.group(1) != allele]


# a failure since 2026-12-14, once every module stood at zero (ROADMAP RM16)
PER_COPY_KIND = Kind.RULE
PMID_IN_TEXT = re.compile(r"\bPMID[\s:#-]*(\d{6,9})\b", re.I)
ANALYSIS_NAMED = re.compile(r"\bmarginal\b|\bunconditional\b|\bjoint\b", re.I)  # the text says which numbers are which
CONDITIONAL = re.compile(r"\bconditional|\bCOJO\b|\bconditioned on\b", re.I)
# a unit that says the model is not known ("per copy not stated", "dosage model unknown") states none (model-reviewer 649825273)
NO_MODEL = re.compile(r"\b(not stated|unknown|unclear|not given|not reported|assumed|unconfirmed)\b|\?", re.I)
PER_COPY_CLAIM = re.compile(r"/copy\b|\beach copy\b|\bper copy\b|\b\d+(?:\.\d+)? each\)", re.I)


PER_COPY_DETAIL = ("says per copy, but the row's effect states no per-copy model "
                   "(effect_unit naming per copy or per allele, or effect_model per_allele with a unit)")
PER_COPY_RECORD = re.compile(r"per (copy|allele|alt allele|additional)|per-allele|additive", re.I)


def _database_cites(row: dict) -> list[str]:
    """The database records a row's tier cites (`db-<name>#qN`). A row whose scan prints no size keeps no effect entry,
    since a database record cannot be a study line; its reader's text may still give the record's figure."""
    tier = row.get("tier") if isinstance(row.get("tier"), dict) else {}
    return [c for c in tier.get("cites") or [] if isinstance(c, str) and c.startswith("db-")]


def record_states_per_copy(notes: dict, cites: list[str]) -> bool:
    """Whether a cited database record's own line gives its figure per copy ("beta 0.0978 per alt allele"), in a
    part of the line that does not also say the model is unknown. A record the corpus does not hold states nothing."""
    for cite in cites:
        m = CITE.match(cite)
        quote = notes[m["note"]].quotes.get(m["quote"]) if m and m["note"] in notes else None
        if quote and any(PER_COPY_RECORD.search(part) and not NO_MODEL.search(part) for part in re.split(r"[;,|]", quote.text)):
            return True
    return False


def _states_per_copy(row: dict, text: str = "") -> bool:
    """Whether the row's effect, or its anchor study, states an additive model in its unit: what a text saying "per copy"
    or "each copy" rests on (model-reviewer, 2026-12-14: per-copy labels beside papers that state no model)."""
    effect = row.get("effect") if isinstance(row.get("effect"), dict) else {}
    anchor = next((s for s in row.get("studies") or [] if isinstance(s, dict) and s.get("role") == "anchor"), {})
    units = [str(x.get("effect_unit") or "") for x in (effect, anchor)]
    if not effect:  # a legacy row with no effect: the study whose odds ratio the text prints (curator, 649827808)
        # the odds ratios the row's own texts print, any genotype: a conclusion saying "each copy" may leave the number
        # to its headline
        texts = [text] + [str(g.get(f) or "") for g in row.get("genotypes") or [] if isinstance(g, dict)
                          for f in ("phenotype", "conclusion")]
        printed = [m.group(1) or m.group(2) for t in texts for m in OR_IN_TEXT.finditer(t)]
        for s in row.get("studies") or []:
            size = _number(s.get("effect_size")) if isinstance(s, dict) and s.get("effect_measure") in ("OR", "HR") else None
            if size and any(_agrees(float(o), 0, v, len(o.split(".")[1])) for o in printed for v in (size, 1 / size)):
                units.append(str(s.get("effect_unit") or ""))
    if effect.get("effect_model") == "unknown":
        return False
    # the doubt must sit in the clause that names the model: "…per copy of the effect allele; the scale is not stated"
    # states a per-copy model, "…; per copy not stated" does not
    clauses = [c for u in units for c in re.split(r"[;,]", u)]
    return any(re.search(r"per (copy|allele|additional)|per-allele|additive", c, re.I)
               and not NO_MODEL.search(c) for c in clauses)


# RM16. Anton, 2026-12-13, reading coronary 2.3.8, where a headline said only "Slightly higher coronary risk": "in
# short description we want some real signal". So a genotype that carries the effect allele, on a row that measures an
# effect, fails when its headline prints no value. What counts as a value was settled on desk
# https://github.com/longevity-genie/desk/issues/227 (2026-12-18): a number belongs in a headline when a reader can
# picture its unit, and a coefficient in standard deviations gives the direction in words instead. So this rule asks
# for odds or a hazard as a multiple, or a beta in an everyday unit, and never asks a standard deviation back.
HEADLINE_VALUE_KIND = Kind.RULE
# the study could not estimate this genotype (no homozygote observed): the headline says so, and no number exists to ask for
NO_ESTIMATE = re.compile(r"\b(unknown|not known|no estimate|not estimated|not measured|not studied|uncertain)\b", re.I)
# A row that already says, in a field, that its number cannot be attached to a count of copies: `strand_unconfirmed`
# leaves which allele carries the effect unsettled, and `dosage_model_poor` means one copy does not do a copy's share.
# Both headline their genotypes without a value on purpose, and the rule reads the flag rather than the prose: the two
# tokens are the ones the rows carry for this reason (sweep of every module's flags, 2026-12-22).
NO_VALUE_PER_GENOTYPE = frozenset({"strand_unconfirmed", "dosage_model_poor"})
COUNTED_COPIES = re.compile(r"\b\d+ [ACGT]+\b(?: cop(?:y|ies))?", re.I)  # "1 T copies": the count, not the effect


def headline_entry(row: dict, vocab: Vocab) -> dict | None:
    """The vocabulary's headline entry for the row's trait, as `generated_headline` finds it; None where the
    vocabulary writes no headline for it, and the check therefore cannot tell what unit a reader would meet."""
    spec = vocab.headline
    if not spec:
        return None
    trait = row.get("trait")
    if trait in spec:
        return spec[trait]
    return next(iter(spec.values())) if len(spec) == 1 else None


def own_figure_problems(g: dict, row: dict, unweighted: bool) -> list[str]:
    """A genotype's own `effect_size` (two copies of factor V Leiden: 11.45, where the row's 4.22 is for one copy).

    It rests on a study of the row that states the same figure for the same allele in the same measure, with a unit
    saying which carriers it is for. A weighted row has none: its weight is counted per copy from the row's figure."""
    effect = row.get("effect") if isinstance(row.get("effect"), dict) else {}
    size, allele, measure = _number(g.get("effect_size")), effect.get("effect_allele"), effect.get("effect_measure")
    if size is None:
        return [f"{g.get('effect_size')!r} is not a number"]
    if not allele or not measure:
        return ["the row has no effect for this genotype's figure to belong to"]
    out = []
    if not unweighted:
        out.append("only on a row whose scale weighs nothing: a weight is counted from the row's one figure")
    if allele not in str(g.get("genotype")).split("/"):
        out.append(f"{g.get('genotype')} carries no {allele}, so it has no effect of its own")
    if not any(isinstance(s, dict) and _number(s.get("effect_size")) == size and s.get("effect_allele") == allele
               and s.get("effect_measure") == measure and _present(s.get("effect_unit")) for s in row.get("studies") or []):
        out.append(f"no study of the row states {measure} {g['effect_size']} for {allele} with its effect_unit")
    return out


def headline_prints_a_value(headline: str) -> bool:
    """Whether a number survives once the count of effect-allele copies is taken out: "1 T" is the genotype, not the
    effect, so a headline reading "Higher odds: 1 T" prints no value."""
    return any(ch.isdigit() for ch in COUNTED_COPIES.sub("", headline))


def headline_value_problems(headline: str, row: dict, genotype: object, vocab: Vocab) -> list[str]:
    """The one RM16 rule: see HEADLINE_VALUE_KIND above. Silent wherever the answer is not known: a row with no
    measured effect, a row flagged as giving no value per genotype, a genotype carrying no copy of the effect allele,
    an effect of exactly no change, a measure that is neither odds nor a beta, and a beta whose unit the vocabulary
    does not give."""
    effect = row.get("effect") if isinstance(row.get("effect"), dict) else None
    allele = effect.get("effect_allele") if effect else None
    size = _number(effect.get("effect_size")) if effect else None
    if not allele or not isinstance(allele, str) or size is None:
        return []
    if any(isinstance(f, dict) and f.get("token") in NO_VALUE_PER_GENOTYPE for f in row.get("flags") or []):
        return []
    if not isinstance(genotype, str) or genotype.split("/").count(allele) == 0:
        return []
    measure = effect.get("effect_measure")
    if measure in ("OR", "HR"):
        if size == 1:  # no measured change: the headline says that in words
            return []
        want = "the odds as a multiple" if measure == "OR" else "the risk as a multiple"
    elif measure == "beta":
        entry = headline_entry(row, vocab)
        unit = entry.get("unit") if entry else None
        if entry is None or size == 0 or abstract_unit(unit):
            return []  # a coefficient in standard deviations gives the direction in words (desk 227)
        want = f"the effect in {unit}"
    else:
        return []
    if headline_prints_a_value(headline) or NO_ESTIMATE.search(headline):
        return []
    return [f"carries {allele}, and the row measures an effect, but the headline prints no value: give {want} "
            f"(Anton, 2026-12-13; settled on desk https://github.com/longevity-genie/desk/issues/227)"]


# How a headline says that the person's version is not known: the words the modules' own rows use.
NOT_MATCHED = re.compile(r"\b(cannot be matched|unresolved|unverified)\b", re.I)


def mirror_letter_problems(headline: object, state: object, row: dict, genotype: object) -> list[tuple[str, str]]:
    """(field, why) where a result tells a person which version they carry at a spot that cannot say.

    A and T, and C and G, are each other's letter on the opposite strand. Where a row is flagged `strand_unconfirmed`,
    two of the same letter may be two copies of the version the study counted or none, so the headline says that it
    cannot be matched and the state is neutral. One of each is one copy on either strand and is not touched. The
    review of bodybuilding 2.0.5 found results that told people anyway, in seven modules (2026-12-25)."""
    if not isinstance(genotype, str) or not any(isinstance(f, dict) and f.get("token") == "strand_unconfirmed"
                                                for f in row.get("flags") or []):
        return []
    letters = {a.upper() for g in row.get("genotypes") or [] if isinstance(g, dict)
               for a in str(g.get("genotype") or "").split("/")}
    if letters not in ({"A", "T"}, {"C", "G"}) or len(set(genotype.upper().split("/"))) != 1:
        return []
    out = []
    if state in ("risk", "protective"):
        out.append(("state", f"{genotype} at a mirror-letter spot cannot be told apart from its opposite: neutral, not {state}"))
    if isinstance(headline, str) and not (NOT_MATCHED.search(headline) or NO_ESTIMATE.search(headline)):
        out.append(("phenotype", f"{genotype} at a mirror-letter spot may be two copies of the studied version or none, and "
                                 f"the headline {headline!r} says which: write \"<trait>: cannot be matched\""))
    return out


HEADLINE_WAY = re.compile(r"^(higher|lower)\b[^:]*\b(?:odds|risk)\b", re.I)
AGAINST = {"higher": "protective", "lower": "risk"}
A_MULTIPLE = re.compile(r"\d\s?×|×\s?\d")


X_SHARED = 2_781_479, 155_701_383  # GRCh38: below the first and from the second, X carries what Y does, two copies in anyone
TWO_COPIES = re.compile(r"\btwo (?:\w+ )?copies\b", re.I)
TWO_IN_HEADLINE = re.compile(r"\b2 (?:copies|[ACGT]+)\b")
ONE_X = re.compile(r"\bone X\b|\bX chromosome\b")


def named_places(folder: Path) -> dict[str, tuple[str, int]]:
    """Each rs number's chromosome and position, from the module's enriched `spec/resolution.csv`."""
    path, out = folder / "spec" / "resolution.csv", {}
    if path.is_file():
        with path.open(encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                if r.get("rsid") and (r.get("start") or "").isdigit():
                    out[r["rsid"]] = r["chrom"].removeprefix("chr"), int(r["start"])
    return out


def one_x_findings(path: Path, module: str, row: dict, places: dict[str, tuple[str, int]]) -> list[Finding]:
    """A row on the X chromosome whose words for two of one letter say two copies and nothing for a person with one X.

    Most men have one X, and a file may write its one letter twice: twenty-two places of five modules told them "two
    copies" until 27 December 2026. A row with an rs number no `resolution.csv` places is unverified, never passed."""
    said = [(g, str(g.get("phenotype") or ""), str(g.get("conclusion") or "")) for g in row.get("genotypes") or []
            if isinstance(g, dict) and len(a := str(g.get("genotype") or "").split("/")) == 2 and a[0] == a[1]]
    faults = [(g.get("genotype"), field) for g, head, text in said
              for field, bad in (("conclusion", TWO_COPIES.search(text) and not ONE_X.search(text)),
                                 ("phenotype", TWO_IN_HEADLINE.search(head))) if bad]
    if not faults:
        return []
    named = POSITION_NAME.match(path.stem)
    place = places.get(str(row["rsid"])) if row.get("rsid") else (
        (path.stem.split("-")[0].removeprefix("chr"), int(path.stem.split("-")[1])) if named else None)
    if place is None:
        return [Finding(Kind.UNVERIFIED, module, path, "genotypes", "no place is known for this variant yet, so whether it is "
                        "on the X chromosome, where most men have one copy, is unknown")]
    if place[0] != "X" or not X_SHARED[0] < place[1] < X_SHARED[1]:
        return []
    return [Finding(Kind.RULE, module, path, f"genotypes[{gt}].{field}",
                    "this spot is on the X chromosome, of which most men have one copy, and a file may write that letter "
                    "twice: " + ("say what the file shows, then what it means with two X chromosomes and with one"
                                 if field == "conclusion" else "write the letters the file shows, not a count of two"))
            for gt, field in faults]


def headline_result_problems(headline: object, state: object, row: dict) -> list[str]:
    """Where a headline and the result under it disagree (the review of coronary 2.4.6, 2026-12-25).

    "Lower odds" on a result marked risk, or "Higher odds" on one marked protective: rs964184 counted C in its headline
    and G in its state, and production showed both. A neutral state is left alone, since many modules mark a small
    effect neutral on purpose. And a multiple in the headline of a row whose `effect_size` is empty: the report then
    prints the figure and says under it that the module holds no size."""
    if not isinstance(headline, str):
        return []
    out = []
    way = HEADLINE_WAY.match(headline.strip())
    if way and state == AGAINST[way[1].lower()]:
        out.append(f"the headline {headline!r} says {way[1].lower()} and the result is marked {state}: count one letter in both")
    effect = row.get("effect") if isinstance(row.get("effect"), dict) else {}
    if A_MULTIPLE.search(headline) and _number(effect.get("effect_size")) is None:
        out.append(f"the headline {headline!r} prints a figure and the row's effect.effect_size is empty: "
                   "fill the size, or take the figure out")
    return out


def genotype_headline(row: dict, g: dict, vocab: Vocab) -> str | None:
    """The headline the export writes for a genotype the row gives none (just_dna_curation.headline)."""
    from just_dna_curation.headline import generated_headline
    if not vocab.headline or not isinstance(g.get("genotype"), str):
        return None
    return generated_headline(row, g["genotype"], vocab.headline, _states_per_copy(row))


def _row_scale(row: dict, vocab: Vocab) -> str | None:
    effect = row.get("effect")
    if isinstance(effect, dict) and isinstance(effect.get("weight_scale"), str):
        return effect["weight_scale"]
    group = row.get("group")
    return vocab.scale_of_group(group) if isinstance(group, str) else None


NO_PREVIOUS_TIER = "none"  # previous_tier on a re-tiered row whose seed lines carry no tier: flag


def study_text_flags(own: str, text: str, has_numbers: bool) -> list[str]:
    """What a study's design or test text makes worth a reviewer's look: another paper's PMID in it, or a conditional
    analysis named while numbers are given and the text does not say which analysis each comes from."""
    flags = []
    others = sorted(set(PMID_IN_TEXT.findall(text)) - {own})
    if others:  # flagged for review, not failed: a design text may rightly name a source cohort's paper
        flags.append(f"names PMID {', '.join(others)}, not this study's own paper ({own or 'no PMID'}): check which paper each number is from")
    if CONDITIONAL.search(text) and not ANALYSIS_NAMED.search(text) and has_numbers:
        flags.append("names a conditional analysis: check the effect size and P come from the same analysis (marginal or conditional)")
    return flags


def seed_study_flags(module_dir: Path, module: str, curated: set[str], fixes: list[dict] | None = None) -> list[Finding]:
    """The same review flags on the frozen seed's study lines the export keeps (an rsid with a row replaces its own),
    read as the export writes them: after the vocabulary's statistical_test text fixes."""
    path = module_dir / "seed" / "studies.csv"
    if not path.is_file():
        return []
    out = []
    with path.open(newline="", encoding="utf-8") as f:
        for i, line in enumerate(csv.DictReader(f), start=2):
            if line.get("rsid") in curated:
                continue
            test = line.get("statistical_test") or ""
            for fx in fixes or []:
                if fx["field"] == "statistical_test" and ("rsids" not in fx or line.get("rsid") in fx["rsids"]):
                    test = test.replace(fx["from"], fx["to"])
            text = " ".join([test, line.get("study_design") or ""])
            numbers = bool(line.get("effect_size") or line.get("p_value_num") or line.get("p_value"))
            for detail in study_text_flags(line.get("pmid") or "", text, numbers):
                out.append(Finding(Kind.UNVERIFIED, module, path, f"line {i} {line.get('rsid', '')}", detail))
    return out


def _pair_key(gene: str, a: str, b: str, drug: str) -> tuple[str, str, str, str]:
    return (gene, *sorted((a, b)), drug.strip().lower())


def seed_pharm_variants(module_dir: Path) -> set[tuple[str, str]] | None:
    """The (rsid, drug) keys of the seed's pharm_variants.csv lines; None without one."""
    path = module_dir / "seed" / "pharm_variants.csv"
    if not path.is_file():
        return None
    with path.open(encoding="utf-8", newline="") as fh:
        return {((r.get("rsid") or "").strip(), (r.get("drug") or "").strip().lower()) for r in csv.DictReader(fh)}


def seed_diplotypes(module_dir: Path) -> set[tuple[str, str, str, str]] | None:
    """The (gene, pair sorted, drug) keys of the seed's diplotypes.csv lines that name a drug; None without one."""
    path = module_dir / "seed" / "diplotypes.csv"
    if not path.is_file():
        return None
    with path.open(encoding="utf-8", newline="") as fh:
        return {_pair_key(r["gene"], r["haplotype_a"], r["haplotype_b"], r["drug"]) for r in csv.DictReader(fh)
                if (r.get("drug") or "").strip()}


PANEL_SITE_COLUMNS = ("rsid", "chrom", "start")


def _site(row: dict[str, str]) -> str:
    """A haplotype's site, named by its rsid where it has one and by position otherwise."""
    return (row.get("rsid") or "").strip() or f"{(row.get('chrom') or '').strip()}-{(row.get('start') or '').strip()}"


def _panel_table(folder: Path, name: str) -> Path | None:
    """A panel table of the module, the frozen seed's before the spec's; None where it has neither."""
    for d in ("seed", "spec"):
        if (folder / d / name).is_file():
            return folder / d / name
    return None


HERITABILITY_HEADING = "## How heritable is it"
NOT_FOUND = "not yet found"
# A section that reads a tested pair of gene versions in one person has no population figure to find: how much a
# trait varies across a population is a question that does not apply there, and telling a reader it was "not yet
# found" invites them to wonder who should look (the curator, 2026-12-22, of clopidogrel and fluvastatin).
NOT_APPLICABLE = "not applicable"
NO_FIGURE = (NOT_FOUND, NOT_APPLICABLE)
# A middle dot between two digits is a decimal point in the Lancet journals ("0·8%").
MIDDLE_DOT = re.compile(r"(\d)[·⋅](\d)")


def _table_rows(text: str) -> list[list[str]] | None:
    """The heritability table's data rows as cells, or None where the README has no such table."""
    if HERITABILITY_HEADING not in text:
        return None
    body = text.split(HERITABILITY_HEADING, 1)[1].split("\n## ", 1)[0]
    rows = [ln.strip() for ln in body.splitlines() if ln.strip().startswith("|")]
    rows = [r for r in rows if not set(r) <= set("|-: ")]  # the separator line
    return [[c.strip() for c in r.strip("|").split("|")] for r in rows[1:]] if len(rows) > 1 else []


def _invented(short: str, value: object) -> bool:
    """Whether the reader's cell states a share the vocabulary's own value does not. A cell with no number at all is
    fine ("twins, quoted from earlier work"); one that prints a share prints one of the entry's own."""
    figures = _figures(value)
    said = [float(n) for n in re.findall(r"(\d+(?:\.\d+)?)\s*%", short)]
    return bool(said) and bool(figures) and any(not any(abs(n - f) <= 0.5 for f in figures) for n in said)


def _figures(value: object) -> list[float]:
    """The shares a vocabulary value states, as percentages: 0.43 -> 43.0, 0.15-0.27 -> 15.0, 27.0."""
    out = []
    for part in re.split(r"[–—-]", str(value or "").strip()):
        part = part.strip()
        if not part:
            continue
        try:
            out.append(float(part) * 100)
        except ValueError:
            return []
    return out


def _states(said: str, figure: float) -> bool:
    """Whether the row states that share, rounded as a README rounds it (0.425 is written "about 43 %")."""
    return any(abs(float(n) - figure) <= 0.5 for n in re.findall(r"\d+(?:\.\d+)?", said))


def check_heritability_table(folder: Path, module: str, vocab: Vocab, raw: dict) -> list[Finding]:
    """The README's heritability table against `vocab.yaml`, reading both and writing neither (RM30).

    Every report section gets a row, every row's figures are the vocabulary's, and a section the vocabulary says has
    no figure says so rather than borrowing one. The check **reads** the table instead of regenerating it: a
    generator that rewrites the README deletes whatever it cannot reproduce, and one did — it blanked a note by
    keyword and would have dropped "corneal hysteresis only; no figure was found for corneal resistance factor" from
    a production README, with the table still looking right (module seat, 653429928)."""
    readme = folder / "spec" / "README.md"
    if not readme.is_file():
        return []
    rows = _table_rows(readme.read_text(encoding="utf-8"))
    if rows is None:
        return [Finding(Kind.UNVERIFIED, module, readme, "heritability",
                        f"no {HERITABILITY_HEADING!r} section: the table cannot be checked")]
    groups = {g: (v or {}).get("category") for g, v in (raw.get("groups") or {}).items()} \
        if isinstance(raw.get("groups"), dict) else {}
    by_section: dict[str, list[str]] = defaultdict(list)
    for s in rows:
        if s and s[0]:
            by_section[s[0]].append(" | ".join(s[1:]))
    out: list[Finding] = []
    named = {g: c for g, c in groups.items() if c}
    if not named:
        # a module whose groups carry no category reports one section, the trait itself: there is nothing to match a
        # row against, so the table is checked for the figures rather than for its section names (coronary)
        said = " ".join(" | ".join(r) for r in rows)
        for h in vocab.heritability:
            missing = [f for f in _figures(h.get("value")) if not _states(said, f)]
            if missing:
                out.append(Finding(Kind.RULE, module, readme, "heritability",
                                   f"vocab.yaml gives {h.get('trait')} {h.get('value')} ({h.get('kind')}) and the "
                                   f"table states no share within rounding of {', '.join(f'{f:g}' for f in missing)} %"))
        out.append(Finding(Kind.ROW, module, readme, "heritability"))
        return out
    for group, section in sorted(named.items()):
        if not section:
            continue
        cells = by_section.get(section)
        if cells is None:
            out.append(Finding(Kind.RULE, module, readme, section,
                               f"group {group} reports this section and the table has no row for it"))
            continue
        said = " ".join(cells)
        wanted = [h for h in vocab.heritability if group in (h.get("groups") or [])]
        for h in wanted:
            missing = [f for f in _figures(h.get("value")) if not _states(said, f)]
            if missing:
                out.append(Finding(Kind.RULE, module, readme, section,
                                   f"vocab.yaml gives {h.get('trait')} {h.get('value')} ({h.get('kind')}) and the "
                                   f"row states no share within rounding of {', '.join(f'{f:g}' for f in missing)} %"))
        if not wanted and group in vocab.heritability_unknown and not any(m in said.lower() for m in NO_FIGURE):
            out.append(Finding(Kind.RULE, module, readme, section,
                               f"vocab.yaml has no figure for {group} and the row says neither {NOT_FOUND!r} nor "
                               f"{NOT_APPLICABLE!r}"))
        out.append(Finding(Kind.ROW, module, readme, section))
    for section in sorted(set(by_section) - set(named.values())):
        out.append(Finding(Kind.RULE, module, readme, section,
                           "the table has a row for a section no group of vocab.yaml reports"))
    return out


MODEL_TERMS, MODEL_META = "model_terms.csv", "meta.csv"
INTERCEPT = "constant"  # just_dna_format.scoring: `covariate` holds `constant` for the intercept
MODEL_MEMBER = re.compile(r"model_terms\[\s*model\s*=\s*([^\],]+?)\s*[\],]")


def check_models(folder: Path, module: str) -> list[Finding]:
    """A published multi-SNP prediction model against the one thing that makes it a probability (RM34).

    The format carries an IrisPlex-shaped model since 0.12: `meta.csv` declares the model (in `members`, as
    `model_terms[model=X]`) and its `link`,
    `model_terms.csv` holds one coefficient per variant per outcome class, and the intercept rides in the same
    table as `covariate: constant`. A model whose link maps linear predictors to outcomes and whose terms carry no
    intercept is not a model a consumer can evaluate — it gives relative contributions, and the consumer has to
    invent the constant. That is not hypothetical: the skin model's development paper (Walsh 2017, open access)
    prints 36 betas, states that an intercept was derived, and prints none, in the paper or in either supplement.
    So we refuse it here rather than ship something whose probability is somebody's guess."""
    terms_path, meta_path = _panel_table(folder, MODEL_TERMS), _panel_table(folder, MODEL_META)
    if terms_path is None:
        return []
    findings: list[Finding] = []

    def read(path: Path) -> list[dict[str, str]]:
        with path.open(encoding="utf-8", newline="") as fh:
            return list(csv.DictReader(fh))

    declared: dict[str, set[str]] = defaultdict(set)  # model -> the links its meta rows give it
    if meta_path is not None:
        for r in read(meta_path):
            # meta.csv has no `model` column: a scored row binds its model in `members`, as
            # `model_terms[model=X]`. Reading a column the format does not carry refused the first real model.
            for name in MODEL_MEMBER.findall(r.get("members") or ""):
                declared[name.strip()].add((r.get("link") or "").strip())

    intercepts: set[tuple[str, str]] = set()
    classes: set[tuple[str, str]] = set()
    for r in read(terms_path):
        name, phenotype = (r.get("model") or "").strip(), (r.get("phenotype") or "").strip()
        if not name:
            continue
        classes.add((name, phenotype))
        if (r.get("covariate") or "").strip() == INTERCEPT:
            intercepts.add((name, phenotype))
    for name, phenotype in sorted(classes):
        where = f"{name} {phenotype}".strip()
        if name not in declared:
            findings.append(Finding(Kind.RULE, module, terms_path, where,
                                    f"{MODEL_TERMS} names the model {name!r} and no row of {MODEL_META} declares "
                                    "it, so nothing says how its linear predictors become outcomes"))
            continue
        # only a link that maps predictors to probabilities needs the constant; `identity` is the model itself
        if not {lnk for lnk in declared[name] if lnk and lnk != "identity"}:
            continue
        if (name, phenotype) not in intercepts:
            findings.append(Finding(Kind.MISSING, module, terms_path, where,
                                    f"the outcome class {phenotype!r} carries coefficients and no intercept "
                                    f"(a row with covariate {INTERCEPT!r}): without it the model gives relative "
                                    "contributions and no probability, and a consumer must invent the constant"))
    return findings


UNDEFINABLE = "UNDEFINABLE.csv"
#: Why an allele a pair names can carry no definition. The first two are permanent and clear the failure; the
#: third records what was tried and does **not**, because a definition we could not reach is unknown, and unknown
#: is not a pass (CLAUDE.md §2). The distinction is the point of the file: "a deletion has no base to list" and
#: "we have not found it yet" read identically in a table and mean opposite things (module seat, 654277109).
UNDEFINABLE_PERMANENT = frozenset({"structural_variant", "source_defines_none"})
UNDEFINABLE_REASONS = UNDEFINABLE_PERMANENT | {"source_unreachable"}
UNDEFINABLE_EVIDENCE = ("detail", "source")


def _declared_gaps(additions: Path, module: str) -> tuple[dict[tuple[str, str], str], list[Finding]]:
    """`panel_additions/UNDEFINABLE.csv` read into (gene, allele) -> reason, with what it got wrong.

    A declaration is a claim about a source, like any other row here, so it names the source and quotes what that
    source says; one that does not is refused rather than believed."""
    path = additions / UNDEFINABLE
    if not path.is_file():
        return {}, []
    out: dict[tuple[str, str], str] = {}
    findings: list[Finding] = []
    with path.open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            gene, allele = (r.get("gene") or "").strip(), (r.get("allele") or "").strip()
            if not gene or not allele:
                findings.append(Finding(Kind.MISSING, module, path, f"{gene} {allele}".strip() or path.name,
                                        "a declared gap names its gene and its allele"))
                continue
            where, reason = f"{gene} {allele}", (r.get("reason") or "").strip()
            if reason not in UNDEFINABLE_REASONS:
                findings.append(Finding(Kind.VOCAB, module, path, where,
                                        f"{reason!r} is no reason this check knows; it holds "
                                        f"{', '.join(sorted(UNDEFINABLE_REASONS))}"))
                continue
            empty = [c for c in UNDEFINABLE_EVIDENCE if not (r.get(c) or "").strip()]
            if empty:
                findings.append(Finding(Kind.MISSING, module, path, where,
                                        f"a declared gap states {' and '.join(empty)}: it is a claim about a "
                                        "source, so it says which source and what that source says"))
                continue
            out[(gene, allele)] = reason
            if reason not in UNDEFINABLE_PERMANENT:
                findings.append(Finding(Kind.UNVERIFIED, module, path, where,
                                        f"declared {reason}, which records what was tried and clears nothing: "
                                        "the definition is still unknown"))
    return out, findings


def released_genes(folder: Path, dip: list[dict[str, str]]) -> set[str] | None:
    """The genes a release writes, as the export picks them: those of a seed line or a curated row for a drug of
    vocab.yaml's release_drugs. None when the module names no such list, so every gene is released."""
    vocab = folder / "vocab.yaml"
    raw = (yaml.safe_load(vocab.read_text(encoding="utf-8")) or {}).get("release_drugs") if vocab.is_file() else None
    if raw is None:
        return None
    drugs = {str(x).strip().lower() for x in raw}
    genes = {(r.get("gene") or "").strip() for r in dip if (r.get("drug") or "").strip().lower() in drugs}
    for path in sorted((folder / "rows").glob("*.yaml")):
        try:
            row = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError:
            continue  # check_rows says so of the row itself
        if isinstance(row, dict) and isinstance(row.get("diplotype"), dict) and row.get("verdict") != "dropped" \
                and str(row.get("drug") or "").strip().lower() in drugs:
            genes.add(str(row["diplotype"].get("gene") or "").strip())
    return genes


def check_panel(folder: Path, module: str) -> list[Finding]:
    """A star-allele panel against itself, from the module's own files and no build (RM29).

    Two faults, both found the hard way on 2026-12-20 and both checkable here:

    - **An allele a pair names and the panel never defines.** statin_response 0.2.1 shipped two (`*48`, `*49`) and
      CYP2C9 adds two more; the compiler found them during a build, and a pair naming one cannot be matched at all.
    - **A site a haplotype needs whose reference base the module never resolved.** Every allele but the reference one
      is defined at one or two sites and placed by the reference base elsewhere, so one unresolved site can make most
      of a gene unplaceable: CYP2C9 had twelve, leaving 1 of 91 alleles reachable, which would have answered "usual"
      to a genome reading reference everywhere and nothing to anyone else.

    Also reported, as information: how many of each gene's alleles can be placed at all, how many pairs that reaches,
    and the alleles the panel defines and never pairs."""
    findings: list[Finding] = check_models(folder, module)
    dip, hap = _panel_table(folder, "diplotypes.csv"), _panel_table(folder, "haplotypes.csv")
    if dip is None or hap is None:
        return findings

    def rows(path: Path) -> list[dict[str, str]]:
        with path.open(encoding="utf-8", newline="") as fh:
            return list(csv.DictReader(fh))

    defined: dict[str, dict[str, set[str]]] = defaultdict(lambda: defaultdict(set))  # gene -> allele -> its sites
    sites: dict[str, set[str]] = defaultdict(set)  # gene -> every site the panel reads for it
    for r in rows(hap):
        gene, name = (r.get("gene") or "").strip(), (r.get("haplotype_name") or "").strip()
        if gene and name:
            defined[gene][name].add(_site(r))
            sites[gene].add(_site(r))
    # what we added to the panel ourselves: every added allele is named in SOURCES.md, because an authored
    # definition is a claim like any other (lead, 653324742)
    additions = folder / "panel_additions"
    undefinable, gap_findings = _declared_gaps(additions, module)
    findings.extend(gap_findings)
    if additions.is_dir():
        sources = (additions / "SOURCES.md")
        text = sources.read_text(encoding="utf-8") if sources.is_file() else None
        for path in sorted(additions.glob("*.csv")):
            if path.name == UNDEFINABLE:  # a declared gap is the opposite of a definition, never read as one
                continue
            for r in rows(path):
                name = (r.get("haplotype_name") or r.get("allele") or "").strip()
                gene = (r.get("gene") or "").strip()
                if not name:
                    continue
                if text is None:
                    findings.append(Finding(Kind.MISSING, module, sources, f"{gene} {name}",
                                            "panel_additions holds lines and no SOURCES.md says where they come from"))
                elif name not in text:
                    findings.append(Finding(Kind.RULE, module, sources, f"{gene} {name}",
                                            f"added in {path.name} and named nowhere in SOURCES.md: an authored "
                                            "definition says where it comes from"))
                else:
                    defined[gene][name].add(_site(r))  # an added definition counts as defined
                    sites[gene].add(_site(r))

    used: Counter[tuple[str, str]] = Counter()  # (gene, allele) -> the diplotype lines naming it
    for r in rows(dip):
        gene = (r.get("gene") or "").strip()
        for col in ("haplotype_a", "haplotype_b"):
            name = (r.get(col) or "").strip()
            if gene and name:
                used[(gene, name)] += 1
    released = released_genes(folder, rows(dip))
    for gene, name in sorted(used):
        if name not in defined.get(gene, {}):
            reason = undefinable.get((gene, name))
            if released is not None and gene not in released:
                # the export leaves this gene out, so the gap holds up nothing now: it kept CYP2C19's missing lines
                # out of drug_response while NUDT15 and UGT1A1, never published, lacked a definition (2026-12-25)
                findings.append(Finding(Kind.UNVERIFIED, module, dip, f"{gene} {name}",
                                        f"named by {used[(gene, name)]} line(s) of {dip.name} and defined by no line of "
                                        f"{hap.name}; no drug of release_drugs uses {gene}, so this release leaves it "
                                        "out, and the definition is owed before one does"))
                continue
            if reason in UNDEFINABLE_PERMANENT:
                findings.append(Finding(Kind.COMPUTED, module, dip, f"{gene} {name} undefinable",
                                        f"named by {used[(gene, name)]} line(s) of {dip.name} and declared "
                                        f"undefinable ({reason}): no pair naming it is ever matched, and the "
                                        f"reader is told the result is undetermined rather than usual"))
                continue
            findings.append(Finding(Kind.RULE, module, dip, f"{gene} {name}",
                                    f"named by {used[(gene, name)]} line(s) of {dip.name} and defined by no line of "
                                    f"{hap.name}: a pair naming it can never be matched"))
    for gene, name in sorted(undefinable):
        if name in defined.get(gene, {}):
            # the two files say opposite things of one allele, and the declaration would hide whichever is wrong
            findings.append(Finding(Kind.RULE, module, additions / UNDEFINABLE, f"{gene} {name}",
                                    f"declared undefinable ({undefinable[(gene, name)]}) and defined by a line of "
                                    f"{hap.name} or of panel_additions: one of the two is wrong"))
    never = sorted((g, a) for g, alleles in defined.items() for a in alleles if (g, a) not in used)
    if never:
        findings.append(Finding(Kind.COMPUTED, module, hap, "defined and never paired",
                                ", ".join(f"{g} {a}" for g, a in never)))

    res = folder / "spec" / "resolution.csv"
    known: dict[str, str] = {}
    if res.is_file():
        for r in rows(res):
            ref = (r.get("ref") or "").strip()
            for key in {(r.get("rsid") or "").strip(), f"{(r.get('chrom') or '').strip()}-{(r.get('start') or '').strip()}"}:
                if key and key != "-" and ref:
                    known[key] = ref
    for gene in sorted(sites):
        unresolved = sorted(x for x in sites[gene] if x not in known)
        if unresolved:
            shown = ", ".join(unresolved[:5]) + (f", and {len(unresolved) - 5} more" if len(unresolved) > 5 else "")
            # unknown rather than broken: whether the base is filled later is not visible in these files, and the
            # placeable count below says what it costs if it is not (CLAUDE.md: unknown is said as unknown)
            findings.append(Finding(Kind.UNVERIFIED, module, res if res.is_file() else hap, f"{gene} reference bases",
                                    f"{len(unresolved)} of {len(sites[gene])} sites carry no reference base "
                                    f"({shown}): an allele that does not name the site cannot be placed there"))
        placeable = sorted(a for a, own in defined[gene].items() if not (sites[gene] - own - set(known)))
        pairs = sum(1 for (g, a), (g2, b) in product(sorted(used), repeat=2)
                    if g == gene and g2 == gene and a in placeable and b in placeable and a <= b)
        findings.append(Finding(Kind.COMPUTED, module, hap, f"{gene} placeable",
                                f"{len(placeable)} of {len(defined[gene])} alleles, reaching {pairs} pair(s)"))
    return findings


def seed_tiers(module_dir: Path) -> dict[str, str] | None:
    """Each rsid of the module's seed/variants.csv with the tier its flags give ("" when none); None without a seed."""
    seed = module_dir / "seed" / "variants.csv"
    if not seed.is_file():
        return None
    tiers: dict[str, str] = {}
    with seed.open(newline="", encoding="utf-8") as f:
        for line in csv.DictReader(f):
            rsid = line.get("rsid") or ""
            if rsid:
                tier = next((t[5:] for t in re.split(r"[|;]", line.get("flags") or "") if t.startswith("tier:")), "")
                if tier or rsid not in tiers:
                    tiers[rsid] = tier
    return tiers


def check_row(path: Path, module: str, row: dict, vocab: Vocab, seed: dict[str, str] | None = None) -> _RowCheck:
    """Every rule of docs/FORMATS.md a row can break on its own; cites are resolved by the caller."""
    c = _RowCheck(module, path, vocab)
    diplo = "diplotype" in row
    pharm = not diplo and "pharm_variant" in row
    c.unknown_fields(row, DIPLOTYPE_ROW_FIELDS if diplo else PHARM_ROW_FIELDS if pharm else ROW_FIELDS, "")
    rsid = row.get("rsid")
    if diplo or pharm:
        pass  # named by its pair, or its place, and its drug: _check_diplotype, _check_pharm
    elif _present(rsid):
        if not isinstance(rsid, str) or not RSID.match(rsid):
            c.add(Kind.RULE, "rsid", f"{rsid!r} is not rs<digits>")
        elif path.stem != rsid:
            c.add(Kind.MISNAMED, "", f"holds {rsid}; the file is named {path.name}")
    elif not POSITION_NAME.match(path.stem) and not (
            OTHER_POSITION_NAME.match(path.stem) and non_human_build(path.parent.parent)):
        c.add(Kind.MISNAMED, "rsid", "no rsid, and the file is not named <chrom>-<start>-<ref>-<alt>.yaml")
    if not isinstance(row.get("gene"), str) or not row.get("gene", "").strip():
        c.add(Kind.MISSING, "gene", "required")
    group = c.need(row, "group", "")
    c.closed(group, vocab.groups, "group", Kind.VOCAB)
    trait = row.get("trait")
    if vocab.traits is not None:
        if c.need(row, "trait", "") is not None:
            c.closed(trait, vocab.traits, "trait", Kind.VOCAB)
    elif trait is not None:
        c.add(Kind.RULE, "trait", "the module scores one trait (trait_efo_id): a row carries no trait")
    verdict = c.need(row, "verdict", "")
    c.closed(verdict, VERDICTS, "verdict")
    if verdict in ("re-tiered", "dropped") and not _present(row.get("verdict_reason")):
        c.add(Kind.MISSING, "verdict_reason", f"required on a {verdict} row")
    dropped = verdict == "dropped"
    if verdict == "added" and diplo:
        pairs = seed_diplotypes(path.parent.parent)
        dk = diplotype_key(row)
        if pairs is None:
            c.add(Kind.UNVERIFIED, "verdict", "added: no seed diplotypes.csv to confirm it lacks the pair and drug")
        elif dk is not None and _pair_key(*dk) in pairs:
            c.add(Kind.RULE, "verdict", f"added, yet the seed's diplotypes.csv holds {dk[1]}/{dk[2]} for {dk[3]}")
    elif verdict == "added" and pharm:
        places = seed_pharm_variants(path.parent.parent)
        pk = pharm_key(row)
        if places is None:
            c.add(Kind.UNVERIFIED, "verdict", "added: no seed pharm_variants.csv to confirm it lacks the place and drug")
        elif pk is not None and (pk[1], pk[2]) in places:
            c.add(Kind.RULE, "verdict", f"added, yet the seed's pharm_variants.csv holds {pk[1]} for {pk[2]}")
    elif verdict == "added":
        key = rsid if isinstance(rsid, str) and _present(rsid) else path.stem
        if seed is None:
            c.add(Kind.UNVERIFIED, "verdict", "added: no seed to confirm it lacks the rsid")
        elif key in seed:
            c.add(Kind.RULE, "verdict", f"added, yet the seed holds {key}: kept, re-tiered or dropped")

    # tier
    tier = row.get("tier")
    tier_value = None
    if tier is None:
        if not dropped:
            c.add(Kind.MISSING, "tier", "required")
    elif not isinstance(tier, dict):
        c.add(Kind.MALFORMED, "tier", "a map with value and cites")
    else:
        tier_value = c.need(tier, "value", "tier.")
        c.closed(tier_value, vocab.tiers, "tier.value", Kind.VOCAB)
        c.take_cites(tier, "tier.", required=not dropped)
    previous = row.get("previous_tier")
    if previous is None and isinstance(tier, dict):
        previous = tier.get("previous_tier")
    if verdict == "re-tiered":
        if previous is None:
            c.add(Kind.MISSING, "previous_tier", "required on a re-tiered row: the seed's tier")
        elif previous == NO_PREVIOUS_TIER:
            rsid = row.get("rsid") if isinstance(row.get("rsid"), str) else path.stem
            if seed is None or rsid not in seed:
                c.add(Kind.UNVERIFIED, "previous_tier", f"none: {'no seed' if seed is None else 'the seed lacks ' + rsid}"
                      " to confirm it carried no tier")
            elif seed[rsid]:
                c.add(Kind.RULE, "previous_tier", f"none, yet the seed gives {rsid} tier:{seed[rsid]}")
        elif c.closed(previous, vocab.tiers, "previous_tier", Kind.VOCAB) and previous == tier_value:
            c.add(Kind.RULE, "previous_tier", f"re-tiered, yet the tier is still {previous}")
    elif previous is not None:
        c.add(Kind.RULE, "previous_tier", "only on a re-tiered row")
    neutral = tier_value in vocab.neutral_tiers

    if diplo:
        _check_diplotype(c, path, row, vocab, dropped)
    elif pharm:
        _check_pharm(c, path, row, vocab, dropped)
    else:
        # the scale, and the effect
        scale = _row_scale(row, vocab)
        legacy = scale is not None and vocab.legacy(scale)
        unweighted = scale is not None and vocab.unweighted(scale)
        effect = row.get("effect")
        if effect is None:
            if not (dropped or legacy or neutral or unweighted):
                why = "no scale" if scale is None else f"scale {scale}"
                c.add(Kind.MISSING, "effect", f"required unless the scale is legacy or the tier neutral ({why}, tier {tier_value})")
        elif not isinstance(effect, dict):
            c.add(Kind.MALFORMED, "effect", "a map")
        else:
            c.unknown_fields(effect, EFFECT_FIELDS, "effect.")
            c.format_vocab(effect, VARIANT_VOCABULARIES, "effect.")
            allele = c.need(effect, "effect_allele", "effect.")
            if allele is not None and not (isinstance(allele, str) and ALLELE.match(allele)):
                c.add(Kind.RULE, "effect.effect_allele", f"{allele!r} is not one allele as VCF writes it")
            size = c.need(effect, "effect_size", "effect.")
            if size is not None and _number(size) is None:
                c.add(Kind.RULE, "effect.effect_size", f"{size!r} is not a number")
            measure = c.need(effect, "effect_measure", "effect.")
            c.closed(measure, EFFECT_MEASURES, "effect.effect_measure")
            if measure == "beta" and not _present(effect.get("effect_unit")):
                c.add(Kind.MISSING, "effect.effect_unit", "required with a beta: what one unit is")
            if measure in ("OR", "HR") and _number(size) is not None and _number(size) <= 0:
                c.add(Kind.RULE, "effect.effect_size", f"an {measure} is positive, not {size}")
            c.closed(c.need(effect, "effect_model", "effect."), EFFECT_MODELS, "effect.effect_model")
            c.closed(c.need(effect, "direction", "effect."), vocab.directions, "effect.direction", Kind.VOCAB)
            ws = c.need(effect, "weight_scale", "effect.")
            if c.closed(ws, vocab.scales, "effect.weight_scale", Kind.VOCAB) and isinstance(group, str):
                listed = vocab.scales[ws].get("groups")
                if listed and group not in listed:
                    c.add(Kind.VOCAB, "effect.weight_scale", f"{ws} serves {', '.join(listed)}, not group {group}")
            oriented = effect.get("oriented_from")
            if oriented is not None:
                if not (isinstance(oriented, str) and ALLELE.match(oriented)):
                    c.add(Kind.RULE, "effect.oriented_from", f"{oriented!r} is not one allele as VCF writes it")
                elif oriented == allele:
                    c.add(Kind.RULE, "effect.oriented_from", "the allele the study printed, so never the effect allele")
            c.take_cites(effect, "effect.", required=True)

        # genotypes
        genotypes = row.get("genotypes")
        if genotypes is None:
            if not dropped:
                c.add(Kind.MISSING, "genotypes", "required")
        elif not isinstance(genotypes, list):
            c.add(Kind.MALFORMED, "genotypes", "a list")
        else:
            seen: set[str] = set()
            for i, g in enumerate(genotypes):
                where = f"genotypes[{i}]."
                if not isinstance(g, dict):
                    c.add(Kind.MALFORMED, f"genotypes[{i}]", "a map")
                    continue
                c.unknown_fields(g, GENOTYPE_FIELDS, where)
                c.format_vocab(g, VARIANT_VOCABULARIES, where)
                gt = c.need(g, "genotype", where)
                if isinstance(gt, str):
                    parts = gt.split("/")
                    if not 1 <= len(parts) <= 2 or not all(genotype_allele_ok(a) for a in parts):
                        c.add(Kind.RULE, f"{where}genotype", f"{gt!r} is not one allele or two separated by '/'")
                    elif parts != sorted(parts, key=str.casefold):
                        c.add(Kind.RULE, f"{where}genotype", f"{gt!r}: alleles sorted as just-dna-format requires, "
                                                             f"{'/'.join(sorted(parts, key=str.casefold))}")
                    if gt in seen:
                        c.add(Kind.RULE, f"{where}genotype", f"{gt} is written twice")
                    seen.add(gt)
                elif gt is not None:
                    c.add(Kind.RULE, f"{where}genotype", f"{gt!r} is not a string")
                state = c.need(g, "state", where)
                c.closed(state, STATES, f"{where}state")
                if neutral and state is not None and state != "neutral":
                    c.add(Kind.RULE, f"{where}state", f"tier {tier_value} is neutral: every genotype is neutral, not {state}")
                phenotype = g.get("phenotype") or genotype_headline(row, g, vocab)
                if not phenotype:
                    phenotype = c.need(g, "phenotype", where)  # no headline the vocabulary can write: the row must give one
                if isinstance(phenotype, str) and len(phenotype.split()) > 6:
                    c.add(Kind.RULE, f"{where}phenotype", f"{len(phenotype.split())} words; at most six")
                if isinstance(phenotype, str):
                    if OR_ACRONYM.search(phenotype):
                        c.add(Kind.RULE, f"{where}phenotype", "names OR or HR: write the multiple, \"1.08× odds/copy\"")
                    for detail in headline_allele_problems(phenotype, row):
                        c.add(Kind.RULE, f"{where}phenotype", detail)
                    for detail in headline_value_problems(phenotype, row, g.get("genotype"), vocab):
                        c.add(HEADLINE_VALUE_KIND, f"{where}phenotype", detail)
                for detail in headline_result_problems(phenotype, state, row):
                    c.add(Kind.RULE, f"{where}phenotype", detail)
                for field, detail in mirror_letter_problems(phenotype, state, row, gt):
                    c.add(Kind.RULE, f"{where}{field}", detail)
                # a report lists a result marked actionable among those to confirm with a doctor, and the step it
                # prints there is this genotype's conclusion_concise: a marked result with no step is listed with nothing
                concise = g.get("conclusion_concise")
                if concise is not None and not (isinstance(concise, str) and concise.strip()):
                    c.add(Kind.RULE, f"{where}conclusion_concise", "the step a reader is to take, in words; or leave it out")
                if g.get("actionability") == "actionable" and not (isinstance(concise, str) and concise.strip()):
                    c.add(Kind.RULE, f"{where}conclusion_concise",
                          "required beside actionability: actionable (the report prints it as the step to take)")
                conclusion = c.need(g, "conclusion", where)
                for field, text in (("phenotype", phenotype), ("conclusion", conclusion)):
                    if isinstance(text, str):
                        for detail in text_number_problems(text, row):
                            c.add(Kind.RULE, f"{where}{field}", detail)
                        if PER_COPY_CLAIM.search(text) and not _states_per_copy(row, text):
                            records = _database_cites(row) if field == "conclusion" and not row.get("effect") else []
                            if records:
                                c.per_copy_pending.append((f"{where}{field}", records))
                            else:
                                c.add(PER_COPY_KIND, f"{where}{field}", PER_COPY_DETAIL)
                _check_flags(c, g.get("flags"), vocab, f"{where}flags", of_row=_flag_tokens(row.get("flags")))
                if "effect_size" in g:
                    for detail in own_figure_problems(g, row, unweighted):
                        c.add(Kind.RULE, f"{where}effect_size", detail)
                if "weight" in g:
                    if unweighted:
                        c.add(Kind.RULE, f"{where}weight", f"scale {scale} weighs nothing (compute: none): no weight is written")
                    elif not legacy:
                        c.add(Kind.RULE, f"{where}weight", f"a weight is written only on a legacy row (scale {scale})")
                    elif _number(g["weight"]) is None:
                        c.add(Kind.RULE, f"{where}weight", f"{g['weight']!r} is not a number")
                elif legacy:
                    c.add(Kind.MISSING, f"{where}weight", f"required on a legacy row (scale {scale})")

    # flags
    _check_flags(c, row.get("flags"), vocab, "flags")

    # clinvar, negatives
    clinvar = row.get("clinvar")
    if clinvar is not None:
        if not isinstance(clinvar, dict):
            c.add(Kind.MALFORMED, "clinvar", "a map")
        else:
            for k in ("accession", "classification", "stars", "snapshot"):
                c.need(clinvar, k, "clinvar.")
            before = len(c.cites)
            c.take_cites(clinvar, "clinvar.", required=True)
            for where, cite in c.cites[before:]:
                if not cite.startswith("db-"):
                    c.add(Kind.RULE, where, f"{cite}: a clinvar entry cites its release's db- note")
    negatives = row.get("negatives")
    if negatives is not None:
        items = negatives if isinstance(negatives, list) else [negatives]
        for i, n in enumerate(items):
            if isinstance(n, dict):
                c.take_cites(n, f"negatives[{i}].", required=True)
            else:
                c.add(Kind.MALFORMED, f"negatives[{i}]", "a map with its cites")

    # studies
    studies = row.get("studies") or []
    if not isinstance(studies, list):
        c.add(Kind.MALFORMED, "studies", "a list")
        studies = []
    anchors: dict[object, int] = defaultdict(int)
    for i, s in enumerate(studies):
        where = f"studies[{i}]."
        if not isinstance(s, dict):
            c.add(Kind.MALFORMED, f"studies[{i}]", "a map")
            continue
        c.unknown_fields(s, STUDY_FIELDS, where)
        note = c.need(s, "note", where)
        if isinstance(note, str) and note.startswith("db-"):
            c.add(Kind.RULE, f"{where}note", f"{note}: a study is an article's analysis, never a db- note")
        quote, absent = s.get("quote"), s.get("quote_absent")
        if (quote is None) == (absent is None):
            c.add(Kind.RULE, f"{where}quote", "exactly one of quote and quote_absent")
        elif absent is not None:
            if c.closed(absent, QUOTE_ABSENT, f"{where}quote_absent") and absent == "unchecked":
                c.add(Kind.UNVERIFIED, f"{where}quote_absent", f"{note}: only the abstract could be read")
        elif isinstance(note, str) and not note.startswith("db-"):
            cite = f"{note}#{quote}"
            if CITE.match(cite):
                c.cites.append((f"{where}quote", cite))
            else:
                c.add(Kind.RULE, f"{where}quote", f"{cite!r} is not <note key>#<quote id>")
        role = c.need(s, "role", where)
        c.closed(role, ROLES, f"{where}role")
        s_trait = s.get("trait")
        if vocab.traits is not None:
            if c.need(s, "trait", where) is not None:
                c.closed(s_trait, vocab.traits, f"{where}trait", Kind.VOCAB)
        elif s_trait is not None:
            c.add(Kind.RULE, f"{where}trait", "the module scores one trait: a study carries no trait")
        if role == "anchor":
            anchors[s_trait] += 1
            if anchors[s_trait] == 2:
                per = f" for trait {s_trait}" if s_trait is not None else ""
                c.add(Kind.RULE, f"{where}role", f"a second anchor{per}; at most one per trait")
        population = s.get("population")
        if not isinstance(population, str) or not population.strip():
            c.add(Kind.MISSING, f"{where}population", "never empty")
        ancestry = s.get("ancestry")
        if ancestry is not None:
            if not isinstance(ancestry, list):
                c.add(Kind.MALFORMED, f"{where}ancestry", "a list of codes")
            else:
                for a in ancestry:
                    c.closed(a, ANCESTRIES, f"{where}ancestry")
        if "independent_of_anchor" in s:
            if role != "replication":
                c.add(Kind.RULE, f"{where}independent_of_anchor", "only on a replication")
            c.closed(s["independent_of_anchor"], INDEPENDENT, f"{where}independent_of_anchor")
        if "effect_measure" in s:
            c.closed(s["effect_measure"], EFFECT_MEASURES, f"{where}effect_measure")
        label = s.get("stat_significance")
        c.closed(label, SIGNIFICANCE, f"{where}stat_significance")
        c.format_vocab(s, STUDY_VOCABULARIES, where)
        p = _number(s.get("p_value_num")) if "p_value_num" in s else None
        if "p_value_num" in s and (p is None or not math.isfinite(p) or not 0 <= p <= 1):
            c.add(Kind.RULE, f"{where}p_value_num", f"{s['p_value_num']!r} is not a p-value")
            p = None
        if p is not None and "p_value" in s:  # the compiler's own rule (p_value_encodings_disagree): within 1 %
            printed = parse_p_value(str(s["p_value"]))
            if printed is not None and not math.isclose(printed, p, rel_tol=0.01):
                c.add(Kind.RULE, f"{where}p_value_num",
                      f"{p:g}, but p_value {s['p_value']!r} reads as {printed:g}: the strict compile refuses this")
        text = " ".join(str(s.get(k) or "") for k in ("statistical_test", "study_design"))
        own = str(s.get("note", ""))[5:] if str(s.get("note", "")).startswith("pmid-") else ""
        for detail in study_text_flags(own, text, s.get("effect_size") is not None or p is not None):
            c.add(Kind.UNVERIFIED, f"{where}statistical_test", detail)
        if p is not None and label in SIGNIFICANCE:
            want = expected_significance(p, vocab)
            if want is None:
                c.add(Kind.UNVERIFIED, f"{where}stat_significance", "the vocabulary has no significance bound to compare with")
            elif label != want:
                c.add(Kind.RULE, f"{where}stat_significance", f"{label}, but p = {p:g} is {want} by the module's bounds")
        elif p is None and label in ("significant", "suggestive", "not_significant"):
            c.add(Kind.UNVERIFIED, f"{where}stat_significance", f"{label} with no p_value_num to compare it with")
    return c


def eur_only_evidence(row: dict) -> str:
    """'true' when every supporting study (anchor, replication) has only EUR ancestry; 'unknown' when any lacks
    its ancestry, or none supports; 'false' otherwise."""
    supporting = [s for s in row.get("studies") or [] if isinstance(s, dict) and s.get("role") in ("anchor", "replication")]
    if not supporting:
        return "unknown"
    ancestries = [s.get("ancestry") for s in supporting]
    if any(not isinstance(a, list) or not a for a in ancestries):
        return "unknown"
    return "true" if all(set(a) == {"EUR"} for a in ancestries) else "false"


def _load_row(path: Path, texts: dict[Path, str] | None = None) -> dict | str:
    """The row as a mapping, or why it is not one."""
    try:
        raw = yaml.load(text_of(path, texts), _LOADER)
    except (yaml.YAMLError, UnicodeDecodeError) as e:
        return str(e).replace("\n", " ")[:240]
    return raw if isinstance(raw, dict) else "the row is not a mapping"


def _row_id(path: Path, row: dict | str) -> str:
    return row["rsid"] if isinstance(row, dict) and isinstance(row.get("rsid"), str) else path.stem


def module_names(root: Path) -> list[str]:
    """Every module that has a vocabulary or a row."""
    modules = root / "modules"
    return sorted(d.name for d in modules.iterdir()
                  if d.is_dir() and ((d / "vocab.yaml").is_file() or any((d / "rows").glob("*.yaml"))))


def check_rows(root: Path, modules: list[str] | None = None, files: dict[Path, str] | None = None) -> list[Finding]:
    """Each named module's rows (every module with a vocabulary or a row when none is named) against the format,
    the module's vocabulary and the corpus. Two values computed per row, reported as information: eur_only_evidence
    and also_in (the other modules whose rows hold the same rsid). `files` is `rows_and_notes`, where the caller has it."""
    modules_dir, corpus = root / "modules", root / "corpus"
    if not modules_dir.is_dir():
        raise FileNotFoundError(f"no modules directory: {modules_dir}")
    files = rows_and_notes(root) if files is None else files
    notes, broken = load_corpus(corpus, files)
    names = module_names(root) if not modules else sorted(set(modules))
    holders: dict[str, set[str]] = defaultdict(set)  # rsid -> modules with a row for it
    for d in sorted(p for p in modules_dir.iterdir() if p.is_dir()):
        for path in sorted((d / "rows").glob("*.yaml")):
            holders[_row_id(path, _load_row(path, files))].add(d.name)
    findings: list[Finding] = []
    for module in names:
        folder = modules_dir / module
        if not folder.is_dir():
            findings.append(Finding(Kind.NO_MODULE, module, folder, detail="no such module folder"))
            continue
        rows = sorted((folder / "rows").glob("*.yaml"))
        vocab_path = folder / "vocab.yaml"
        if not vocab_path.is_file():
            if rows:
                findings.append(Finding(Kind.NO_VOCAB, module, vocab_path,
                                        detail=f"{len(rows)} row(s) and no vocabulary to check them against"))
            continue
        vocab, vocab_findings = load_vocab(vocab_path, module)
        findings += vocab_findings
        if vocab is None:
            continue
        if vocab.study_units or vocab.study_ancestry or vocab.heritability or vocab.phenotype_text:  # each rests on quotes the corpus holds
            raw_vocab = yaml.safe_load(vocab_path.read_text(encoding="utf-8")) or {}
            for i, su in [(f"study_units[{k}]", x) for k, x in enumerate(raw_vocab.get("study_units") or [])] + \
                         [(f"study_ancestry[{k}]", x) for k, x in enumerate(raw_vocab.get("study_ancestry") or [])] + \
                         [(f"heritability[{k}]", x) for k, x in enumerate(raw_vocab.get("heritability") or [])] + \
                         [(f"phenotypes.{k}", x) for k, x in sorted((raw_vocab.get("phenotypes") or {}).items())
                          if isinstance(x, dict) and "conclusion" in x]:
                for cite in su.get("cites") or []:
                    key, _, qid = cite.partition("#")
                    kind = Kind.NO_NOTE if key not in notes else Kind.NO_QUOTE if qid not in notes[key].quotes else None
                    if kind is not None:  # only a failure: a resolved vocabulary cite is no checked row
                        findings.append(Finding(kind, module, vocab_path, f"{i}.cites", cite))
            for k, h in enumerate(vocab.heritability):  # each value printed in a quote it cites (scout, 650677176)
                texts = [notes[c.partition("#")[0]].quotes[c.partition("#")[2]].text for c in h["cites"]
                         if c.partition("#")[0] in notes and c.partition("#")[2] in notes[c.partition("#")[0]].quotes]
                # The Lancet journals print a decimal point as a middle dot ("0·8%"): read it as a point between two
                # digits, or the quote's own figure is never found and a right value fails (the curator, 654058534,
                # on Patel 2022). Nothing else is rewritten, so a middle dot used for anything else still reads as
                # the separator it is.
                plain = [MIDDLE_DOT.sub(r"\1.\2", t) for t in texts]
                printed = {float(x) for t in plain for x in re.findall(r"\d*\.\d+|\d+", t)}
                for part in re.split(r"[–-]", str(h["value"]).strip()):
                    v = float(part)
                    if texts and not any(math.isclose(v, x, abs_tol=1e-9) or math.isclose(v * 100, x, abs_tol=1e-9)
                                         for x in printed):
                        findings.append(Finding(Kind.RULE, module, vocab_path, f"heritability[{k}].value",
                                                f"{part} is printed in none of its quotes ({', '.join(h['cites'])})"))
        findings += seed_study_flags(folder, module, {p.stem for p in rows}, vocab.seed_text_fixes)
        findings += check_panel(folder, module)
        findings += check_heritability_table(folder, module, vocab,
                                             yaml.safe_load(vocab_path.read_text(encoding="utf-8")) or {})
        seed = seed_tiers(folder)
        places = named_places(folder) if non_human_build(folder) is None else None
        for path in rows:
            row = _load_row(path, files)
            if isinstance(row, str):
                findings.append(Finding(Kind.MALFORMED, module, path, detail=row))
                continue
            c = check_row(path, module, row, vocab, seed)
            findings.append(Finding(Kind.ROW, module, path))
            findings += c.findings
            if places is not None and row.get("verdict") != "dropped":
                findings += one_x_findings(path, module, row, places)
            for where, cite in c.cites:
                m = CITE.match(cite)
                assert m is not None  # take_cites admits no other shape
                key, qid = m["note"], m["quote"]
                if key in broken:
                    findings.append(Finding(Kind.MALFORMED, module, path, where, f"{cite}: its note does not parse: {broken[key]}"))
                elif key not in notes:
                    findings.append(Finding(Kind.NO_NOTE, module, path, where, cite))
                elif qid not in notes[key].quotes:
                    findings.append(Finding(Kind.NO_QUOTE, module, path, where, cite))
                else:
                    findings.append(Finding(Kind.OK, module, path, where, cite))
            for where, records in c.per_copy_pending:
                if not record_states_per_copy(notes, records):
                    findings.append(Finding(PER_COPY_KIND, module, path, where, PER_COPY_DETAIL + ", and no database record "
                                            "its tier cites gives a per-copy figure"))
            findings.append(Finding(Kind.COMPUTED, module, path, "eur_only_evidence", eur_only_evidence(row)))
            others = sorted(holders[_row_id(path, row)] - {module})
            findings.append(Finding(Kind.COMPUTED, module, path, "also_in", ", ".join(others) or "none"))
    return ordered(findings)


def cited_notes(root: Path, module: str) -> tuple[set[str], list[Finding]]:
    """The note keys a module's rows cite (tiers, effects, flags, clinvar, negatives, studies); a row that does not
    parse is a finding, since what it cites cannot be read."""
    folder = root / "modules" / module
    if not folder.is_dir():
        raise FileNotFoundError(f"no module folder: {folder}")
    keys: set[str] = set()
    bad: list[Finding] = []

    def walk(value: object) -> None:
        if isinstance(value, dict):
            for k, v in value.items():
                if k == "cites" and isinstance(v, list):
                    keys.update(m["note"] for c in v if isinstance(c, str) and (m := CITE.match(c)))
                else:
                    walk(v)
        elif isinstance(value, list):
            for v in value:
                walk(v)

    for path in sorted((folder / "rows").glob("*.yaml")):
        row = _load_row(path)
        if isinstance(row, str):
            bad.append(Finding(Kind.MALFORMED, module, path, detail=row))
            continue
        walk(row)
        for s in row.get("studies") or []:
            if isinstance(s, dict) and isinstance(s.get("note"), str):
                keys.add(s["note"])
    return keys, bad


# ---------------------------------------------------------------------------------------------------------------
# Quotes against the cached text (ported from longevity-loci, unchanged in what "verbatim" means)

_TRANSLATE = str.maketrans(
    {"‘": "'", "’": "'", "“": '"', "”": '"', "‐": "-", "‑": "-", "‒": "-",
     "–": "-", "—": "-", "−": "-", "­": None, " ": " "}
)
_BREAK = re.compile(r"[-­‐‑][ \t]*\n[ \t]*")


def _nfkc_keeping_scripts(text: str) -> str:
    """NFKC (ligatures, full-width forms, odd spaces), except super- and subscripts: 10⁸ is not 108."""
    return "".join(
        c if unicodedata.decomposition(c).startswith(("<super>", "<sub>")) else unicodedata.normalize("NFKC", c)
        for c in text
    )


def normalise(text: str) -> str:
    """What "verbatim" survives: compatibility forms (ligatures, full-width), typographic quotes and dashes,
    soft hyphens, and any run of whitespace. Case, words, digits, super- and subscripts and punctuation are kept
    as written; a minus sign (U+2212) reads as a hyphen, as PDFs and typed notes mix the two."""
    text = _nfkc_keeping_scripts(text).translate(_TRANSLATE)
    return re.sub(r"\s+", " ", text).strip()


def text_forms(text: str) -> tuple[str, str]:
    """The cached text with a hyphen at a line break kept (genome-wide) and joined (signif-icant)."""
    return normalise(_BREAK.sub("-", text)), normalise(_BREAK.sub("", text))


# A structured abstract's section heading as Europe PMC's abstractText runs it into the next sentence, no space.
_HEADING = re.compile(
    r"(?:Background|Backgrounds|Introduction|Context|Importance|Objectives?|Aims?|Purpose|Rationale|Design|Setting|"
    r"Settings|Participants|Subjects|Exposures?|Interventions?|Measurements?|Measures|Methods?|Materials and methods|"
    r"Main outcomes? and measures?|Outcomes?|Results?|Findings|Discussion|Interpretation|Conclusions?|"
    r"Conclusions and relevance|Significance|Trial registration)$",
    re.IGNORECASE,
)


def _starts_clean(text: str, at: int) -> bool:
    """Nothing word-like runs into position `at`, or what does is a whole section heading glued on by the source."""
    if at == 0 or not text[at - 1].isalnum() and text[at - 1] != "_":
        return True
    start = at
    while start > 0 and text[start - 1].isalpha():
        start -= 1
    word = text[start:at]
    before_ok = start == 0 or not text[start - 1].isalnum()
    return before_ok and _HEADING.match(word) is not None and text[at].isupper()


def _ends_clean(text: str, end: int) -> bool:
    """Nothing word-like runs on from position `end`, or what follows is a section heading glued on by the source."""
    if end == len(text) or not text[end].isalnum() and text[end] != "_":
        return True
    stop = end
    while stop < len(text) and text[stop].isalpha():
        stop += 1
    return text[end].isupper() and any(
        _HEADING.match(text[end:k]) and (k == len(text) or text[k].isupper() or not text[k].isalnum())
        for k in range(stop, end, -1)
    )


def located(quote: str, forms: tuple[str, ...]) -> bool:
    """The quote occurs in a form of the text, starting and ending at a word boundary where the quote has a word
    character there; a structured abstract's heading glued to the sentence beside it counts as a boundary."""
    wanted = normalise(quote).strip('"').strip()
    if not wanted:
        return False
    head_is_word = wanted[0].isalnum() or wanted[0] == "_"
    tail_is_word = wanted[-1].isalnum() or wanted[-1] == "_"
    for form in forms:
        for m in re.finditer(re.escape(wanted), form):
            if (not head_is_word or _starts_clean(form, m.start())) and (not tail_is_word or _ends_clean(form, m.end())):
                return True
    return False


_TOKEN = re.compile(r"[A-Za-z0-9]{4,}")


class _Texts:
    """One note's cached files, each read raw once and normalised only when a quote is searched in it."""

    def __init__(self, paths: list[Path]) -> None:
        self.raw = {p.name: p.read_text(encoding="utf-8", errors="strict") for p in paths if p.is_file()}
        self._forms: dict[str, tuple[str, str]] = {}

    def forms(self, name: str) -> tuple[str, str]:
        if name not in self._forms:
            self._forms[name] = text_forms(self.raw[name])
        return self._forms[name]

    def find(self, quote: str, where: list[str]) -> str | None:
        """The first file of `where` that holds the quote; files holding the quote's longest word are tried first,
        which changes the time, never the answer."""
        tokens = _TOKEN.findall(quote)
        if tokens:
            probe = max(tokens, key=len)
            where = sorted(where, key=lambda n: probe not in self.raw[n])
        return next((n for n in where if located(quote, self.forms(n))), None)


def _cached_source(cache: Path, key: str) -> str | None:
    """What `curate fetch`'s sidecar says the cached text is (full_text, abstract); None without a readable one."""
    try:
        return json.loads((cache / f"{key}.source.json").read_text(encoding="utf-8")).get("source")
    except (OSError, ValueError, AttributeError):
        return None


def check_quotes(
    corpus: Path, cache: Path, keys: set[str] | None = None, module: str = "",
    progress: Callable[[int, int, str], None] | None = None,
) -> list[Finding]:
    """Every quote of every note (or of the notes `keys` names) found verbatim in `<cache>/<key>.txt`; a quote read
    at supplement or record depth in `<key>.supp-*.txt` too. No cached text is NO_TEXT, unknown. A key no note
    holds fails; a note that does not parse fails."""
    notes, broken = load_corpus(corpus)
    findings: list[Finding] = []
    wanted_keys = set(notes) | set(broken) if keys is None else keys
    for key in sorted(wanted_keys & set(broken)):
        findings.append(Finding(Kind.MALFORMED, module, corpus / f"{key}.md", detail=broken[key]))
    for key in sorted(wanted_keys - set(notes) - set(broken)):
        findings.append(Finding(Kind.NO_NOTE, module, corpus / f"{key}.md", detail="no such note"))
    todo = sorted(k for k in wanted_keys if k in notes)
    for done, key in enumerate(todo, 1):
        note = notes[key]
        article = cache / f"{key}.txt"
        supps = sorted(cache.glob(f"{glob.escape(key)}.supp-*.txt"))
        texts = _Texts([article, *supps])
        for qid, quote in note.quotes.items():
            if quote.depth in ("supplement", "record"):
                # the supplements first, then the article; a quote found in neither while no supplement is cached
                # is unknown, since the file it was read in is not there to search
                where = [n for n in sorted(texts.raw) if n != article.name] + ([article.name] if article.name in texts.raw else [])
                found = texts.find(quote.text, where) if where else None
                if found is None and not supps:
                    findings.append(Finding(Kind.NO_TEXT, module, note.path, qid, f"{key}.supp-*.txt"))
                    continue
            else:
                if article.name not in texts.raw:
                    findings.append(Finding(Kind.NO_TEXT, module, note.path, qid, article.name))
                    continue
                found = texts.find(quote.text, [article.name])
                if found is None and quote.depth != "abstract" and _cached_source(cache, key) == "abstract":
                    findings.append(Finding(Kind.SHALLOW_TEXT, module, note.path, qid,
                                            f"read at {quote.depth}; {article.name} holds only the abstract"))
                    continue
            if found is None:
                findings.append(Finding(Kind.NOT_FOUND, module, note.path, qid, quote.text[:80]))
            else:
                detail = "" if found == article.name else f"in {found}"
                findings.append(Finding(Kind.LOCATED, module, note.path, qid, detail))
        if progress is not None:
            progress(done, len(todo), key)
    return ordered(findings)


def summary(findings: list[Finding]) -> Counter[Kind]:
    return Counter(f.kind for f in findings)


def exit_code(findings: list[Finding]) -> int:
    """2 an input missing (a module not checked at all), 1 a failure, 4 nothing failed but something could not be
    checked, or nothing was checked; 0 all passed. Warnings and information change no exit."""
    kinds = {f.kind for f in findings}
    if kinds & INPUT_MISSING:
        return 2
    if kinds & FAILING:
        return 1
    if kinds & UNKNOWN or not kinds & (PASSING | FAILING):
        return 4
    return 0
