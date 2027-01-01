# The colour model on the held-out people, read once on 2026-12-27

**What it says, in short.** We did not beat the published model, and could not tell the two apart: the difference in mean
AUC is +0.001 for eyes and +0.014 for hair, and both intervals hold zero. The model chosen from the training folds was
the published model's own places refitted to our labels, so no added place, score or neighbourhood was shown to help.
Refitting did buy two things that are not the claim: probabilities that fit better for hair, and more people classed as
they class themselves (eyes 0.670 against 0.590, hair 0.691 against 0.574), which partly reflects classes drawn our way.

**What could not be checked, so each trait's result reads "unknown" and not "passes".** The leakage check removes held-out
people related to a training person. The kinship step put 475 of the 497 eye people and 261 of the 272 hair people in
that band, which is shared ancestry and few shared places and not family, as the protocol said beforehand it would be.
Too few people were left to compute anything. The held-out people were read once, so this is not repaired by a rerun on
them. Nothing is measured outside the European group: every other group has under 30 held-out people.

Written by `scripts/colour_model/evaluate.py` at commit f5c9ab90c3c59e0381a2533ab75b6448d02f23dc. Every interval is the 95 % percentile interval of 10,000 draws of whole families.

## Eyes

Chosen: candidate 1, 5 inputs, setting 1.2915496650148828. Held-out people: 497 ({'blue': 146, 'intermediate': 196, 'brown': 155}).

**Unknown; against the published model: we could not tell which is better; measured among EUR, and untested among AFR (10 people), AMR (14 people), EAS (11 people), SAS (6 people).**

- unknown: leakage could not be checked: a class has under 5 people

### Everyone held out

497 people, {'blue': 146, 'intermediate': 196, 'brown': 155}; 0 draws were drawn again.

| Model | Mean AUC (higher is better) | Interval | Weighted by class size |
|---|---|---|---|
| chosen | 0.842 | 0.816 to 0.867 | 0.829 |
| refitted | 0.842 | 0.816 to 0.867 | 0.829 |
| published | 0.840 | 0.816 to 0.864 | 0.826 |

| Difference in mean AUC | Value | Interval | Reading |
|---|---|---|---|
| chosen minus published | +0.001 | -0.011 to +0.013 | could not tell |
| chosen minus refitted | +0.000 | +0.000 to +0.000 | could not tell |

| Model | Class | AUC | Interval | Calibration slope (1 is right) | Its interval |
|---|---|---|---|---|---|
| chosen | blue | 0.905 | 0.880 to 0.929 | 1.27 | 1.03 to 1.70 |
| chosen | intermediate | 0.703 | 0.654 to 0.750 | 0.63 | 0.41 to 0.94 |
| chosen | brown | 0.917 | 0.892 to 0.939 | 0.80 | 0.66 to 0.99 |
| refitted | blue | 0.905 | 0.880 to 0.929 | 1.27 | 1.03 to 1.70 |
| refitted | intermediate | 0.703 | 0.654 to 0.750 | 0.63 | 0.41 to 0.94 |
| refitted | brown | 0.917 | 0.892 to 0.939 | 0.80 | 0.66 to 0.99 |
| published | blue | 0.913 | 0.888 to 0.936 | 1.27 | 0.98 to 1.87 |
| published | intermediate | 0.686 | 0.639 to 0.732 | 0.67 | 0.46 to 0.91 |
| published | brown | 0.922 | 0.898 to 0.944 | 0.76 | 0.64 to 0.94 |

| Model | Accuracy, no floor | Share of the commonest training class | Called at 0.7 | Right among the called |
|---|---|---|---|---|
| chosen | 0.670 | 0.394 | 0.304 | 0.808 |
| refitted | 0.670 | 0.394 | 0.304 | 0.808 |
| published | 0.590 | 0.394 | 0.843 | 0.647 |

The published model's classes were drawn differently, so its accuracy is given and is not the claim.

**chosen**: accuracy above the commonest class's share +0.276 (+0.203 to +0.349). Rows are what people said, columns what the model called:

