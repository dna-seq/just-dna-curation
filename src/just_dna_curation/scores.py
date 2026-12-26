"""`curate check scores`: each polygenic score a module carries, against just-prs's own grades (RM53, D45).

Anton, 2026-12-25: "we trust what we made in our parquets so if things are bad quality and excluded we do not use", and
"I actually trust PRS scores with hundreds of thousands params little". So a score fails when just-prs excludes it,
grades it Low, does not hold it, or when it reads 100,000 variants or more. Coronary had published two excluded scores
and nothing had compared them. The grades are `index/prs_grades.csv`, written by `scripts/prs_index.py`.

A grade comes from one test, and the test may be of something else: PGS005315 is built for lean mass, and its Moderate
grade is for new heart failure. So a score also fails when the trait it is named for and the trait of that test share no
telling word. Two traits that share one and still differ pass here: this reads names, it does not judge them.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

from .check import Finding, Kind, module_names

GRADES = Path("index") / "prs_grades.csv"
DECLARED = "low_scores.csv"   # beside vocab.yaml: scores the person asked for although they are graded Low (D46)
RESEARCH_ONLY = "research_only"
USED = frozenset({"High", "Normal", "Moderate"})
MOST_VARIANTS = 100_000   # the lead's reading of "hundreds of thousands" (D45)

# Words too common to show that two names mean one trait.
COMMON = frozenset({"and", "for", "the", "with", "disease", "disorder", "level", "levels", "serum", "blood", "body",
                    "heart", "incident", "risk", "time", "event", "tte", "measurement", "other", "natural", "before"})
# One trait under two names that share no word: (what the score is named for, what its test is named).
SAME_TRAIT = frozenset({("Alzheimer's disease", "AD")})


def _words(name: str) -> set[str]:
    words = {w for w in re.findall(r"[a-z0-9]+", name.lower()) if len(w) > 2} - COMMON
    return {w.removesuffix("s") for w in words}   # triglycerides, triglyceride


def same_trait(trait: str, tested_on: str) -> bool:
    """Whether the two names share a telling word, are the same name, or are listed as one trait."""
    return (trait.strip().lower() == tested_on.strip().lower() or (trait, tested_on) in SAME_TRAIT
            or bool(_words(trait) & _words(tested_on)))


def fault(score: str, grades: dict[str, dict[str, str]], low_declared: bool = False) -> str | None:
    """Why this score may not be in a module, or None. `low_declared` waives the grade Low and nothing else."""
    known = grades.get(score)
    if known is None:
        return "just-prs's catalogue does not hold this score"
    if known["excluded"] == "yes":
        return "just-prs excludes this score as unreliable"
    if known["grade"] not in USED and not (low_declared and known["grade"] == "Low"):
        return f"just-prs grades this score {known['grade']}"
    if not known["n_variants"].isdigit():
        return "how many variants this score reads is not known"
    if int(known["n_variants"]) >= MOST_VARIANTS:
        return f"it reads {int(known['n_variants']):,} variants, where a module takes fewer than {MOST_VARIANTS:,}"
    if not known["tested_on"]:
        return "just-prs holds no test of this score, so what its grade rests on is not known"
    if not same_trait(known["trait"], known["tested_on"]):
        return (f"it is named for {known['trait']!r} and its grade comes from a test on {known['tested_on']!r}; "
                "if those are one trait, add the pair to SAME_TRAIT in scores.py")
    return None


def score_findings(root: Path, modules: list[str] | None) -> list[Finding]:
    """Every score of the named modules' `spec/pgs.csv`; without the grades file the answer is unknown."""
    if not (root / "modules").is_dir():
        raise FileNotFoundError(f"no modules directory: {root / 'modules'}")
    grades: dict[str, dict[str, str]] = {}
    if (root / GRADES).is_file():
        with (root / GRADES).open(encoding="utf-8", newline="") as fh:
            grades = {r["pgs_id"]: r for r in csv.DictReader(fh)}
    out: list[Finding] = []
    for name in sorted(set(modules)) if modules else module_names(root):
        folder = root / "modules" / name
        path = folder / "spec" / "pgs.csv"
        if not folder.is_dir():
            out.append(Finding(Kind.NO_MODULE, name, folder, "", "no such module"))
            continue
        if not path.is_file():
            continue
        with path.open(encoding="utf-8", newline="") as fh:
            reader = csv.reader(fh)
            header = next(reader, [])
            lines = [(reader.line_num, r) for r in reader if r]
        # An unquoted comma shifts every later cell of its line, and csv.DictReader hides it.
        for number, cells in lines:
            if len(cells) != len(header):
                out.append(Finding(Kind.RULE, name, path, f"line {number}", f"{len(cells)} fields where the header has "
                                   f"{len(header)}: a cell with a comma in it needs quotes"))
        ids = [str(dict(zip(header, r)).get("pgs_id") or "") for _, r in lines]
        tiers = {i: dict(zip(header, r)).get("research_tier") or "" for i, (_, r) in zip(ids, lines, strict=True)}
        declared: dict[str, str] = {}
        if (folder / DECLARED).is_file():
            with (folder / DECLARED).open(encoding="utf-8", newline="") as fh:
                declared = {r["pgs_id"]: (r["reason"] or "").strip() for r in csv.DictReader(fh)}
            for score in sorted(set(declared) - set(ids)):
                out.append(Finding(Kind.STALE_DECLARATION, name, folder / DECLARED, score, "declared, and not in spec/pgs.csv"))
        if not grades:
            out.append(Finding(Kind.NO_REFERENCE, name, path, "pgs_id",
                               f"{GRADES} is missing or empty, so {len(ids)} score(s) were not checked: unknown"))
            continue
        for score in ids:
            out.append(Finding(Kind.ROW, name, path, score))
            if why := fault(score, grades, low_declared=bool(declared.get(score))):
                out.append(Finding(Kind.RULE, name, path, score, why))
            elif fault(score, grades):   # Low, and declared
                if tiers[score] != RESEARCH_ONLY:
                    out.append(Finding(Kind.RULE, name, path, score, f"graded Low and declared in {DECLARED}, so its "
                                       f"research_tier must be {RESEARCH_ONLY}, not {tiers[score]!r}"))
                else:
                    out.append(Finding(Kind.UNVERIFIED, name, path, score, f"graded Low, carried as declared: {declared[score]}"))
    return out
