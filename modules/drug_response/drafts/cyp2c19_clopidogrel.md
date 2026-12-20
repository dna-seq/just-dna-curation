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

At most six words, the result itself, never advice and never a grade. They say how much of the drug
is expected to be switched on, and promise nothing about how well it will work:

| Result | Headline |
|---|---|
| Normal | `Clopidogrel switched on as usual` |
| Rapid | `Clopidogrel switched on usual or more` |
| Ultrarapid | `Clopidogrel switched on more than usual` |
| Intermediate | `Clopidogrel switched on less than usual` |
| Poor | `Clopidogrel switched on much less` |

## The conclusions

Fifteen: five results across three indications. **Each one stands on its own** — a reader meets
exactly one, so each names what the body does, which reason for the drug it is answering, what the
2022 CPIC guideline says for that pair, and that any change is the prescriber's to make. None tells
anyone to start, stop, avoid or switch anything, and none names a dose other than the ordinary one.

### Clopidogrel switched on as usual (`*1/*1`)

**For a heart attack or unstable chest pain, or a stent or balloon opening of a heart artery —
either one on its own.** Your file carries none of the four changes this test looks for, and the
fifth place it reads shows the common form, so clopidogrel is expected to be switched on at the
usual rate. For this reason for the drug, the 2022 CPIC guideline's advice is the ordinary 75 mg a
day, and it calls that advice strong (q10). Nothing here asks you to change anything; your
prescriber is the one to raise it with.

**For another heart or circulation reason, with neither a heart attack nor a procedure now.** None
of the four changes this test looks for is in your file and the fifth place reads as the common
form, so clopidogrel is expected to be switched on at the usual rate. For this reason for the drug,
the guideline's advice is the ordinary 75 mg a day at strong strength (q10). Any change to what you
take is your prescriber's to make.

**For a stroke or mini-stroke, or a procedure on the arteries of the brain or neck.** None of the
four changes this test looks for is in your file and the fifth place reads as the common form, so
clopidogrel is expected to be switched on at the usual rate. For this reason for the drug, the
guideline's advice is the ordinary 75 mg a day at strong strength (q10). Any change to what you take
is your prescriber's to make.

**This does not mean the gene is normal.** This test reads five places only and can tell apart five
versions of CYP2C19; the guideline names others it cannot see, including rare ones that switch the
drug on poorly. A result of no tested change found is exactly that, not a clean bill for the gene.
It is carried on all three of the above.

### Clopidogrel switched on usual or more (`*1/*17`)

**For a heart attack or unstable chest pain, or a stent or balloon opening of a heart artery —
either one on its own.** Clopidogrel arrives switched off and your body has to switch it on;
CYP2C19 does most of that work. You carry one version of CYP2C19 that works harder than the common
one. Your body is expected to make the usual amount of active clopidogrel or more. For this reason
for the drug, the 2022 CPIC guideline's advice is the ordinary 75 mg a day, called strong, and it
records no higher bleeding risk with this result (q10 and the guideline's rapid and ultrarapid
rows). Any change to what you take is your prescriber's to make.

**For another heart or circulation reason, with neither a heart attack nor a procedure now.**
Clopidogrel arrives switched off and your body has to switch it on; CYP2C19 does most of that
work. You carry one version of CYP2C19 that works harder than the common one. Your body is
expected to make the usual amount of active clopidogrel or more. For this reason for the drug the
guideline gives **no advice at all** for your result, and says why in its own words: there are not
enough data (q5). That is the guideline declining, not this module failing to find its advice, and
nothing here says any drug would be better or worse for you. What you take is between you and your
prescriber.

**For a stroke or mini-stroke, or a procedure on the arteries of the brain or neck.** Clopidogrel
arrives switched off and your body has to switch it on; CYP2C19 does most of that work. You carry
one version of CYP2C19 that works harder than the common one. Your body is expected to make the
usual amount of active clopidogrel or more. For this reason for the drug the guideline gives **no
advice at all** for your result, again for want of data on outcomes and bleeding in this setting
(q8). That is the guideline declining, not a missing answer here, and nothing in it says any drug
would be better or worse for you. What you take is between you and your prescriber.