| Said | called blue | called intermediate | called brown |
|---|---|---|---|
| blue | 129 | 16 | 1 |
| intermediate | 64 | 71 | 61 |
| brown | 0 | 22 | 133 |

| Class | Intercept | Stated and seen, in five equal bins from least to most sure |
|---|---|---|
| blue | -0.19 | 0.00 stated, 0.00 seen; 0.03 stated, 0.01 seen; 0.22 stated, 0.14 seen; 0.59 stated, 0.58 seen; 0.72 stated, 0.75 seen |
| intermediate | 0.00 | 0.08 stated, 0.19 seen; 0.29 stated, 0.27 seen; 0.38 stated, 0.39 seen; 0.44 stated, 0.44 seen; 0.61 stated, 0.68 seen |
| brown | -0.24 | 0.01 stated, 0.00 seen; 0.02 stated, 0.00 seen; 0.18 stated, 0.19 seen; 0.54 stated, 0.58 seen; 0.90 stated, 0.80 seen |

**refitted**: accuracy above the commonest class's share +0.276 (+0.203 to +0.349). Rows are what people said, columns what the model called:

| Said | called blue | called intermediate | called brown |
|---|---|---|---|
| blue | 129 | 16 | 1 |
| intermediate | 64 | 71 | 61 |
| brown | 0 | 22 | 133 |

| Class | Intercept | Stated and seen, in five equal bins from least to most sure |
|---|---|---|
| blue | -0.19 | 0.00 stated, 0.00 seen; 0.03 stated, 0.01 seen; 0.22 stated, 0.14 seen; 0.59 stated, 0.58 seen; 0.72 stated, 0.75 seen |
| intermediate | 0.00 | 0.08 stated, 0.19 seen; 0.29 stated, 0.27 seen; 0.38 stated, 0.39 seen; 0.44 stated, 0.44 seen; 0.61 stated, 0.68 seen |
| brown | -0.24 | 0.01 stated, 0.00 seen; 0.02 stated, 0.00 seen; 0.18 stated, 0.19 seen; 0.54 stated, 0.58 seen; 0.90 stated, 0.80 seen |

**published**: accuracy above the commonest class's share +0.195 (+0.110 to +0.281). Rows are what people said, columns what the model called:

| Said | called blue | called intermediate | called brown |
|---|---|---|---|
| blue | 144 | 0 | 2 |
| intermediate | 109 | 0 | 87 |
| brown | 6 | 0 | 149 |

| Class | Intercept | Stated and seen, in five equal bins from least to most sure |
|---|---|---|
| blue | -2.77 | 0.01 stated, 0.00 seen; 0.11 stated, 0.01 seen; 0.56 stated, 0.13 seen; 0.91 stated, 0.56 seen; 0.95 stated, 0.78 seen |
| intermediate | 1.32 | 0.02 stated, 0.19 seen; 0.04 stated, 0.25 seen; 0.06 stated, 0.44 seen; 0.11 stated, 0.52 seen; 0.21 stated, 0.58 seen |
| brown | -0.88 | 0.01 stated, 0.00 seen; 0.03 stated, 0.00 seen; 0.29 stated, 0.16 seen; 0.74 stated, 0.60 seen; 0.96 stated, 0.81 seen |

### Only people with all six eye places read in the person's own files

383 people, {'blue': 113, 'intermediate': 162, 'brown': 108}; 0 draws were drawn again.

| Model | Mean AUC (higher is better) | Interval | Weighted by class size |
|---|---|---|---|
| chosen | 0.852 | 0.824 to 0.878 | 0.835 |
| refitted | 0.852 | 0.824 to 0.878 | 0.835 |
| published | 0.851 | 0.825 to 0.876 | 0.832 |

| Difference in mean AUC | Value | Interval | Reading |
|---|---|---|---|
| chosen minus published | +0.001 | -0.013 to +0.015 | could not tell |
| chosen minus refitted | +0.000 | +0.000 to +0.000 | could not tell |

### Without the 475 people related to a training person

Unknown: a class has under 5 people. People: 22.

