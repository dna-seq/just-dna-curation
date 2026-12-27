# How RM38's colour model is judged, decided before it exists

Anton asked for a model that beats the published one on accuracy. A claim like that is only worth something if
the way it was measured was fixed before anyone saw a result, so this file is written now, with no model built
and no number computed. `docs/COLOUR_LABELS.md` fixed the labels the same way and for the same reason.

Everything here is a commitment. Changing any of it after seeing a result is allowed, and the change goes in
this file with the date, what was seen, and what moved — never silently.

## The split

**Held out before anything is fitted, and never looked at twice.** One third of the people, chosen once with a
written seed, set aside. The remaining two thirds carry model choice and whatever tuning happens, by
cross-validation within themselves. The held-out third is read once, at the end, and the number it gives is the
number we publish, whatever it is.

**Split by person, after duplicates are removed by genotype and not by account.** The same person can hold two
openSNP accounts, or upload two files from two testing companies. Two accounts of one person split across the
two halves would leak the answer and flatter us. So near-duplicate genotypes are found by identity-by-descent
and collapsed before the split, and close relatives are kept on the same side of it. **If that check cannot be
run, the split is still made and the limitation is published as unknown** — not quietly assumed away.

## What is measured

Never one headline number. For each of blue, intermediate and brown:

- the area under the ROC curve, one class against the rest, which is what the published systems report and the
  only figure that can sit beside theirs at all;
- plain accuracy, and the confusion matrix whole, so that a model which is excellent at brown and useless at
  the middle cannot hide behind an average;
- **calibration** — when the model says seventy per cent, how often is it right? A confident wrong answer is
  worse than an unsure one in a report a person reads about themselves, and no published pigmentation model we
  found reports this.

**And the share of people it refuses to call.** Their tool withholds a call below a probability of 0.7, which
is part of their model rather than a preference. We fix our own floor before fitting, publish accuracy both
with it and without it, and report what share of people fall below it. A model that is accurate only because
it declines to answer for half of everyone has not beaten anything.

## What it is compared against, honestly

**Their published accuracies were measured on their data, not ours.** Our intermediate class is broader than
theirs (`docs/COLOUR_LABELS.md`), our people are self-selected twice over, and our labels are what people typed
about themselves rather than a photograph. So setting our number beside their paper's number compares two
different quantities, and any table that does it says so in the table.

**Corrected 2026-12-23: the head-to-head needs no webtool and no decision from Anton.** The authors' published
eye and hair models, intercepts included, are carried in our own compiler repository from Walsh 2014's
supplementary tool. We run their model and ours over the same held-out people, in our own code. Nothing is sent
anywhere and nobody has to weigh sending it. The paragraph below is kept because it was the plan, and because the
question it raised was a real one that happened to dissolve.

**There was thought to be one true head-to-head, at a cost.** Their prediction tool is public and is meant
to be used. Running our held-out people through it and comparing its calls with ours, on the same people with
the same labels, is the only comparison where the two numbers mean the same thing. It reproduces nothing and
copies nothing: it uses the service for the purpose it exists for.

Two things must be true before we do it. The genotypes are public-domain data their donors published
themselves, which is why this is thinkable at all — but it is still per-person genetic data going to someone
else's server, so **Anton decides that, not us**, and it is asked before anything is sent. And the comparison
is reported whichever way it comes out, including the way where theirs is better.

## What is published with every number

- Which data it was trained on, and that the people are self-selected.
- The ancestry composition, with the fact that it is recorded for about one person in thirteen.
- The accuracy separately for any ancestry group large enough to carry one, and silence rather than a figure
  where it is not.
- The number of people in the held-out set, per class.

**A model that beats theirs on Europeans and is untested elsewhere says exactly that**, in those words, in the
report a reader sees. The published systems' weakness outside Europe is a limit of their training data, not a
law of nature, and we do not get to inherit the excuse while repeating the mistake.

## What would make us throw it away

Written down now so it cannot be argued around later:

- held-out accuracy no better than calling everyone the commonest class, for any class;
- calibration so poor that a stated probability carries no information;
- an accuracy that moves materially when the duplicate check is applied, which would mean the first figure was
  leakage;