### Clopidogrel switched on more than usual (`*17/*17`)

**For a heart attack or unstable chest pain, or a stent or balloon opening of a heart artery —
either one on its own.** Clopidogrel arrives switched off and your body has to switch it on;
CYP2C19 does most of that work. Both of your copies carry a version of CYP2C19 that works harder
than the common one. Your body is expected to make more active clopidogrel than usual. For this
reason for the drug, the 2022 CPIC guideline's advice is the ordinary 75 mg a day, called strong,
and it records no higher bleeding risk with this result (q10 and the guideline's rapid and
ultrarapid rows). Any change to what you take is your prescriber's to make.

**For another heart or circulation reason, with neither a heart attack nor a procedure now.**
Clopidogrel arrives switched off and your body has to switch it on; CYP2C19 does most of that
work. Both of your copies carry a version of CYP2C19 that works harder than the common one. Your
body is expected to make more active clopidogrel than usual. For this reason for the drug the
guideline gives **no advice at all** for your result, and says why in its own words: there are not
enough data (q5). That is the guideline declining, not this module failing to find its advice, and
nothing here says any drug would be better or worse for you. What you take is between you and your
prescriber.

**For a stroke or mini-stroke, or a procedure on the arteries of the brain or neck.** Clopidogrel
arrives switched off and your body has to switch it on; CYP2C19 does most of that work. Both of
your copies carry a version of CYP2C19 that works harder than the common one. Your body is
expected to make more active clopidogrel than usual. For this reason for the drug the guideline
gives **no advice at all** for your result, again for want of data on outcomes and bleeding in
this setting (q8). That is the guideline declining, not a missing answer here, and nothing in it
says any drug would be better or worse for you. What you take is between you and your prescriber.



### Clopidogrel switched on less than usual (`*1/*2`, `*1/*3`, `*1/*4`, `*17/*2`, `*17/*3`, `*17/*4`)

**For a heart attack or unstable chest pain, or a stent or balloon opening of a heart artery —
either one on its own.** One of your two copies carries a version that does not switch clopidogrel
on, so less of the active drug is made, platelets stay more active while on it, and the measured
rate of heart attacks and strokes on clopidogrel is higher than for people without such a copy. For
this reason for the drug, the 2022 CPIC guideline advises the prescriber against the ordinary 75 mg
dose where that is possible, and names prasugrel and ticagrelor at their usual doses as alternatives
where they are clinically suitable and nothing rules them out — prasugrel is not an option for
someone who has had a stroke or mini-stroke. It calls this advice strong, raised from moderate in
this version on the weight of outcome evidence (q11, q3, q4). This result alone does not justify a higher dose. Discuss any change
with your prescriber (q9). This is worth raising with whoever prescribes it, before a procedure rather than after; the
decision is theirs, and nothing here is a reason to change or stop a medicine on your own.

**For another heart or circulation reason, with neither a heart attack nor a procedure now.** One of
your two copies carries a version that does not switch clopidogrel on, so less of the active drug is
made and platelets stay more active while on it. For this reason for the drug the guideline gives
**no advice** for your result, and says there are not enough data to give any (q5). The advice it
gives in the heart-attack and stent setting belongs there and is not carried across: what the body
does with the drug is the same, what the guideline is willing to recommend from it is not. Worth
raising with your prescriber, who decides what you take.

**For a stroke or mini-stroke, or a procedure on the arteries of the brain or neck.** One of your
two copies carries a version that does not switch clopidogrel on, so less of the active drug is made
and platelets stay more active while on it. For this reason for the drug, the guideline suggests the
prescriber consider a different platelet-blocking drug of the same class at its usual dose, where
that is clinically suitable and nothing rules it out, and calls this advice moderate rather than
strong; it notes that prasugrel is not an option for someone who has had a stroke or mini-stroke
(q7, q13). This result alone does not justify a higher dose. Discuss any change with your prescriber (q9). Worth raising with your
prescriber, who decides what you take.

