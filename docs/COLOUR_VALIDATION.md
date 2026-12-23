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