- any label found to have come from a genotype rather than from a person.

In any of those cases the model is not shipped, and what we publish is the finding that it did not work.

## The choices left open above, fixed 2026-12-25 before any genotype was read for this model

The head counts of the classes were known (`docs/COLOUR_LABELS.md`), and so was the direction of eight single-variant
comparisons on tanning, freckling and hair colour that the scout ran over everyone (D43). Nothing else was.

**The people.** Everyone with an eye or a hair class and a genotype file that is not an exome file, which lists only the
places where a person differs from the reference. One person's files are read together; a place two files disagree on is
unread.

**Same person, and relatives.** Kinship is measured with KING-robust over the places most files share. Above 0.354 two
accounts are one person or identical twins: the one with more places read is kept, and where their classes disagree for a
trait neither is used for it. Above 0.0884 (second degree) people are put in one family, and a family is never split.

**The split.** One split serves both traits. Each family gets the SHA-256 of `rm38-2026-12-25:` followed by the lowest
account number in it; families are sorted by that value and taken into the held-out third until it holds a third of the
people. The list of held-out accounts is written once and stays outside git.

**Places a file does not hold** are filled in with Beagle 5.5 against the 1000 Genomes phase 3 panel, without any class
being shown to it. A place whose estimated accuracy (DR2) is under 0.3 in the training people is not offered to a model.

**The candidates**, all fitted on the training people only, as multinomial regressions unless said:

1. *Their places, refitted*: the published model's own variants (6 for eyes, 22 for hair), ridge.
2. *Known places*: those, and every lead of the eye, hair and red hair sections of `skin_looks`, ridge.
3. *Known places and published scores*: 2, and for each trait the scores others fitted in far larger studies: the UK
   Biobank hair colour scores PGS001092 to PGS001096 and PGS001098, and the sum of the eye leads weighted by their
   published effects (Simcoe 2021).
4. *Whole neighbourhoods*: every place on at least 1 % of the training people's chromosomes within 250,000 letters of a known place, elastic net.
5. *Trees*: gradient-boosted trees on the inputs of 3, which can hold one place masking another.

Penalties are chosen inside each training fold. **The choice** is the lowest log loss over five repeats of five-fold
cross-validation, families kept whole; the lowest-numbered candidate within one standard error of the best is taken. One model
for eyes and one for hair are chosen so. The other candidates are never run on the held-out people.

**The claim.** The figure is the mean over the classes of the one-against-the-rest AUC, ours minus the published model's, on
the held-out people. We say ours is better only where the 95 % interval of that difference, from 10,000 resamplings of
families, lies above zero; the opposite where it lies below; otherwise that we could not tell. The published model has no
input for a place we could not fill, and gets the place's training mean there; so the same comparison is also given on the
people whose own files hold all six eye places. Because its classes were drawn differently, its accuracy is
given too but is not the claim.

**The floor for making a call is 0.7**, theirs, for both models.

**Throwing it away, in numbers.** Not better than the commonest class: the accuracy is not above the commonest class's
share, or some class has an AUC whose 95 % interval reaches 0.5. Probabilities that carry nothing: the slope of outcomes
on the stated log-odds has a 95 % interval that reaches zero, for any class. Leakage: the mean AUC, computed again with
the people above 0.0442 kinship to anyone in the training set removed, falls by more than 0.02.

**Ancestry** is each person's nearest 1000 Genomes group on principal components. A group gets figures of its own only with
at least 20 held-out people in every class.

**A possible overlap that cannot be checked.** The eye leads and a part of the hair leads were found in studies that
included 23andMe customers, and most openSNP files are 23andMe's. A held-out person may have been one of hundreds of
thousands in such a study. The effect on our figures would be small and in our favour, and it is said beside them.

## Amended 2026-12-25 after a critic's read, still before anything was fitted

A fresh reader was given this file and asked to break it. It found ten faults, checked five of them by simulation on
made-up numbers, and all ten are taken. What had been seen by then: how many places each person's files hold, and nothing
else. Where this section and the one above disagree, this one holds.

**Inputs.** Copies of the alternative version, 0 to 2, read or filled in. Nothing else: no sex, age, chip or ancestry.

