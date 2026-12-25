# Which curated score belongs to which module section

Written 2026-12-25 by the curator, after Anton asked why most modules carry no score (654834268). It is a
starting list, not a decision: every line still needs the one thing D39 requires, a published figure saying how
well the score performs, printed beside any rank a reader sees.

## What is in the modules today

| Module | Scores | State |
|---|---|---|
| big_five_personality_snps | 11 | all `research_only` |
| bodybuilding | 9 | all `research_only` |
| coronary | 3 | all `research_only` |
| cognitive_intelligence | 0 | three removed 2026-12-24 under D39 |
| the other eleven | 0 | never matched to the catalog |

## What the catalog holds for traits we already report

Each line is a trait file in `just-prs/curation/traits/`, its anchor score and its curation state there. The
module column is this seat's reading of which section it belongs to.

| Module section | Catalog trait | Anchor | Catalog state | Scores in file |
|---|---|---|---|---|
| sleep: insomnia | insomnia | PGS003859 | resolved | 20 |
| sleep: body clock | chronotype | PGS001001 | resolved | 14 |
| lipid: good cholesterol | hdl-cholesterol | PGS004635 | resolved | 92 |
| lipid: bad cholesterol | ldl-cholesterol | PGS002782 | needs review | 127 |
| lipid: lipoprotein(a) | lipoprotein-a | PGS000667 | resolved | 14 |
| lipid and coronary: heart disease | coronary-artery-disease | PGS000018 | resolved | 104 |
| skin: melanoma | melanoma | PGS000079 | resolved | 79 |
| skin: hair colour | hair-color | PGS001098 | needs review | 20 |
| skin: tanning | skin-tanning | PGS001535 | resolved | 22 |
| bones: bone density | bone-mineral-density | PGS002315 | needs review | 45 |
| bones: bone density | bone-ultrasound | PGS000657 | resolved | 38 |
| heart vessels: blood pressure | diastolic-blood-pressure | PGS004232 | resolved | 53 |
| heart vessels: blood pressure | systolic-blood-pressure | PGS004231 | needs review | 75 |
| heart vessels: high blood pressure | hypertension | PGS003028 | resolved | 74 |
| brain ageing: dementia | alzheimers-disease | PGS002289 | resolved | 68 |
| brain ageing: stroke | stroke | PGS004322 | resolved | 36 |
| gut: gallstones | cholelithiasis | PGS000707 | resolved | 9 |
| gut: liver | liver | PGS004621 | resolved | 82 |
| gut: urate and gout | gout | PGS004871 | resolved | 35 |
| metabolism and kidneys | kidney-function | PGS002810 | needs review | 172 |
| metabolism and kidneys | type-2-diabetes | PGS004602 | needs review | 219 |
| immune and inflammation | asthma | PGS004877 | needs review | 68 |
| immune and inflammation | allergic-disease | PGS000810 | resolved | 20 |
| cancer risk | breast-cancer, prostate-cancer, colorectal-cancer, lung-cancer, cervical-carcinoma | several | resolved | 179, 95, 76, 36, 6 |
| bodybuilding | body-height, body-mass-index | PGS001229, PGS000320 | needs review | 111, 156 |

**Four traits we report have no trait file there**: epilepsy, migraine, osteoarthritis and venous thromboembolism.
That is a scouting ask for just-prs rather than a gap in our modules.

## What has to be settled before any of these ships

1. **D39's figure.** A rank goes to a reader only where the score's own source states how well it performs and
   the report prints that beside the rank. just-prs grades a score high, moderate, low or very low from coverage
   and from the area under the curve; that grade is about how well the score separates people, which is the
   figure to print, and it is not the same thing as the share of differences a trait's heritability explains.
   Whoever adds a score reads its published figure and records it.
2. **Where the file lives.** `spec/pgs.csv` is the module seat's file; which score belongs to which section is
   this seat's reading; the report that prints it is just-dna-lite's.
3. **No child is ranked on a cognitive trait**, whatever the grade, which is why `intelligence` is on no line
   above even though the catalog holds seven scores for it.

## Lipid metabolism, the final list (curator, 2026-12-25, RM53)

One score per section, chosen from `drafts/PRS_READY.csv`, which grades the whole catalogue. Where I did not
take the top-ranked score, the reason is below it.

| Section | Score | What its source publishes | Variants | Reads as |
|---|---|---|---|---|
| Good cholesterol | PGS002958 | a coefficient of 4.68 | 1,113,830 | a higher score means more good cholesterol |
| Bad cholesterol | PGS003037 | a coefficient of 7.9 | 8,918,470 | a higher score means more bad cholesterol |
| Blood fats | PGS003147 | a coefficient of 20.8 | 8,924,773 | a higher score means more blood fat |