### Clopidogrel switched on much less (`*2/*2`, `*2/*3`, `*2/*4`, `*3/*3`, `*3/*4`, `*4/*4`)

**For a heart attack or unstable chest pain, or a stent or balloon opening of a heart artery —
either one on its own.** Both of your copies carry a version that does not switch clopidogrel on, so
very little of the active drug is made and platelets stay far more active while on it. For this
reason for the drug, the 2022 CPIC guideline advises the prescriber to avoid clopidogrel where that
is possible and names prasugrel and ticagrelor at their usual doses where they are clinically
suitable and nothing rules them out — prasugrel is not an option for someone who has had a stroke or
mini-stroke. It calls this advice strong (q12). A larger dose does not make up for it: the guideline
records that raising the dose is not likely to produce enough effect when both copies are affected
(q9). Take this to whoever prescribes it; the decision is theirs, and nothing here is a reason to
change or stop a medicine on your own.

**For another heart or circulation reason, with neither a heart attack nor a procedure now.** Both
of your copies carry a version that does not switch clopidogrel on, so very little of the active
drug is made. For this reason for the drug the guideline gives the same advice as in the
heart-attack and stent setting — avoid clopidogrel if possible, otherwise prasugrel or ticagrelor
where they are clinically suitable and nothing rules them out, prasugrel not being an option after a
stroke or mini-stroke — but at moderate strength rather than strong, resting on how the drug behaves
rather than on outcome trials in this setting (q6). A larger dose does not make up for it (q9). Take
this to whoever prescribes it; the decision is theirs.

**For a stroke or mini-stroke, or a procedure on the arteries of the brain or neck.** Both of your
copies carry a version that does not switch clopidogrel on, so very little of the active drug is
made. For this reason for the drug, the guideline advises the prescriber to avoid clopidogrel where
possible and to consider a different platelet-blocking drug of the same class at its usual dose,
where that is clinically suitable and nothing rules it out, at moderate strength; prasugrel is not
an option for someone who has had a stroke or mini-stroke (q7, q13). A larger dose does not make up
for it here either (q9). Take this to whoever prescribes it; the decision is theirs.

## Three things no row may say

**Take more of it.** A reader told the drug is switched on less will reach for a bigger dose. Every
conclusion for a reduced result therefore says that the result alone does not justify a higher dose
and that any change is to be discussed with the prescriber. The evidence behind that line stays in
the note rather than the row: the guideline does not support raising the dose on the strength of
this gene, and where both copies are affected raising it is not likely to produce enough effect
(q9). The guideline does leave one
exception for an intermediate result where clopidogrel cannot be avoided, at a dose it names; that
is a prescriber's judgement on a drug they are prescribing, so no row names that dose or suggests
it. The only dose a row ever names is the ordinary one.

**Your gene is fine.** Covered above for `*1/*1`, and it holds for every result: this test reads five
places and calls five versions. Anything else in CYP2C19 is invisible to it. Nor does any row say the
drug will work as it is meant to: how much is switched on is what the gene tells us, not the outcome.

**Do this.** No row tells the reader to avoid, start, stop or switch a drug. Where the guideline
makes a recommendation, the row says it is the guideline's advice to the prescriber, names the
conditions it attaches (clinically suitable, nothing ruling it out, prasugrel not after a stroke or
mini-stroke), and ends with the prescriber deciding.

## The comparison against production, for each row's reason

Production `just-dna-seq/pharmgkb` 1.0.3 holds no CYP2C19 row at all. Its only clopidogrel rows are
six on CES1 rs71647871, which is the enzyme that disposes of the 85% of the dose that never becomes
active drug (q2) — a different gene answering a different question. So no row here repeats one there,
and each row's reason says so in those terms.
