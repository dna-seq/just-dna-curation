# What a reader is told wherever the eye and hair colour model appears

This is the text that goes with the model in `model_terms.csv`: in a report, a README or a paper. It is written for
a reader, and every figure in it is from `docs/COLOUR_RESULT.md`, the one reading of the held-out people on
2026-12-27. A version of the module that returns a colour carries all of it; none of it is dropped to save room.

## The statement

**What this is.** A guess at eye colour (blue, intermediate or brown) and hair colour (blond, brown, red or black)
from a few places in your DNA: five for eyes and sixteen for hair. The places are those of a published model. We
fitted them again on other people, and we could not tell our version from the published one.

**Who it was fitted on.** People who shared their DNA file and described themselves on openSNP, a public site that
has since closed. They wrote their colour in their own words, and we sorted those words into classes by a rule
written before any model was fitted. "Intermediate" means neither plainly blue nor plainly brown. For hair we took
the adult colour, and any answer naming red counts as red.

**Who it was tested on.** People set aside and looked at once: 497 for eyes and 272 for hair. Nearly all are of
European descent. Every other group had under 30 people, so for them nothing is measured and the guess is untested.

**How often it is right, by the colour people said they have.**

| Trait | Colour | People | The model said the same |
|---|---|---|---|
| Eyes | blue | 146 | 129 (88 %) |
| Eyes | intermediate | 196 | 71 (36 %) |
| Eyes | brown | 155 | 133 (86 %) |
| Hair | blond | 47 | 0 (0 %) |
| Hair | brown | 177 | 173 (98 %) |
| Hair | red | 26 | 5 (19 %) |
| Hair | black | 22 | 10 (45 %) |

Over all colours it agreed with 67 % of people for eyes and 69 % for hair. For hair that is little: 65 % of the
training people have brown hair, so calling everyone brown would do almost as well, and the model's single best
guess was never right for a blond person. The probabilities it gives say more than its single guess, so a
result shows each colour's probability and never the single guess alone.

**What we could not check.** We meant to repeat the test without people related to someone in the training group.
The method marked almost everyone as related, which reflects shared European ancestry and not family, and too few
people were left to compute anything. So we do not know whether the figures above are flattered by relatives.

**What is not claimed.** That this is better than the published model: the difference was too small to tell either
way. That it works outside European descent. Anything about skin colour, for which no model was fitted.

## For anyone checking this text

- The counts are the rows of the tables headed "chosen" in `docs/COLOUR_RESULT.md`, each divided by its row's sum.
- "Could not tell" is the interval of the difference in mean AUC, which holds zero for both traits.
- The labelling rule is `docs/COLOUR_LABELS.md`; the data and what else was read of it, `docs/COLOUR_VALIDATION.md`.
- The held-out people are not read again, so no figure here is refreshed by a rerun on them.