Equal coverage: {"people_called": 419, "share_called": 0.8430583501006036, "our_floor_there": 0.5310749151865898, "our_accuracy_among_called": 0.6968973747016707, "published_accuracy_among_called": 0.6467780429594272}

The floor a report would use for ours: 0.71.

Ancestry: {"AFR": {"people": 10, "untested": "under 30 held-out people"}, "AMR": {"people": 14, "untested": "under 30 held-out people"}, "EAS": {"people": 11, "untested": "under 30 held-out people"}, "EUR": {"people": 456, "chosen": {"accuracy": 0.6491228070175439, "called_share_at_0.7": 0.2543859649122807, "auc": {"blue": 0.8930844012372956, "intermediate": 0.6782097774607138, "brown": 0.9076230418157148}}, "published": {"accuracy": 0.5679824561403509, "called_share_at_0.7": 0.831140350877193, "auc": {"blue": 0.9019553689792311, "intermediate": 0.6658046489507163, "brown": 0.9139509066239052}}}, "SAS": {"people": 6, "untested": "under 30 held-out people"}}

Published places among the held-out people: {"rs12203592": {"read": 457, "filled_in": 0, "given_the_mean": 40}, "rs12896399": {"read": 421, "filled_in": 76, "given_the_mean": 0}, "rs12913832": {"read": 457, "filled_in": 40, "given_the_mean": 0}, "rs1393350": {"read": 458, "filled_in": 39, "given_the_mean": 0}, "rs16891982": {"read": 384, "filled_in": 113, "given_the_mean": 0}, "rs1800407": {"read": 494, "filled_in": 3, "given_the_mean": 0}}; not in the table at all, counted as no copies: none.

## Hair

Chosen: candidate 1, 16 inputs, setting 0.059948425031894084. Held-out people: 272 ({'blond': 47, 'brown': 177, 'red': 26, 'black': 22}).

**Unknown; against the published model: we could not tell which is better; measured among EUR, and untested among AFR (7 people), AMR (3 people), EAS (9 people), SAS (5 people).**

- unknown: leakage could not be checked: a class has under 5 people

### Everyone held out

272 people, {'blond': 47, 'brown': 177, 'red': 26, 'black': 22}; 0 draws were drawn again.

| Model | Mean AUC (higher is better) | Interval | Weighted by class size |
|---|---|---|---|
| chosen | 0.794 | 0.741 to 0.843 | 0.740 |
| refitted | 0.794 | 0.741 to 0.843 | 0.740 |
| published | 0.780 | 0.729 to 0.829 | 0.716 |

| Difference in mean AUC | Value | Interval | Reading |
|---|---|---|---|
| chosen minus published | +0.014 | -0.023 to +0.051 | could not tell |
| chosen minus refitted | +0.000 | +0.000 to +0.000 | could not tell |

| Model | Class | AUC | Interval | Calibration slope (1 is right) | Its interval |
|---|---|---|---|---|---|
| chosen | blond | 0.772 | 0.699 to 0.838 | 1.07 | 0.71 to 1.59 |
| chosen | brown | 0.703 | 0.632 to 0.772 | 1.00 | 0.66 to 1.43 |
| chosen | red | 0.776 | 0.654 to 0.885 | 1.06 | 0.68 to 1.61 |
| chosen | black | 0.924 | 0.858 to 0.977 | 1.46 | 1.13 to 2.09 |
| refitted | blond | 0.772 | 0.699 to 0.838 | 1.07 | 0.71 to 1.59 |
| refitted | brown | 0.703 | 0.632 to 0.772 | 1.00 | 0.66 to 1.43 |
| refitted | red | 0.776 | 0.654 to 0.885 | 1.06 | 0.68 to 1.61 |
| refitted | black | 0.924 | 0.858 to 0.977 | 1.46 | 1.13 to 2.09 |
| published | blond | 0.726 | 0.653 to 0.794 | 0.64 | 0.40 to 0.97 |
| published | brown | 0.676 | 0.602 to 0.748 | 0.66 | 0.39 to 1.00 |
| published | red | 0.800 | 0.695 to 0.894 | 0.56 | 0.37 to 0.83 |
| published | black | 0.918 | 0.825 to 0.983 | 1.17 | 0.83 to 1.89 |