**Filled-in places.** Beagle's DR2 is per group of files that hold the same places, over everyone in the group; no class
enters it. A place is offered to a model only where DR2 is 0.8 or more in every group of at least 50 people. For a person
whose place is neither read nor so offered, both models get the training mean.

**The split is stratified.** Families are sorted by the hash and taken in turn within strata of hair class (a family's
rarest class; people with no hair class are a stratum), until each stratum holds a third of its people; the family that
crosses the line goes in.

**Grids, chosen inside each training fold by three-fold cross-validation on log loss.** Ridge and elastic net: the
penalty's inverse over ten values from 0.001 to 10, evenly spaced on a log scale; the elastic net's mix is 0.5. Trees:
depth 2 or 3, learning rate 0.05, and 50, 100, 200 or 400 rounds.

**The choice.** For each candidate the difference in log loss from the best is taken fold by fold over the same 25
folds. Its standard error is the standard deviation of those 25 differences times √(1/25 + 1/4), since folds overlap.
The lowest-numbered candidate whose mean difference is within one such error of zero is taken.

**One read.** One committed script, at a commit named in this file before it runs, reads the held-out people once for both
traits and writes every figure named here. No model fitted later may quote a figure from these people as held out.
Eyes and hair pass or fail separately; a failure on one class fails that trait's model.

**A second comparator.** Candidate 1, their places refitted to our labels, is always run on the held-out people beside the
chosen model and the published one. Two differences are given, each with its interval: chosen minus published, which is
the claim, and chosen minus candidate 1, which is what the added places bought beyond refitting. Where only the first
lies above zero, a reader is told "better on labels classed our way, by refitting; the added places were not shown to
help". The classes' definitions move AUC too, less than they move accuracy.

**Intervals.** All are percentile intervals from the same 10,000 resamplings of whole families, every model scored on each;
a resample with under five people in any class is drawn again, and the number redrawn is given. Said now: at these sizes
a true gain in mean AUC under about 0.03 for hair and 0.02 for eyes will most likely read "could not tell", which is a
result and not a failure. The mean weighted by class size is given beside the plain mean and is not the claim.

**Failing, replaced.**

- *Commonest class.* Accuracy is over everyone, with no floor, calling the likeliest class. The model fails where it is
  at or below the share, among the held-out people, of the training people's commonest class. The interval of the
  difference is given; one that reaches zero is said as "not shown to beat calling everyone brown" and is no failure.
- *A class nobody can tell.* A class's AUC interval has its lower end at or below 0.5.
- *Probabilities that mislead.* Outcomes are regressed on the stated log-odds, class by class. The model fails where a
  slope is estimated under 0.5 or over 2 and its interval leaves out 1. The slope, its interval, the intercept and a table
  of stated against seen in five equal bins are given for every class and each model.
- *Leakage* is checked, not thresholded: the number of held-out people above 0.0442 kinship to a training person is
  given, with the claim computed again without them. The model fails only where that changes the verdict.

**The floor.** Each model's called share and its accuracy among the called are given at 0.7. The comparison is made at
equal coverage: our floor is moved to where we call the share the published model calls at 0.7, with the curve of accuracy
against coverage drawn for both. The floor a report would use for ours is the lowest at which accuracy among the called
is 0.8 in the training folds.

**Missing published places, for hair too.** The hair comparison is also given on the people whose files hold rs1805007,
rs1805008, rs12913832 and at least 18 of the 22 places. How many of each published place were read, filled in or given
the mean is listed per trait.

**Ancestry.** A group gets an accuracy and a called share where it has 30 held-out people; a class's AUC within a group
needs 20 people in the class and 20 outside it. A group with no figure is said as "untested", with its count.

## Settled 2026-12-25 while the evaluation script was written, still before anything was fitted

Writing `scripts/colour_model/evaluate.py` met choices the sections above leave open. Each is fixed here. What had been
seen by then: the counts of places per person, the kinship counts, and two made-up tables. No model had been fitted on
real people and no held-out person had been read.

