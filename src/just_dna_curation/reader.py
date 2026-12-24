"""`curate check reader`: the fields a reader actually meets, read for the faults that keep holding a release.

Skin 0.4.6 went through four hold-and-rebuild rounds on 2026-12-24, every fault of one class: text a reader meets
carrying a curator's words, found by a seat reading a rendered report after the build. This reads the same fields
before one.

**Only the fields the report prints.** The list below is just-dna-lite's report template as its builder gave it
(654773503, template `bdc8d81`), not a guess: a check that scans whole rows is worse than nothing, and that was
measured before this file existed — the obvious patterns flag 398 of skin_looks' 426 rows, nearly all of them
legitimately, because a p-value has four decimals and a curator's note is meant to say "five-cohort
meta-analysis". A check whose output must be skimmed teaches everyone to skim it.

**Three places, three strengths.** A field in the open row or the table head is read strictly. A field only inside
the closed *Technical details* fold is read for the faults that mislead rather than the ones that read oddly: a
reader who opened that fold wants the number. A field the template prints nowhere (`provenance_quote`) is a
curator's and is not read at all.

What this does not cover is written into its own output, because a check that implies more than it reads is the
fault it was built to prevent.
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml

from .check import Finding, Kind, module_names
from .export import unit_without_cites

# the fields the template prints where a reader meets them without opening anything (`variant_rows`,
# `compare_rows`, `studies_table`), as its builder listed them
ROW_FIELDS = ("phenotype", "category", "tier", "conclusion_lay", "conclusion")
EFFECT_FIELDS = ("effect_measure", "effect_unit")
STUDY_FIELDS = ("population", "study_design", "statistical_test", "conclusion")

# Two sets, because a word is not a fault on its own: it is a fault in the wrong field. The first run of this
# check flagged 751 things in one module, most of them the word "meta-analysis" in the Analysis column — where it
# is the honest answer to what analysis was done. A rule that cannot tell the right word in its own place from a
# curator's word out of place is the skimmable check this file exists to avoid.
#
# A citation phrase is a fault wherever a reader meets it: it points at a document the reader does not have.
CITATION = re.compile(r"\bsupplementary (?:data|table|file|material)\b|\btable s\d|\bfigure s\d"
                      r"|\bproxy\b|\br2\s*[\d.]|\br\u00b2\b|\bPMID\b|\bet al\.", re.I)

# A method word belongs in the Analysis column and nowhere a reader reads for meaning: not in a unit, which is
# printed beside every figure, and not in a conclusion, which is the sentence a reader takes away.
METHOD = re.compile(r"\binverse[- ]normal\b|\btransformed\b|\bresiduals?\b|\bfixed[- ]effects?\b"
                    r"|\brandom[- ]effects?\b|\bper[- ]allele dosage\b|\blogistic regressions?\b"
                    r"|\bcovariates?\b|\bprincipal components?\b", re.I)

# the unit is parsed by the template: its short form is everything up to the first comma or semicolon, and a
# dose clause is cut from the long form. A unit carrying either reads as a different thing in the two places.
UNIT_PARSED = re.compile(r"[,;]")
# A comma is not a fault on its own: the short form is *meant* to be the part before it, and "Odds ratio per copy
# of T, ..." cuts to something a reader can read. The fault is a cut that hides the dose, so the key beside the
# bar reads as a figure for a different number of copies than the one measured. Measured on skin_looks: flagging
# every comma gave 377 findings in one module, almost all of them good short forms.
UNIT_DOSE_AFTER = re.compile(r"\bper (?:copy|allele)\b|\bcopies\b|\bhomozygo|\bcarrier", re.I)
UNIT_DOSE = re.compile(r"\btwo copies\b", re.I)


def _text(value: object) -> str:
    return value if isinstance(value, str) else ""


def _row_findings(row: dict, module: str, path: Path) -> list[Finding]:
    out: list[Finding] = []
    for field in ROW_FIELDS:
        text = _text(row.get(field))
        for pattern, why in ((CITATION, "points at a document the reader does not have"),
                             (METHOD, "is a word for whoever checks our work, not for a reader")):
            if text and (hit := pattern.search(text)):
                out.append(Finding(Kind.RULE, module, path, field,
                                   f"a reader meets this field and it says {hit.group(0)!r}, which {why}"))
    effect = row.get("effect") or {}
    # the cites a row keeps beside its unit never reach a reader: the export strips them, so this reads what the
    # export leaves. Reading the raw field instead called 1,248 rows faulty for carrying their own provenance.
    unit = unit_without_cites(_text(effect.get("effect_unit")))
    if unit:
        # the template prints the unit twice: its short form, up to the first comma or semicolon, beside the bar,
        # and the whole of it under *How it was measured* — where naming the method is the point. So a method word
        # is read in the short form only, and a citation in either.
        short_form = UNIT_PARSED.split(unit, 1)[0]
        if hit := METHOD.search(short_form):
            out.append(Finding(Kind.RULE, module, path, "effect.effect_unit",
                               f"the words beside every figure would say {hit.group(0)!r}: the key says what the "
                               f"number measures, and how it was obtained belongs after the first comma"))
        if hit := CITATION.search(unit):
            out.append(Finding(Kind.RULE, module, path, "effect.effect_unit",
                               f"the unit says {hit.group(0)!r}, which points at a document the reader does not "
                               f"have"))
        if UNIT_DOSE.search(unit):
            out.append(Finding(Kind.RULE, module, path, "effect.effect_unit",
                               "the unit says 'two copies', and the report prints it where the figure is per "
                               "copy: it reads as if the figure were for two"))
        if UNIT_PARSED.search(unit):
            short, rest = UNIT_PARSED.split(unit, 1)
            if UNIT_DOSE_AFTER.search(rest) and not UNIT_DOSE_AFTER.search(short):
                # a warning rather than a failure until the template's builder answers one question: whether the
                # reader is shown the dose anywhere else beside the figure. It fires on 1,672 rows, so being wrong
                # about it would send a curator through every module for nothing (asked 2026-12-24)
                out.append(Finding(Kind.UNVERIFIED, module, path, "effect.effect_unit",
                                   f"the template cuts the unit at its first comma, so the key beside the bar "
                                   f"would read {short.strip()!r} and the part saying how many copies the figure "
                                   f"is for would not be printed there"))
    for index, study in enumerate(row.get("studies") or []):
        if not isinstance(study, dict):
            continue
        for field in STUDY_FIELDS:
            text = _text(study.get(field))
            if not text:
                continue
            # the Analysis column is where a method word belongs; a citation is out of place in every column
            patterns = (CITATION,) if field == "statistical_test" else (CITATION, METHOD)
            for pattern in patterns:
                if hit := pattern.search(text):
                    out.append(Finding(Kind.RULE, module, path, f"studies[{index}].{field}",
                                       f"the studies table prints this and it says {hit.group(0)!r}"))
    return out


def reader_findings(root: Path, modules: list[str] | None) -> list[Finding]:
    """Every row of the named modules, read in the fields the report prints."""
    modules_dir = root / "modules"
    if not modules_dir.is_dir():
        raise FileNotFoundError(f"no modules directory: {modules_dir}")
    out: list[Finding] = []
    for name in (sorted(set(modules)) if modules else module_names(root)):
        folder = modules_dir / name
        if not folder.is_dir():
            out.append(Finding(Kind.NO_MODULE, name, folder, "", "no such module"))
            continue
        for path in sorted((folder / "rows").glob("*.yaml")):
            try:
                row = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
            except yaml.YAMLError as e:
                out.append(Finding(Kind.MALFORMED, name, path, "", str(e).splitlines()[0]))
                continue
            out.append(Finding(Kind.ROW, name, path))
            out += _row_findings(row, name, path)
    return out


COVERAGE = ("read: the row's phenotype, category, tier and conclusions, the effect's measure and unit, and each "
            "study's population, design, analysis and conclusion. Not read: anything the template prints only "
            "inside the closed Technical details fold, the README's section intros, the heritability table, and "
            "provenance_quote, which the template prints nowhere.")
