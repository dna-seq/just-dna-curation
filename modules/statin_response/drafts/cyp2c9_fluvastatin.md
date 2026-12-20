# Drafted row text: fluvastatin and CYP2C9

The curator's wording for statin_response 0.3.0, written 2026-12-20 before the CYP2C9 star-allele
tables are in the module's seed, so the model-reviewer can read the text before anything is encoded.
Every line is read from `corpus/pmid-35152405.md`, the CPIC guideline for SLCO1B1, ABCG2 and CYP2C9
and statin-associated musculoskeletal symptoms, second reading (q5–q14).

Revised 2026-12-20 on the model-reviewer's reading of CPIC Tables 1 and 4 (653196126). What changed
and why is at the end, under "What the first draft got wrong".

## What the reader must understand before any result

Fluvastatin leaves the body mostly through one enzyme, CYP2C9. A pair of gene versions that work
less well clears the drug more slowly, so more of it stays in the blood, and the guideline's concern
is that more drug in the blood goes with a higher chance of muscle aches and weakness (q7, q13,
q14). This is the opposite direction from clopidogrel in drug_response, where less enzyme means less
effect: here less enzyme means more drug. Every conclusion says which way it runs before anything
else.

**It is fluvastatin only.** The guideline is explicit that CYP2C9 does not change how the body
handles the other statins (q7). A reader on simvastatin, atorvastatin, rosuvastatin, pravastatin,
pitavastatin or lovastatin learns nothing about their own statin from this result, and every row
carries the line **"This result applies only to fluvastatin."**

**The result is the pair, never a count of copies.** CPIC reads the two versions together as one
predicted activity, and counting them separately gets it wrong: `*2/*2` is an intermediate result
though neither copy is the common one, and `*1/*3` is intermediate too though one copy does not
work at all. So the rows never say "one of your copies"; they say what the pair together is expected
to do. Test cases the wording must survive: `*2/*2` and `*1/*3` both intermediate, `*2/*3` and
`*3/*3` poor, `*1/*7` indeterminate.

## The headlines

At most six words, the result itself, never advice and never a grade. They say how the pair is
expected to clear the drug, and promise nothing about whether anyone will have symptoms:

| Result | Headline |
|---|---|
| Normal | `Fluvastatin cleared at the usual rate` |
| Intermediate | `Fluvastatin cleared more slowly than usual` |
| Poor | `Fluvastatin cleared much more slowly` |
| Indeterminate | `Fluvastatin clearance cannot be predicted` |

## The four conclusions

Each stands alone: what the pair does, which drug it is about, what the guideline advises the
prescriber, and the prescriber deciding. **No row names a dose in milligrams** — the guideline's
recommendation is a ceiling on the starting dose, and this module already holds that rule from
ABCG2's "roughly double the dose".

### Fluvastatin cleared at the usual rate

Fluvastatin leaves the body mostly through one enzyme, CYP2C9, and your two copies of that gene
together are expected to clear it at the usual rate. For fluvastatin the 2022 CPIC guideline's
advice is the starting dose the prescriber would choose anyway, adjusted as the condition being
treated requires, and it calls that advice strong. How much of the drug ends up in your blood also
depends on things this result does not read — your kidneys and liver, and other medicines you take —
so the guideline asks a prescriber to weigh those before starting any statin. This result applies
only to fluvastatin: CYP2C9 does not change how the body handles simvastatin, atorvastatin,
rosuvastatin, pravastatin, pitavastatin or lovastatin. Any change to what you take is your
prescriber's to make.

### Fluvastatin cleared more slowly than usual

Fluvastatin leaves the body mostly through one enzyme, CYP2C9, and your two copies of that gene
together are expected to clear it more slowly than usual. More of the drug stays in the blood, which
the guideline says may mean a higher chance of muscle aches and weakness. For adults, CPIC sets an
upper limit on the starting dose of fluvastatin for this result; your prescriber can consider
another statin, or an additional medicine alongside, if more treatment is needed. It calls this
advice moderate rather than strong. This result applies only to fluvastatin. Worth raising with
whoever prescribes it, and nothing here is a reason to change or stop a medicine on your own.

### Fluvastatin cleared much more slowly

Fluvastatin leaves the body mostly through one enzyme, CYP2C9, and your two copies of that gene
together are expected to clear it much more slowly than usual. Considerably more of the drug stays
in the blood, which the guideline says may mean a higher chance of muscle aches and weakness. For
adults with this result, CPIC sets a stricter starting dose limit than for intermediate
metabolizers; your prescriber can consider another statin, or an additional medicine alongside, if more
treatment is needed. It calls this advice moderate. If your SLCO1B1 result also shows reduced
function, the guideline's answer changes to a different medicine rather than a smaller dose of this
one, so the two results are read together by whoever prescribes. This result applies only to
fluvastatin. Worth raising with whoever prescribes it, and nothing here is a reason to change or
stop a medicine on your own.