| Model | Accuracy, no floor | Share of the commonest training class | Called at 0.7 | Right among the called |
|---|---|---|---|---|
| chosen | 0.691 | 0.651 | 0.621 | 0.775 |
| refitted | 0.691 | 0.651 | 0.621 | 0.775 |
| published | 0.574 | 0.651 | 0.257 | 0.586 |

The published model's classes were drawn differently, so its accuracy is given and is not the claim.

**chosen**: accuracy above the commonest class's share +0.040 (+0.011 to +0.074). Rows are what people said, columns what the model called:

| Said | called blond | called brown | called red | called black |
|---|---|---|---|---|
| blond | 0 | 46 | 1 | 0 |
| brown | 1 | 173 | 1 | 2 |
| red | 1 | 20 | 5 | 0 |
| black | 0 | 12 | 0 | 10 |

| Class | Intercept | Stated and seen, in five equal bins from least to most sure |
|---|---|---|
| blond | 0.53 | 0.01 stated, 0.02 seen; 0.06 stated, 0.09 seen; 0.10 stated, 0.09 seen; 0.17 stated, 0.26 seen; 0.29 stated, 0.41 seen |
| brown | -0.30 | 0.45 stated, 0.29 seen; 0.65 stated, 0.64 seen; 0.75 stated, 0.72 seen; 0.82 stated, 0.87 seen; 0.88 stated, 0.74 seen |
| red | 0.08 | 0.02 stated, 0.04 seen; 0.04 stated, 0.05 seen; 0.05 stated, 0.06 seen; 0.09 stated, 0.06 seen; 0.30 stated, 0.28 seen |
| black | 1.14 | 0.01 stated, 0.00 seen; 0.02 stated, 0.00 seen; 0.03 stated, 0.04 seen; 0.04 stated, 0.04 seen; 0.25 stated, 0.33 seen |

**refitted**: accuracy above the commonest class's share +0.040 (+0.011 to +0.074). Rows are what people said, columns what the model called:

| Said | called blond | called brown | called red | called black |
|---|---|---|---|---|
| blond | 0 | 46 | 1 | 0 |
| brown | 1 | 173 | 1 | 2 |
| red | 1 | 20 | 5 | 0 |
| black | 0 | 12 | 0 | 10 |

| Class | Intercept | Stated and seen, in five equal bins from least to most sure |
|---|---|---|
| blond | 0.53 | 0.01 stated, 0.02 seen; 0.06 stated, 0.09 seen; 0.10 stated, 0.09 seen; 0.17 stated, 0.26 seen; 0.29 stated, 0.41 seen |
| brown | -0.30 | 0.45 stated, 0.29 seen; 0.65 stated, 0.64 seen; 0.75 stated, 0.72 seen; 0.82 stated, 0.87 seen; 0.88 stated, 0.74 seen |
| red | 0.08 | 0.02 stated, 0.04 seen; 0.04 stated, 0.05 seen; 0.05 stated, 0.06 seen; 0.09 stated, 0.06 seen; 0.30 stated, 0.28 seen |
| black | 1.14 | 0.01 stated, 0.00 seen; 0.02 stated, 0.00 seen; 0.03 stated, 0.04 seen; 0.04 stated, 0.04 seen; 0.25 stated, 0.33 seen |

**published**: accuracy above the commonest class's share -0.077 (-0.158 to +0.007). Rows are what people said, columns what the model called:

| Said | called blond | called brown | called red | called black |
|---|---|---|---|---|
| blond | 31 | 15 | 1 | 0 |
| brown | 60 | 101 | 5 | 11 |
| red | 6 | 11 | 9 | 0 |
| black | 1 | 6 | 0 | 15 |

