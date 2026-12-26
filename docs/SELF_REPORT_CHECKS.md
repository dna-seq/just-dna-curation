# Checks against what people say about themselves

RM39's output lives here: one section per module checked against openSNP contributors' own answers, each with how
it was run, what came out, and what it cannot show. **A finding, never a score.** No accuracy figure is computed
from this data and no module is ever tuned to agree with it better — that would be fitting our evidence to a noisy
label, which is the fault D9 removed from four modules wearing a different costume.

**What the data is.** openSNP's final dump, April 2025, published under a public-domain waiver: people who
uploaded a genotype file and answered questions about themselves. The files and answers stay on the machine,
outside this repository, and nothing from them reaches a reader (RM39). The numbers below are tallies over
hundreds of people; no individual is described.

**What a disagreement means, written before any number existed.** Self-report is not the trait. A person may
avoid milk without the genotype, or carry the persistence version and avoid milk anyway. So a mismatch is not
automatically our fault and agreement is not proof we are right. What this catches, and nothing else we run
catches, is a module wrong in a way no paper can reveal: a flipped allele, a wrong reference base, a call
backwards for everybody.

---

## lactose_tolerance, 2026-12-24

**How.** The module's call is read from the module's own shipped rows — each row states a `state` per genotype,
and `protective` is the module telling the reader that version keeps lactase working; the rows themselves say one
copy is enough, so a person carrying any shipped persistence genotype is "the module says persistent". The
self-reported answers are classed by the scout's own class rules (`scout/opensnp/CLASS_RULES.md`), unchanged. The
script and its per-person output sit beside the data, outside this repository. 533 people gave one answer that
classes; 487 of them have a genotype file the reader could open; 486 got a call.

**What came out.**

| the module says | said tolerant | said partly | said intolerant | total |
|---|---|---|---|---|
| persistent | 297 | 45 | 41 | 383 |
| not persistent | 29 | 19 | 55 | 103 |

**The finding: nothing here contradicts the module.** Among the people it calls persistent, 78 % say they tolerate
milk; among those it does not, 53 % say they do not and 28 % say they do. The direction is the one the papers
report and the pattern is dominant, as lactase persistence is. Nothing suggests a flipped allele: the two European
variants agree on 364 people and disagree on 19, which is the linkage between them plus the gaps in consumer
arrays, not a strand fault.

**The disagreement that remains is the size self-report produces.** 41 people the module calls persistent say they
are intolerant, and 29 it does not call persistent say they are tolerant. Both are ordinary for this question:
self-diagnosed intolerance and measured malabsorption are known to part company often, in both directions. These
numbers are recorded, not explained away, and they are not a score of anything.

**What the check did find, and it is about coverage rather than about calls.** The module ships six variants, and
in these 486 files they are read this often:

| variant | read in | what it is |
|---|---|---|
| rs4988235 | 99.2 % | the European persistence version |
| rs182549 | 96.7 % | its partner on the same haplotype |
| rs41380347 | 84.8 % | Arabian |
| rs41525747 | 84.8 % | East African |
| rs145946881 | 13.6 % | East African |
| rs869051967 | **0 of 486** | East African |

So the call rests in practice on one haplotype, and the rows added for people of other ancestries fire rarely: of
the 486, five people were called persistent by something other than the European version. One row is on no file
here at all.

**That is not a fault in the rows and it is a real question about the report.** The rows are right and they
matter for the people who carry those versions. What the check cannot settle from here is what a report says when
a site is simply absent from someone's file: a version the file never measured must not read as "you do not carry
it". That is RM29's fault in another module — a caller with no reference base cannot tell "matches the reference"
from "nothing is known" — and it bites hardest for exactly the readers these four rows were added for. Asked of
the module seat and of just-dna-lite, 2026-12-24.

**Not done here, and deliberately:** no module was changed, no row was re-weighted, and no figure from this
tally appears in any module's text.

---

## Handedness, migraine and irritable bowel, 2026-12-25: these people cannot tell

**The finding: nothing is learned about the rows of these three sections, for or against.** That is not a pass. Run
with `curate check phenotypes`, whose answer classes were committed before any genotype was read (77af2d464).

These sections hold many rows that each move the odds by a few per cent, so no row says yes or no about a person. The
command sums each person's rows and compares those who report the trait with those who do not, on a scale where +1 is
what right rows give and -1 is what rows that are all backwards give (`docs/FORMATS.md`).

| section | report it | do not | rows together | 95 % range | places a typical file holds |
|---|---|---|---|---|---|
| sleep_rhythm_quirks, left-handedness | 168 | 1,043 | +0.25 | -3.87 to +4.38 | 4 of 28 |
| sleep_rhythm_quirks, both hands | 46 | 594 | -3.92 | -15.13 to +7.30 | 1 of 3 |
| bones_joints_pain, migraine | 224 | 152 | +0.25 | -1.03 to +1.52 | 19 of 95 |
| gut_liver_teeth, irritable bowel | 113 | 92 | +3.25 | -4.60 to +11.09 | 1 of 4 |

Every range holds both +1 and -1. Migraine is the nearest to an answer: its range only just reaches -1.

**Why: the files do not hold the rows.** A consumer file reports the places its chip measures, and a scan's strongest
places are mostly ones that the study filled in by calculation. So a person who brings such a file sees about one in six
of these results, whatever we curate. What a report says about the other five is a question for just-dna-lite.

**A rule changed after the first run, and why it could.** The first run left out anyone whose file held under half of a
section's places. That left 6 people for handedness and 4 for migraine, and no figure was computed for either. For
irritable bowel one was, +5.60 with a range from -5.78 to +16.98, and it told nothing. The rule was replaced because of
the coverage alone: a place not read now adds nothing to a person's sum.

**What would settle it:** more people, or the missing places filled in by calculation from their neighbours. Neither is
planned. The other candidates in `scout/opensnp/CHECK_CANDIDATES.md` have fewer answers than these and the same files.

**Lactose, run again by the command:** 352 people agree with the module, 69 do not and 64 say "partly", against 352,
70 and 64 by the script of 24 December. The command leaves out a place that two files of one person give differently.

---

## Run again 2026-12-25 with files the reader had been skipping

**The finding: migraine moves from "cannot tell" to "rows backwards for everybody are ruled out"; nothing else changes its
answer.** About one upload in seventy is a gzip archive under a `.txt` name, and a few separate their columns with
spaces. The reader took both for unreadable. It reads them now (`tests/test_phenotypes.py` holds a case of each), and
only one file in the whole dump still cannot be opened.

| section | report it | do not | rows together | 95 % range | answer |
|---|---|---|---|---|---|
| lactose_tolerance, milk | 365 agree | 75 disagree | | | nothing contradicts the module |
| sleep_rhythm_quirks, left-handedness | 172 | 1,093 | +0.06 | -3.97 to +4.10 | cannot tell |
| sleep_rhythm_quirks, both hands | 46 | 600 | -3.59 | -14.73 to +7.55 | cannot tell |
| bones_joints_pain, migraine | 232 | 161 | +0.30 | -0.94 to +1.55 | not backwards; no clear lean |
| gut_liver_teeth, irritable bowel | 120 | 96 | +2.83 | -4.79 to +10.45 | cannot tell |

For migraine the range no longer reaches -1, by a small margin and with 17 more people than before. It still holds
zero, so it does not say that the rows are right. Lactose has 67 people who say "partly".