**Ancestry groups** are the panel's five continental groups. Principal components are computed on the panel's own 2,504
people, at places most of our files hold, one per 50,000 letters. A person is placed on the first ten components by least
squares over the places their own files hold, with nothing filled in, and takes the group whose centre is nearest.
Someone with under 5,000 of the places is unplaced. No class enters this step (`scripts/colour_model/ancestry.py`).

**Draws for a part of the people.** The comparison on the people whose files hold the published places, and the one
without related people, each draw their own 10,000 sets of whole families among those people, with the same rule for a
class of under five. A part in which a class has under five people gets no figure and says so.

**Calibration** is a logistic regression of each class's outcome on the stated log-odds, probabilities held between
0.000001 and 0.999999. A draw whose fit does not settle is left out of the interval and counted.

**The floor a report would use** is read from the chosen candidate's predictions for people outside each of the 25
training folds, pooled: the lowest floor, in steps of 0.01 from 0.34, at which 0.8 of the calls are right.

**Equal coverage** takes as many of our most confident calls as the published model makes at 0.7.

**Related people** for the leakage check are held-out people above 0.0442 kinship to any training person of either trait.
Said now: the kinship step found thousands of pairs in that band, far more than can be relatives, so this count will be
large and mostly shared ancestry; the claim computed without them is what the check reads.

**A published score's line with no position** is counted and unused. **The software** is fixed for the fits and the
read: NumPy 2.5.5, scikit-learn 1.10.0, SciPy 1.18.1.

## Amended 2026-12-25 after a critic's read of the evaluation script, still before anything was fitted

A fresh reader was given `scripts/colour_model/evaluate.py` and this file and asked to break the script. It found the
statistics right and nine faults around them, three by running the code on made-up tables. All are taken. Where this
section and an earlier one disagree, this one holds.

**Leakage, replaced.** Removing the related people also removes people, and on made-up numbers a true gain lost its
"better" in 7 of 60 trials when an unrelated third was removed. So the model fails this check only where the verdict
reverses, from better to worse or the other way. A verdict that widens to "could not tell" without them is said beside
the claim and is no failure.

**A check that could not run is unknown, never a pass.** A calibration slope that cannot be fitted, a leakage check with
no kinship file or with a class of under five people, or a missing ancestry file makes the trait's result "unknown".

**A published place no training person holds** has no training mean. A person who lacks it counts as having no copies of
its counted version, as for a place the table does not hold at all, and the place is listed so.

**People with no ancestry group** are counted and get no figure. The result's sentence names the groups it was measured
in and the groups left untested, with their counts.

**The floor a report would use** needs at least 30 calls at or above it.

**Trees** are grown for the number of rounds the grid names, with no early stopping.

**The eye score of weighted leads** leaves out a lead at a mirror-letter place, as the hair scores already do.

**One read, enforced.** Before any held-out outcome is read the script checks, for both traits, that the fitted models,
their inputs and the published model's places are in order, and stops there on any fault. Then it marks the read as
started. A run that stops after that mark is not repeated without a dated line here saying what stopped it and what
had been seen. The commit named below is the last one that changed `scripts/colour_model` or the leads table of
`skin_looks`; the fits record the table they were made on, and the read refuses another.

**The commit of the one read** is `f5c9ab90c`, which replaces `10ba839b3` on 2026-12-27, before the read: a build of the skin module
rewrote 34 lines of the leads table after the fits of candidates 2, 3 and 5 had read it. The 166 leads the models read
(their sections, counted letters, sizes and measures) are identical at both commits, compared line by line, so no fit is
repeated; no script changed. By then the choice was known (candidate 1 for eyes and for hair, from training folds only)
and no held-out person had been read. Before that it was `10ba839b3`, which replaces `b12f74be7` the same day: the second run of the build was
stopped after two hours with no table written, because it unpacked a whole array for every place; only its reading
changed, and the split came out identical to the first run's. Before that it was `b12f74be7`, named 2026-12-25 before any model was fitted on real people. It replaces
`9e36cb20f` the same day: the build stopped on its first real run, after writing the split and before any table, because
it looked for the filled-in people under another spelling of their numbers. The split is a hash and comes out the same;
the first list was moved aside and compared. A later change
to the scripts or the leads table before the read replaces this line, with its date and reason.