| Class | Intercept | Stated and seen, in five equal bins from least to most sure |
|---|---|---|
| blond | -1.24 | 0.04 stated, 0.02 seen; 0.18 stated, 0.07 seen; 0.35 stated, 0.17 seen; 0.50 stated, 0.30 seen; 0.71 stated, 0.31 seen |
| brown | 0.97 | 0.13 stated, 0.33 seen; 0.29 stated, 0.64 seen; 0.43 stated, 0.76 seen; 0.54 stated, 0.81 seen; 0.70 stated, 0.72 seen |
| red | -0.46 | 0.00 stated, 0.00 seen; 0.00 stated, 0.07 seen; 0.01 stated, 0.02 seen; 0.04 stated, 0.09 seen; 0.34 stated, 0.30 seen |
| black | -1.05 | 0.01 stated, 0.02 seen; 0.03 stated, 0.00 seen; 0.07 stated, 0.02 seen; 0.14 stated, 0.02 seen; 0.51 stated, 0.35 seen |

### Only people with rs1805007, rs1805008, rs12913832 and at least 18 of the 22 places read in the person's own files

189 people, {'blond': 32, 'brown': 127, 'red': 17, 'black': 13}; 35 draws were drawn again.

| Model | Mean AUC (higher is better) | Interval | Weighted by class size |
|---|---|---|---|
| chosen | 0.818 | 0.760 to 0.873 | 0.764 |
| refitted | 0.818 | 0.760 to 0.873 | 0.764 |
| published | 0.800 | 0.737 to 0.855 | 0.735 |

| Difference in mean AUC | Value | Interval | Reading |
|---|---|---|---|
| chosen minus published | +0.019 | -0.028 to +0.067 | could not tell |
| chosen minus refitted | +0.000 | +0.000 to +0.000 | could not tell |

### Without the 261 people related to a training person

Unknown: a class has under 5 people. People: 11.

Equal coverage: {"people_called": 70, "share_called": 0.25735294117647056, "our_floor_there": 0.8330097136422268, "our_accuracy_among_called": 0.7714285714285715, "published_accuracy_among_called": 0.5857142857142857}

The floor a report would use for ours: 0.66.

Ancestry: {"AFR": {"people": 7, "untested": "under 30 held-out people"}, "AMR": {"people": 3, "untested": "under 30 held-out people"}, "EAS": {"people": 9, "untested": "under 30 held-out people"}, "EUR": {"people": 248, "chosen": {"accuracy": 0.6895161290322581, "called_share_at_0.7": 0.6612903225806451, "auc": {"blond": 0.7466391447020218, "brown": 0.6785342261904762, "red": 0.7584892584892585, "black": "untested"}}, "published": {"accuracy": 0.5564516129032258, "called_share_at_0.7": 0.22580645161290322, "auc": {"blond": 0.6966232666454959, "brown": 0.6336309523809524, "red": 0.7822245322245323, "black": "untested"}}}, "SAS": {"people": 5, "untested": "under 30 held-out people"}}

Published places among the held-out people: {"rs1042602": {"read": 247, "filled_in": 25, "given_the_mean": 0}, "rs1110400": {"read": 269, "filled_in": 3, "given_the_mean": 0}, "rs11547464": {"read": 224, "filled_in": 0, "given_the_mean": 48}, "rs12203592": {"read": 246, "filled_in": 0, "given_the_mean": 26}, "rs12821256": {"read": 247, "filled_in": 25, "given_the_mean": 0}, "rs12913832": {"read": 247, "filled_in": 25, "given_the_mean": 0}, "rs16891982": {"read": 212, "filled_in": 60, "given_the_mean": 0}, "rs1800407": {"read": 269, "filled_in": 3, "given_the_mean": 0}, "rs1805005": {"read": 269, "filled_in": 3, "given_the_mean": 0}, "rs1805006": {"read": 235, "filled_in": 0, "given_the_mean": 37}, "rs1805007": {"read": 218, "filled_in": 54, "given_the_mean": 0}, "rs1805008": {"read": 270, "filled_in": 2, "given_the_mean": 0}, "rs1805009": {"read": 55, "filled_in": 0, "given_the_mean": 217}, "rs2228479": {"read": 269, "filled_in": 3, "given_the_mean": 0}, "rs2378249": {"read": 193, "filled_in": 79, "given_the_mean": 0}, "rs2402130": {"read": 239, "filled_in": 33, "given_the_mean": 0}, "rs28777": {"read": 239, "filled_in": 33, "given_the_mean": 0}, "rs4959270": {"read": 271, "filled_in": 1, "given_the_mean": 0}, "rs683": {"read": 270, "filled_in": 2, "given_the_mean": 0}, "rs885479": {"read": 254, "filled_in": 18, "given_the_mean": 0}}; not in the table at all, counted as no copies: ['rs201326893', 'rs312262906'].

