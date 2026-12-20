# Drafted row text: fluvastatin and CYP2C9

The curator's wording for statin_response 0.3.0, written 2026-12-20 before the CYP2C9 star-allele
tables are in the module's seed, so the model-reviewer can read the text before anything is encoded.
Every line is read from `corpus/pmid-35152405.md`, the CPIC guideline for SLCO1B1, ABCG2 and CYP2C9
and statin-associated musculoskeletal symptoms, second reading (q5–q14).

## What the reader must understand before any result

Fluvastatin leaves the body mostly through one enzyme, CYP2C9. A version of the gene that works less
well clears the drug more slowly, so more of it stays in the blood, and the guideline's concern is
that more drug in the blood goes with a higher chance of muscle aches and weakness (q7, q13, q14).
This is the opposite direction from clopidogrel in drug_response, where less enzyme means less
effect: here less enzyme means more drug. Every conclusion says which way it runs before anything
else.

**It is fluvastatin only.** The guideline is explicit that CYP2C9 does not change how the body
handles the other statins (q7). A reader on simvastatin, atorvastatin, rosuvastatin, pravastatin,
pitavastatin or lovastatin learns nothing about their own statin from this result, and the rows say
so rather than leaving them to assume.

## The headlines

At most six words, the result itself, never advice and never a grade. They say how much of the drug
is expected to be cleared, and promise nothing about whether anyone will have symptoms:

| Result | Headline |
|---|---|
| Normal | `Fluvastatin cleared at the usual rate` |
| Intermediate | `Fluvastatin cleared more slowly than usual` |
| Poor | `Fluvastatin cleared much more slowly` |

## The three conclusions

Each stands alone: what the body does, which drug it is about, what the guideline advises the
prescriber, and the prescriber deciding. **No row names a dose in milligrams** — the guideline's
recommendation is a cap, and this module already holds that rule from ABCG2's "roughly double the
dose". A row says "a lower starting dose than usual", never a number.

### Fluvastatin cleared at the usual rate

Fluvastatin leaves the body mostly through one enzyme, CYP2C9, and both of your copies of that gene
are versions that work at the usual rate. So fluvastatin is expected to be cleared as usual and to
reach the usual level in the blood. For fluvastatin the 2022 CPIC guideline's advice is the starting
dose the prescriber would choose anyway, adjusted as the condition being treated requires, and it
calls that advice strong. This says nothing about any other statin: CYP2C9 does not change how the
body handles simvastatin, atorvastatin, rosuvastatin, pravastatin, pitavastatin or lovastatin. Any
change to what you take is your prescriber's to make.

### Fluvastatin cleared more slowly than usual

Fluvastatin leaves the body mostly through one enzyme, CYP2C9, and one of your two copies is a
version that works less well. So fluvastatin is cleared more slowly and more of it stays in the
blood than usual, which the guideline says may mean a higher chance of muscle aches and weakness.
For fluvastatin the 2022 CPIC guideline advises the prescriber to begin at a lower starting dose
than usual, and, where more is needed for the drug to work, to consider a different statin or to
add a non-statin medicine rather than raise the fluvastatin. It calls this advice moderate rather
than strong. This says nothing about any other statin. Worth raising with whoever prescribes it,
and nothing here is a reason to change or stop a medicine on your own.

### Fluvastatin cleared much more slowly

Fluvastatin leaves the body mostly through one enzyme, CYP2C9, and both of your copies are versions
that work less well, or one does not work at all. So fluvastatin is cleared much more slowly and
considerably more of it stays in the blood, which the guideline says may mean a higher chance of
muscle aches and weakness. For fluvastatin the 2022 CPIC guideline advises the prescriber to begin
at a lower starting dose still, and, where more is needed, to consider a different statin or a
non-statin medicine alongside rather than raise the fluvastatin. It calls this advice moderate. This
says nothing about any other statin. Worth raising with whoever prescribes it, and nothing here is a
reason to change or stop a medicine on your own.

## What an unresolved call says, and why it is not drug_response's wording

drug_response reads a panel that calls five versions of CYP2C19, so every row there carries a flag
saying the test reads some sites of the gene and can never report it unchanged. **That wording does
not fit here.** This module matches a reader's file against the full list of versions CPIC publishes,
so what cannot be resolved is a property of their own data, not of a fixed panel.

So where a call cannot be made, the row says which versions the reader's file did support and leaves
the rest unknown, in these words:

> Your file did not carry enough information at this gene to name both of your copies, so this
> result is unknown rather than normal. The places that could be read are listed above; the rest
> were not covered by the data you uploaded.

And it never prints a recommendation on a pair that was not established, exactly as drug_response's
first acceptance control requires.

## Three things no row may say

**A number of milligrams.** The guideline's recommendation for both reduced results is a dose cap,
and the cap is a prescriber's instrument. A reader told a number will measure their own tablets
against it. The rows say "a lower starting dose than usual" and leave the figures in the corpus note
(q8, q13, q14).

**Anything about another statin.** CYP2C9 affects fluvastatin and leaves the other six alone (q7). A
row that is silent on this invites a reader on simvastatin to apply it to themselves, so every row
says it outright.

**Your gene is normal.** A normal-metabolizer result means the versions that were read work at the
usual rate, not that nothing else in the gene matters.

## Combined advice, deliberately left out of this pass

The guideline publishes combined tables for SLCO1B1 with CYP2C9, and says in the same breath that
little is known about adjusting initial doses on combined genotype and that those tables are
extrapolated from the single-gene evidence rather than evidenced in their own right (q10). A row
built on them would read as firmer than the guideline itself. One case is concrete and is the
exception: a poor CYP2C9 result together with decreased or poor SLCO1B1 function, where the
guideline recommends a different drug outright rather than a lower dose, because no fluvastatin form
below the lower cap exists (q11). That one is worth a row once the single-gene rows are in and read.