**Why not the top-ranked bad-cholesterol score.** The first two, PGS000115 and PGS000340, are graded High and read
223 and 28 variants. A score built from a couple of dozen spots is a handful of findings wearing a score's name,
and this module already reports those spots as rows; a reader would meet the same evidence twice, once as rows
they can open and once as a rank they cannot. PGS003037 is the first with a genome's worth of variants behind it.

**Why not the top-ranked blood-fats score.** PGS003144 is still `in_review` in the catalogue. PGS003147 is
resolved, has twelve times the variants, and publishes a slightly larger coefficient.

**Three sections get no score, each for its own reason.** Lipoprotein(a) has none graded in the ready list at
all. The rare-changes section reports single strong variants, which a genome-wide rank does not describe. The
further-spots section is not a trait, it is the module's own grouping of leftover spots, so no score names it.

**What the module must print beside each rank**: the sentence in the table's last column. A coefficient of 4.68
means nothing to a reader; "a higher score means more good cholesterol" is the same fact in words, and it is in
the catalogue's own file rather than invented here.

## The other modules, one score per section (curator, 2026-12-25, RM53)

The rule I applied, the same every time: the highest-ranked score whose phenotype is the section's own trait,
which the catalogue calls resolved, and which is built from enough variants to be a score rather than a handful
of spots the module already reports as rows. Where no score meets all three, the section takes none and the
reason is here.

| Module and section | Score | Published figure | Variants |
|---|---|---|---|
| coronary: heart disease | PGS001780 | an area under the curve of 0.79, odds ratio 1.72 | 1,090,048 |
| heart vessels: top blood pressure number | PGS005120 | 5.2 mmHg per step | 944,279 |
| heart vessels: bottom blood pressure number | PGS005351 | 3.3 mmHg per step | 1,024,311 |
| brain ageing: stroke | PGS002725 | an area under the curve of 0.77, odds ratio 1.18 | 6,010,730 |
| brain ageing: dementia | PGS004034 | an area under the curve of 0.62, odds ratio 1.53 | 1,046,908 |
| skin: hair colour | PGS001092 | an area under the curve of 0.88 for black hair | 1,649 |
| skin: red hair | PGS001098 | an area under the curve of 0.96 | 1,621 |
| skin: tanning | PGS001247 | an area under the curve of 0.74 for never tanning | 3,159 |
| skin: melanoma | PGS003382 | an area under the curve of 0.68 | 672 |
| eyes and ears: glaucoma | PGS001322 | an area under the curve of 0.70 | 655 |
| gut: alcohol-related cirrhosis | PGS000704 | no figure published | 183,271 |
| gut: gallstones | PGS001174 | an area under the curve of 0.67 | 970 |
| bodybuilding: limb muscle | PGS005315 | no figure published | 630 |

**Where the top-ranked score was not taken, and why.**

- **Dementia.** The first nine are graded High and read between 15 and 26 variants. An area under the curve of
  0.89 from 26 spots is mostly one gene, APOE, which this module deliberately does not report and another module
  reads properly; the lead's warning that such a figure may include age and sex applies to exactly these. The
  first genome-wide score is tenth, and its honest figure is 0.62.
- **Hair colour.** The top score is red hair, which is this module's own separate section, so it goes there and
  the hair colour section takes the black-hair score below it. That is the check the lead asked for: a score's
  phenotype must be the section's own trait, not a neighbour's.
- **Alcohol-related cirrhosis.** The top score is cirrhosis of all causes; the section is cirrhosis from alcohol,
  which is the score below it.

**Sections that take none, each for its own reason.**

- **Bones, every section.** Every score in its list is for osteoporosis, a diagnosis of thin bone, while the
  module reports broken bones, osteoarthritis, back pain and the rest. The two highest read 1,270 and 316
  variants. Osteoporosis deserves a section of its own with rows, which is the work already agreed for later.
- **Insomnia.** Its best scores separate people barely better than chance, an area under the curve of 0.52. A
  rank from that is not wrong, it is empty, and printing it beside a figure a reader cannot weigh is worse than
  leaving the section without one.
- **Eczema.** Every score there is hay fever, allergic rhinitis or eczema taken together, which is not the
  module's trait.
- **Blood bilirubin.** The score reads five variants, and the module already reports that gene as a row.
- **Fatty liver.** The best score reads 92 variants and separates people at 0.58, barely above chance.

**Four of these have small scores behind them** — melanoma, glaucoma, gallstones, limb muscle, and both hair
sections. They are kept because their phenotype is right and their figures are real, but the module should say
how many variants each reads, so that a reader meeting a rank knows whether it rests on a genome or on a
handful of spots.
