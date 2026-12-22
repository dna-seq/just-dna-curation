# Every module, what is in it, and when

One entry per module folder in this repository, written for a reader who is not curating it. Dates are the first and
last commit touching that folder. "Rows" is the number of curated row files, each one variant or one allele pair read
from the papers by hand; a module's published variant count is usually larger, because a row replaces a line of the
list the module was built from and the rest of that list ships as it was.

Last written 2026-12-22. It is a snapshot, not a generated file: `modules/QUEUE.md` holds the live state, and the
board in `#just-dna-curation > module status` holds each module's reports.

A version here can sit one patch below what the catalog serves, and usually for an innocent reason: when the
registry recompiles a module to a new format, it raises the patch itself and tells nobody. The versions below were
read from the catalog on 2026-12-22, and our own changelog records only the publishes we made. Row counts were
counted in this repository the same day.

---

## In production

### coronary — 2.4.3
**Coronary artery disease: how likely your arteries are to narrow.** One trait, 342 variants, of which 44 are read
row by row and the rest come from the published list. Headlines give the odds per copy in plain words ("1.08× odds
per copy"), never an acronym. Created 2026-11-29, last changed 2026-12-20.

### big_five_personality_snps — 3.2.9
**The five personality traits** (openness, conscientiousness, extraversion, agreeableness, neuroticism), 1,568
variants in ten plainly named sections. The largest module here by curated rows. Created 2026-11-29, last changed
2026-12-20.

### sleep_rhythm_quirks — 1.0.9
**Sleep and daily rhythm:** napping, insomnia, restless legs, walking pace, keeping time to a beat, handedness,
reaction time — seven traits, 385 variants. Every section says what the trait is before any number. Created
2026-11-29, last changed 2026-12-20.

### skin_looks — 0.4.4
**Skin, hair and eye appearance:** skin colour (European and East Asian), tanning, hair colour, red hair, acne,
eczema, melanoma, eye colour — nine traits, 349 rows. Wrinkles were ruled out on 20 December: the one study that
could have carried them reports how old a face looks, not wrinkling. Created 2026-11-29, last changed 2026-12-20.

### eyes_ears — 0.3.1
**Eyes and ears.** Eyes: open-angle glaucoma, corneal thickness, keratoconus, Fuchs corneal dystrophy. Ears, added
20 December: otosclerosis (27 variants) and vertigo (6), each its own section with its own heritability figures.
643 rows. Corneal biomechanics is approved and being written. Created 2026-11-29, last changed 2026-12-20.

### gut_liver_teeth — 0.3.4
**Digestion, liver and teeth:** thirteen traits including gallstones, irritable bowel, inguinal hernia, plus blood
bilirubin and tooth development in children. Two lower-confidence sections are kept apart and out of the totals
rather than mixed in. 595 rows. Created 2026-11-29, last changed 2026-12-20.

### lipidmetabolism — 3.0.7
**Blood fats:** LDL, HDL, triglycerides, lipoprotein(a), and heart disease from rare strong changes. 1,061 variants
re-read; section labels name the trait and every section is introduced. Created 2026-11-29, last changed 2026-12-20.

### thrombophilia — 3.0.3
**Blood clotting risk:** factor V Leiden, prothrombin, antithrombin and protein C/S, and venous clot risk variants.
222 variants re-curated. Created 2026-11-29, last changed 2026-12-20.

### vo2max — 3.0.2
**Fitness and response to training.** Baseline fitness is kept apart from how much training improves it. Contested
candidate genes (ACTN3, PPARGC1A, COL1A1, COL5A1) are read against the newer meta-analyses, and weak evidence is
flagged rather than dropped. 152 variants. Created 2026-11-29, last changed 2026-12-20.

### bodybuilding — 2.0.2
**Muscle and strength traits**, 244 variants. Created 2026-12-16, last changed 2026-12-20.

### lactose_tolerance — 2.0.2
**Whether you keep digesting milk sugar as an adult.** Six rows; headlines give the share of each study's carriers
who tested intolerant, rather than a word grade. Created 2026-12-16, last changed 2026-12-20.

### statin_response — 0.2.2
**How your body handles statins:** muscle symptoms, rosuvastatin blood levels, and LDL response, in three separate
groups. 675 rows. **Known gap, found 20 December:** 75 of its 741 gene-pair results name one of two gene versions
the module never defines, and both are missing stretches of the gene rather than letter changes — so if a genome
file shows only the surviving copy, such a result can read as the usual one. Reports now say plainly that a missing
copy may not be visible, and the definitions are being authored. Created 2026-12-19, last changed 2026-12-20.

### drug_response — 0.1.1
**Medicines, not traits — the first module of its kind here.** How well your body switches clopidogrel on, read from
both copies of CYP2C19 together, with advice that differs by why the drug was prescribed (after a heart attack or
stent, after a stroke, or otherwise). 15 allele pairs, 45 lines over three clinical settings. Eleven further gene
panels are prepared and ship a drug at a time. Created and published 2026-12-20.

### longevitymap — 3.0.2
**Variants reported to associate with longevity**, re-curated in December; its reports were checked on both genomes
on 14 December. Open: the evidence-tier legend.

---

## Being curated now

### bones_joints_pain — no version yet
**Bones, joints and pain.** Seven conditions are written and 645 rows stand: osteoarthritis of the hip and of the
knee as well as osteoarthritis overall, chronic back pain, migraine, carpal tunnel syndrome and Dupuytren's
disease. Started 20 December. Three decisions were recorded before any row: take the largest study per trait, never
count a study sharing a cohort as independent confirmation, and report frailty by a measure a reader can recognise
rather than by a hospital coding score. The first version is built and held: it waits on the plugin client reaching
a release, on a re-derivation of the variant table under the libraries released on 22 December, and on a strict
compile after it. Created 2026-11-29, last changed 2026-12-22.

### heart_vessels — no version yet
**Heart and blood vessels beyond coronary disease.** 113 rows so far, all of them on blood pressure, every one at
the second evidence tier; the 35 spots that clear the authors' own stricter line are marked. Curation began on
21 December. Created 2026-11-29, last changed 2026-12-22.

---

## Planned, requirements drafted, no rows yet

Each has a requirements document written on 2026-12-13 that you can correct at any time; until you do, the defaults
in it stand. None has a published version, and none holds a curated row yet. All created 2026-11-29.

- **brain_ageing** — cognitive ageing and neurodegeneration.
- **mood_mind_habits** — mood, temperament and habits. 15 papers are queued for it as of 22 December.
- **immune_inflammation** — immune response and inflammatory conditions.
- **metabolism_kidneys** — metabolic traits and kidney function.
- **cancer_risk** — inherited cancer risk. 10 papers are queued for it as of 22 December.

---

## Published elsewhere, not yet assessed against our standard

These exist on a registry under an older account and have not been pulled, checked or re-curated here.

- **risk_impulsivity_snps** — 474 variants (antonkulaga 2.0.4).
- **cognitive_intelligence** — 32 variants (antonkulaga 2.0.4).
- **aggression_anger_snps** — 28 variants (antonkulaga 2.0.4).
- **superhuman** — just-dna-seq 2.4.3.
- **smell** — antonkulaga 0.1.3.