## The refitted models as a table, written 2026-12-27

`modules/skin_looks/spec/model_terms.csv` (moved there on 2027-01-01) holds the two refitted models in the shape just-dna-format reads
as model terms: one line per place per colour class, per copy of a named letter, and one constant per class. Blue
eyes and blond hair are the classes the others stand against, so they carry no lines. `scripts/colour_model/terms.py`
writes it from the models kept by the choice, which were fitted on the training people only; no person is read to
write it, and the held-out people stay read once.

What a reader of the table should know:

- **Since 2027-01-01 it is in the module's `spec/`**, on Anton's word (https://github.com/longevity-genie/desk/issues/304), and version 0.5.0 on the test registry compiles it. What this point said until then: **It was not in the module's `spec/`, on purpose.** A build would compile it, and a version that returns a colour
  class is not published before the legal reading the roadmap names.
- **It has fewer places than the published model.** The eye model stands on four of the published six (five until 2027-01-01, see the last section), and the hair
  model on sixteen of the published twenty-two. The others were not typed or not filled in well enough in these
  people, and the script prints which.
- **A place is named by its rs number alone.** The fit's positions are the older genome build's, as openSNP's files
  are, and a module here states GRCh38; a position copied across would be a silent mislabel.
- **The letters are the forward strand's**, which at some places is the mirror of the letter the published table
  prints. The frequency beside a line is that letter's share in the training people.
- **A missing place took the training people's mean in the fit.** A reader of the table that treats a missing place
  another way gives other probabilities than the ones measured above.
- **The script checks its own table.** It runs the written lines against the fitted model on 2,000 drawn genotypes,
  one place in ten missing, and stops when a probability differs. A table and a fitted model that agree say the
  rewriting is right, and nothing about whether the model is.

## The eye model without rs1393350, 2027-01-01

**Why.** In version 0.5.0 four of the seven people of the cohort got no eye colour. Their files say nothing at rs1393350, which lies in a stretch
of chromosome 11 that short reads place poorly, and the format gives no probability when one place is missing.

**What was compared.** `scripts/colour_model/drop_place.py`, on the 995 training people and the 25 folds of the first choice; its rule was written
before its first run. No held-out person was read. The five-place line repeats the first fit's 0.6595.

| Model | Log loss (lower is better) | Above the five places | One standard error | As good by the rule |
|---|---|---|---|---|
| Five places, as in 0.5.0 | 0.6595 | | | |
| Four, without rs1393350 | 0.6628 | 0.0034 | 0.0040 | yes, narrowly |
| Four and rs72963135, its closest stand-in (r² 0.95) | 0.6591 | -0.0004 | 0.0012 | yes |

**Taken: the four places.** The stand-in costs nothing in fit, but none of the 995 files holds it (93 % hold rs1393350), and a file without it would get no answer.

**How often its single most likely colour is the one people said**, each person predicted by models that had not seen them (cross-validation):
blue 257 of 287, intermediate 124 of 376, brown 285 of 332, all 666 of 995 (67 %). The five places gave 43 % for intermediate and 78 % for blue, so the four
name "intermediate" less often. Families (to the second degree) were kept in one fold. By ancestry 911 of the 995 are European, 34 American, 19 African, 18 South Asian and 13 East Asian. **These are not held-out figures.** The held-out read above (497 people) was of the five-place model, and so
was the comparison with the published one; neither may be quoted for this model.

The hair model is unchanged, line for line. The fit is kept in the run folder `colour-model-eye-four-places`.
