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
