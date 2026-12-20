# Drafted row text: clopidogrel and CYP2C19

The curator's wording for the first release, written 2026-12-20 while the row format cannot yet hold
a claim keyed on an allele pair (see PROGRESS, "Blocked"). Nothing here depends on that format: when
it lands, this text is what the rows carry.

Every line below is read from `corpus/pmid-35034351.md` — the CPIC guideline for CYP2C19 genotype and
clopidogrel therapy, 2022 update — and from the panel's own `panels/cyp2c19/diplotypes.csv`, whose
forty-five clopidogrel lines were checked against that guideline's two tables and found faithful.

## The three indications, in the words the reader sees

The guideline's advice differs by why clopidogrel is being considered, so every row names which it
read. The panel's three contexts, written out:

| Panel's label | What the row says |
|---|---|
| `CVI ACS PCI` | a heart attack or unstable chest pain, or a stent or balloon opening of a heart artery — **either one on its own** |
| `CVI non-ACS non-PCI` | another heart or circulation reason, with neither of those: narrowed leg arteries, or a past heart attack with no procedure now |
| `NVI` | a stroke or mini-stroke, or a procedure on the arteries of the brain or neck |

"Either one on its own" is the guideline's own `and/or` (quote q14 with q3): a heart attack without a
procedure, and a planned stent without a heart attack, both fall here. Reading it as needing both
would wrongly send people to the second row.

## What the reader must understand before any result

Clopidogrel arrives switched off and the body has to switch it on; CYP2C19 does most of that work
(q1). So a result that does **less** means less of the drug's effect, not more — the opposite of what
"slow to clear a drug" usually suggests. Every conclusion below says this before anything else.

## The headlines

At most six words, the result itself, never advice and never a grade:

| Result | Headline |
|---|---|
| Normal | `Clopidogrel switched on as usual` |
| Rapid | `Clopidogrel switched on fully` |
| Ultrarapid | `Clopidogrel switched on faster` |
| Intermediate | `Clopidogrel switched on less` |
| Poor | `Clopidogrel switched on much less` |

## The conclusions

Fifteen: five results across three indications. Each opens with what the body does, then what the
guideline says for that indication, then what the reader can take to a prescriber. None tells anyone
to start, stop or change anything.

### Clopidogrel switched on as usual (`*1/*1`)

**All three indications.** Your file carries none of the four changes this test looks for, and the
fifth place it reads shows the common form, so clopidogrel is expected to be switched on at the usual rate and to work as it is meant to. For all
three reasons it is prescribed — a heart attack or a stent, another heart or circulation reason, or a
stroke or procedure on the brain's arteries — the 2022 CPIC guideline's advice is the ordinary 75 mg
a day, and it calls that advice strong (q10). **This does not mean the gene is normal.** This test
reads five places only and can tell apart five versions of CYP2C19; the guideline names others it
cannot see, including rare ones that switch the drug on poorly. A result of no tested change found is
exactly that, not a clean bill for the gene.

### Clopidogrel switched on fully (`*1/*17`) and switched on faster (`*17/*17`)

**A heart attack or a stent.** You carry a version that works at least as hard as usual, so
clopidogrel is expected to be switched on fully or a little faster. The 2022 CPIC guideline's advice
here is the ordinary 75 mg a day, called strong; it records no higher bleeding risk with this result
(q10 and the guideline's rapid and ultrarapid rows).

**Another heart or circulation reason, and a stroke or brain-artery procedure.** For these two the
guideline gives **no advice at all** for your result, and says why in its own words: there are not
enough data (q5, q8). That is the guideline declining, not this module failing to find its advice.
Nothing here says a different drug would be better or worse for you.

### Clopidogrel switched on less (`*1/*2`, `*1/*3`, `*1/*4`, `*17/*2`, `*17/*3`, `*17/*4`)

**A heart attack or a stent.** One of your two copies carries a version that does not switch
clopidogrel on, so less of the active drug is made, platelets stay more active while on it, and the
measured rate of heart attacks and strokes on clopidogrel is higher than for people without such a
copy. The 2022 CPIC guideline advises against the ordinary 75 mg dose where that is possible, and
names prasugrel and ticagrelor as alternatives at their usual doses; it calls this advice strong, and
notes that it was raised from moderate to strong in this version on the weight of outcome evidence
(q11, q3, q4). Taking more clopidogrel is not the answer: the guideline states that the evidence does
not support raising the dose on the strength of this gene (q9). Worth raising with whoever prescribes
it, before a procedure rather than after.

**Another heart or circulation reason.** The guideline gives **no advice** for your result here, and
says there are not enough data to give any (q5). The advice above belongs to the heart-attack and
stent setting and is not carried across. What the body does with the drug is the same; what the
guideline is willing to recommend from it is not.

**A stroke or brain-artery procedure.** The guideline suggests considering a different P2Y12-blocking
drug at its usual dose, where that is clinically suitable and nothing rules it out, and calls this
advice moderate rather than strong. It notes that prasugrel is not an option for someone with a past
stroke or mini-stroke (q7, q13). Here too, taking more clopidogrel is not the answer (q9).

### Clopidogrel switched on much less (`*2/*2`, `*2/*3`, `*2/*4`, `*3/*3`, `*3/*4`, `*4/*4`)

**A heart attack or a stent.** Both of your copies carry a version that does not switch clopidogrel
on, so very little of the active drug is made. The 2022 CPIC guideline advises avoiding clopidogrel
where that is possible and names prasugrel and ticagrelor at their usual doses; it calls this advice
strong (q12). A larger dose does not make up for it: the guideline records that even doses several
times the usual one fail to reach the usual effect when both copies are affected (q9).

**Another heart or circulation reason.** The same advice, which the guideline gives here too — avoid
clopidogrel if possible, prasugrel or ticagrelor otherwise — at moderate strength rather than strong,
resting on how the drug behaves rather than on outcome trials in this setting (q6).

**A stroke or brain-artery procedure.** Avoid clopidogrel where possible and consider a different
P2Y12-blocking drug at its usual dose, at moderate strength; prasugrel is not an option after a
stroke or mini-stroke (q13). A larger dose does not make up for it here either (q9).

## Two things no row may say

**Take more of it.** A reader told the drug is switched on less will reach for a bigger dose. The
guideline rules that out: the evidence does not support raising the clopidogrel dose on the strength
of this gene, and in the reduced-on-both-copies case even large doses do not reach the usual effect
(q9). Every conclusion for a reduced result carries this sentence.

**Your gene is fine.** Covered above for `*1/*1`, and it holds for every result: this test reads five
places and calls five versions. Anything else in CYP2C19 is invisible to it.

## The comparison against production, for each row's reason

Production `just-dna-seq/pharmgkb` 1.0.3 holds no CYP2C19 row at all. Its only clopidogrel rows are
six on CES1 rs71647871, which is the enzyme that disposes of the 85% of the dose that never becomes
active drug (q2) — a different gene answering a different question. So no row here repeats one there,
and each row's reason says so in those terms.
