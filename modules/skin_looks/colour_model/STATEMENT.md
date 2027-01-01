# What a reader is told wherever the eye and hair colour model appears

This is the text that goes with the model in `model_terms.csv`: in a report, a README or a paper. It is written for
a reader, and every figure in it is from `docs/COLOUR_RESULT.md`: for hair the one reading of the held-out people on
2026-12-27, for eyes the last section (2027-01-01), which read training people only. A version of the module that returns a colour carries all of it; none of it is dropped to save room.

## The statement

**What this is.** A guess at eye colour (blue, intermediate or brown) and hair colour (blond, brown, red or black)
from a few places in your DNA: four for eyes and sixteen for hair. The places are those of a published model. We
fitted them again on other people. For hair we could not tell our version from the published one. The eye model leaves out
one place of the published model, which many DNA files do not hold, and it was not compared with the published one.

**Who it was fitted on.** People who shared their DNA file and described themselves on openSNP, a public site that
has since closed. They wrote their colour in their own words, and we sorted those words into classes by a rule
written before any model was fitted. "Intermediate" means neither plainly blue nor plainly brown. For hair we took
the adult colour, and any answer naming red counts as red.

**Who it was tested on.** For hair, 272 people set aside and looked at once. For eyes, 995 people, each predicted by a model
that had not seen them; this is a weaker test than the one for hair. Nearly all of these people are of
European descent (911 of the 995, for eyes). Every other group had too few people, 34 at most, so for them the guess is as good as untested.

**How often it is right, by the colour people said they have.**

| Trait | Colour | People | The model said the same |
|---|---|---|---|
| Eyes | blue | 287 | 257 (90 %) |
| Eyes | intermediate | 376 | 124 (33 %) |
| Eyes | brown | 332 | 285 (86 %) |
| Hair | blond | 47 | 0 (0 %) |
| Hair | brown | 177 | 173 (98 %) |
| Hair | red | 26 | 5 (19 %) |
| Hair | black | 22 | 10 (45 %) |

Over all colours it agreed with 67 % of people for eyes and 69 % for hair. For hair that is little: 65 % of the
training people have brown hair, so calling everyone brown would do almost as well, and the model's single best
guess was never right for a blond person. The probabilities it gives say more than its single guess, so a
result shows each colour's probability and never the single guess alone.

**What we could not check.** For hair, we meant to repeat the test without people related to someone in the training group.
The method marked almost everyone as related, which reflects shared European ancestry and not family, and too few
people were left to compute anything. So we do not know whether the hair figures above are flattered by relatives. For eyes, close relatives were kept together, so nobody was predicted by a model fitted on a close relative. More distant relatives were not looked for.

**What is not claimed.** That the hair model is better than the published one: the difference was too small to tell either
way. Anything about how the eye model compares with the published one. That it works outside European descent. Anything about skin colour, for which no model was fitted.

## For anyone checking this text

- The hair counts are the rows of the table headed "chosen" in `docs/COLOUR_RESULT.md`, each divided by its row's sum; the eye counts are
  in its last section.
- "Could not tell" is the interval of the difference in mean AUC for hair, which holds zero.
- The labelling rule is `docs/COLOUR_LABELS.md`; the data and what else was read of it, `docs/COLOUR_VALIDATION.md`.
- The held-out people are not read again, so no figure here is refreshed by a rerun on them.