### Fluvastatin clearance cannot be predicted

We cannot predict how your body clears fluvastatin from this result. The two versions you carry do
not come out to a predicted activity the guideline can use — for example because one of them has no
agreed effect on the enzyme. This is not the same as a normal result and it is not a sign that
anything is wrong; it means this particular question has no answer from your data. For fluvastatin
the guideline makes no recommendation for a result like this, and none is printed here. This result
applies only to fluvastatin. Anything you take is between you and your prescriber.

## What an unknown result says, and why it is not drug_response's wording

drug_response reads a panel that calls five versions of CYP2C19, so every row there carries a flag
saying the test reads some sites of the gene and can never report it unchanged. **That wording does
not fit here**, and neither does treating every unknown as missing data. This module matches a
reader's file against the full list of versions CPIC publishes, and a result can fail to come out
for four different reasons:

1. your file does not give a reliable result at every position needed;
2. the places that were read are consistent with more than one pair of versions;
3. the pair is read, but it is not one the guideline lists;
4. the pair is read and listed, but one of its versions has no agreed effect on the enzyme.

The reader's line is the same in all four and then says which it was:

> We cannot predict how your body clears fluvastatin from this result.

Then one of: *your file does not give a reliable result at every position needed*; *what was read
fits more than one pair, so no single one can be named*; *the pair read is not one the guideline
lists*; *one of the two versions has no agreed effect on the enzyme*.

**A missing entry proves nothing on its own.** It is not evidence that the place matched the common
version, and it is not evidence that the place went unsequenced either: both readings are
inferences, and the row makes neither. A place is reported as read only where the file gives a
reliable result there, and the sites a result was inferred from are kept distinct from the sites
actually observed. Only the markers the file supports are shown, no drug advice is printed on a pair
that was not established, and a full catalogue is not the same as a complete answer — the same rule
as drug_response's first acceptance control.

## Four things no row may say

**A number of milligrams.** The guideline's recommendation for both reduced results is a ceiling on
the starting dose, and a ceiling is a prescriber's instrument. A reader told a number will measure
their own tablets against it. The rows name the limit as a limit and leave the figures in the corpus
note (q8, q13, q14).

**That the dose will be lowered.** A ceiling is not a reduction: if the dose a prescriber would have
chosen already sits under the limit, nothing about the prescription changes. The rows say CPIC sets
an upper limit, never that the dose goes down.

**Anything about another statin.** CYP2C9 affects fluvastatin and leaves the other six alone (q7),
and every row says so outright rather than leaving a reader on simvastatin to assume.

**Your gene is normal, or your blood level will be normal.** A usual-rate result is about the
versions that were read, and how much drug reaches the blood also depends on kidney and liver
function and on other medicines — which the guideline asks a prescriber to weigh and this result
does not read.

## Combined advice, deliberately left out of this pass

The guideline publishes combined tables for SLCO1B1 with CYP2C9, and says in the same breath that
little is known about adjusting initial doses on combined genotype and that those tables are
extrapolated from the single-gene evidence rather than evidenced in their own right (q10). A row
built on them would read as firmer than the guideline itself. One case is concrete, and rather than
wait for a combined row it is named inside the poor-metabolizer conclusion above: a poor CYP2C9
result together with decreased or poor SLCO1B1 function, where the guideline recommends a different
drug outright rather than a lower dose, because no fluvastatin form below the lower limit exists
(q11). That keeps the two genes' cards from advising a reader in opposite directions while the
combined rows wait.

**A joint example to check before any build**, since this is where two cards can contradict each
other: a reader who is CYP2C9 poor *and* SLCO1B1 decreased function should read, on the fluvastatin
card, that the answer is a different medicine — not a smaller dose of fluvastatin on one card and a
caution about statin muscle symptoms on the other with no link between them.

## What the first draft got wrong

Recorded because each mistake is one a later curator could repeat.

- **It counted copies instead of reading the pair.** "One of your two copies works less well" is
  wrong for `*2/*2`, which is intermediate with neither copy common, and "one does not work at all"
  is true of `*1/*3`, which is also intermediate rather than poor.
- **It called a ceiling a lower dose.** CPIC caps the starting dose; it does not instruct anyone to
  reduce a dose that is already under the cap.
- **It had no indeterminate result**, though `*1/*7` produces one.
- **It treated every unknown as missing data**, where three of the four reasons have nothing to do
  with coverage; and then, correcting that, it still read a missing entry as proof that a place went
  unread, which is an inference too.
- **It promised usual blood levels** on a usual-rate result, with no mention of the kidney, liver
  and drug-interaction factors the guideline asks a prescriber to weigh.
