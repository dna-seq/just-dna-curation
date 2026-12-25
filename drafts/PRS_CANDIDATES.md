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
