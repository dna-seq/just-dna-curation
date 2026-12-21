# Lipid metabolism (version 3.0.7)

**Read first: the 21 lipoprotein(a) spots lie close together in one gene and share one signal. Never add their effects up.**

This module reads places in your DNA linked to the fats in your blood: LDL cholesterol, HDL cholesterol, triglycerides and
lipoprotein(a). Nearly every place moves a level only a little. A routine blood test, and one lipoprotein(a) test in a
lifetime, show your actual levels, and those numbers are what a doctor acts on. Nothing here is a diagnosis.

## How heritable is it

One row per report section. **Genes overall** (twin or family studies) says how much of the differences between people
comes from genes at all. **Common DNA spots** says how much of it spots like the ones in this module can see. When that
share is low, most of what genes do for that trait lies outside spots like these. Both figures describe differences across a
population: neither says how much one spot, or this module, tells about one person. "Not yet found" means no published
figure has been read yet for that exact measure; a figure for a related measure is labelled "related:" and never stands in for it. Each figure is for the section's own trait. A few spots in a section also carry a study of another trait,
because they lead two traits at once; that other trait's figure is in its own section or module, never this one. Where a
section holds rows of more than one trait, its row names each.

| Report section | Genes overall (twin or family studies) | Common DNA spots | What it means |
|---|---|---|---|
| Further spots for LDL, HDL and triglycerides | LDL cholesterol: about 66 % (Chinese adult twins); HDL cholesterol: about 27 % (Chinese adult twins); triglycerides: 54 to 65 % (twins raised together and apart, as cited by Williams 2020) | not yet found | High (genes overall; common spots not yet found) |
| Triglycerides | 54 to 65 % (twins raised together and apart, as cited by Williams 2020) | not yet found | High (genes overall; common spots not yet found) |
| LDL cholesterol | about 66 % (Chinese adult twins) | not yet found | High (genes overall; common spots not yet found) |
| HDL cholesterol | about 27 % (Chinese adult twins) | not yet found | Low to moderate (genes overall; common spots not yet found) |
| Lipoprotein(a) | about 94 % (women twins; 0.45 between twins with the same apo(a) type) | not yet found | High (genes overall; common spots not yet found) |
| Heart disease and cholesterol: rare strong changes (PCSK9, APOC3, LPA, CETP) | LDL cholesterol: about 66 % (Chinese adult twins); coronary artery disease: 40 to 60 % (twins, fatal coronary disease) | coronary artery disease: 30 to 36 % (liability scale, Million Veteran Program) | Moderate |

## What changed in 3.0.7

- **"Lp(a)" is spelled out as lipoprotein(a) everywhere a reader meets it**, checked against a rendered report on a real genome rather than against the files alone — in the module's own description, in the opening paragraph and in the lipoprotein(a) section's introduction, as well as in the results. 81 results changed their wording: the abbreviation is gone from every conclusion and from the short line a reader sees first. Nothing about which spots are reported, what they mean or how strong the evidence is has changed — 0 results were added, 0 removed, no result changed its section, and no result changed what it concludes or which way it points — only how it is worded. The abbreviation survives on this page in one place only, and deliberately: in this bullet, which names the thing being removed. The 3.0.1 and 3.0.0 entries below describe past changes rather than quote their wording, so they say lipoprotein(a) too.
- **Rebuilt, which moves the artifact's fingerprint without changing a word of the evidence.** Anyone who pinned the old fingerprint will see it move while every claim and every version number stays as it was. This release was first described here as built on a newer toolchain, 0.12.1; that was wrong. The build's own attestation reads `just-dna-enricher 0.11.0`, because the tool that enriches, validates and compiles a module carries its own libraries and is capped below 0.12. The repository's own checks do run at 0.12.1; the artifact steps do not.
- **Twelve results gained a cross-reference** to another module that reports the same spot — bones_joints_pain and eyes_ears, which did not exist or did not cover these spots when 3.0.6 was built. These links are generated, not written by hand.

## What changed in 3.0.6

- **Headlines say "× odds"**, never "OR".
- **A section renamed by what it holds:** "Further spots for LDL, HDL and triglycerides". Its name had referred to earlier versions of this module.

## What changed in 3.0.5

- **Two rows name their lipid.** CETP rs708272 now reads "HDL cholesterol: no figure traced" and APOC3 rs5128
  "Triglycerides: no figure traced", where both said "Blood fats". They still show no effect: the cited source does not
  print either spot.

## What changed in 3.0.4

- **Every section opens with what it is.** A new "What each section is" list describes all six report sections.
- **Two sections renamed to say what they bear on.** "Strong single changes" is now "Heart disease and cholesterol: rare
  strong changes (PCSK9, APOC3, LPA, CETP)"; a second section was renamed too (its current name is in 3.0.6). The rows
  themselves are unchanged.

## What changed in 3.0.3

- **Headlines give the direction, not a coefficient.** "Higher LDL: 1 T" replaces "Higher LDL: 1 T (+0.0169 SD/copy)" in
  2,090 headlines: a change in standard deviations is hard to picture. The study's value stays in the details and in the
  report's bar. Odds ratios for heart disease stay in their headlines.

## What changed in 3.0.2

- **Three mirror-letter spots say so.** At rs28601761 (TRIB1AL), rs13194714 (FRK) and rs10876169 (GALNT6) the two versions
  are mirror letters on the two DNA strands and about equally common, so the study's version cannot be matched to a genome
  file with certainty. Their headlines read "strand unresolved", give no copy count or direction, and the study's figures
  stay in the details only.

## What changed in 3.0.1

After the model-reviewer read the report on two genomes:

- **Grouped by trait.** The 1,016 blood-fat spots are now listed under LDL cholesterol, triglycerides and HDL cholesterol,
  not one block.
- **Carrier figures say so.** The PCSK9, APOC3 and CETP results give the study's figure for carriers, labelled "carriers",
  also when you carry no copy; the two LPA heart-disease results are labelled "study".
- **The lipoprotein(a) warning comes first**, in the module's description and at the top of this page.

## What changed in 3.0.0

Every row was re-read against its source, and each claim rests on a verbatim quote of the paper.

- **Values from the study's own table.** The main block comes from Supplementary Table 5 of Graham 2021, 1.65 million people.
  54 variants carried an effect that table does not show; they now carry the table's.
- **HDL cholesterol is reported.** 212 variants are in that table for HDL only. The old module scored them on LDL or
  triglycerides.
- **Evidence grades lowered.** Most variants are "found in one study" (B). The studies that seemed to confirm them used people
  already counted in Graham 2021.
- **The lipoprotein(a) spots are not independent of each other.** The old module called their effects conditional on one another. The
  paper's tables give one-variant results, so the effects overlap and must not be added up.
- **No per-variant weights.** Nothing is summed into a score.
- **Two old candidates show no effect.** CETP rs708272 and APOC3 rs5128: the paper cited for them does not name them.
- **One variant left out.** rs1528662: the versions in the study's table do not fit the public record.

## What is in it

| Group | Tier | Variants | Source |
|---|---|---|---|
| Blood-fat leads | B | 1,015 | Graham 2021 (PMID 34887591): 378 LDL, 425 triglycerides, 212 HDL |
| Lipoprotein(a) spots in the LPA gene | S 4, B 17 | 21 | Sinnott-Armstrong 2021 (PMID 33462484), UK Biobank |
| Heart disease and cholesterol: rare strong changes (PCSK9, APOC3, LPA, CETP) | S 8, B 1, C 1 | 10 | PMIDs 16554528, 29020353, 24941081, 20032323, 28506971, 33462484 |
| Further spots for LDL, HDL and triglycerides | S 1, B 12, C 2 | 15 | Graham 2021 and PMIDs 33462484, 19060906, 18193044, 19060911 |

Tier S: moves a lipid by at least 0.5 standard deviations, or changes the risk of coronary disease at least 1.5-fold. B:
genome-wide significant in one study. C: weaker evidence.

## What each section is

The report lists one section per entry below.

- **LDL cholesterol:** the cholesterol carried in LDL particles, often called "bad" cholesterol; a high level builds up in
  artery walls and raises the risk of heart disease. Graham 2021 measured it in up to 1.65 million people of five ancestry
  groups.
- **Triglycerides:** the main kind of fat carried in the blood; a high level goes with heart disease, and a very high one
  with inflammation of the pancreas. Same study.
- **HDL cholesterol:** the cholesterol carried in HDL particles, which take it back to the liver; a low level goes with heart
  disease. Same study.
- **Lipoprotein(a):** a particle like LDL whose level is set mostly by the LPA gene and changes little over life; a
  high level raises the risk of heart disease. One blood test measures it. The spots here
  share one signal: never add them up, however many of them your file could be read for.
- **Heart disease and cholesterol: rare strong changes (PCSK9, APOC3, LPA, CETP):** single DNA changes with a large effect.
  Nine report the odds of heart disease, one LDL cholesterol. The PCSK9, APOC3 and CETP figures are for carriers of any
  change of that kind in the gene, not for this one change alone.
- **Further spots for LDL, HDL and triglycerides:** 15 spots: 6 for LDL cholesterol, 4 for HDL cholesterol and 5 for
  triglycerides. Their evidence ranges from strong (APOE rs7412, tier S) to weak (C), and each row says which.

## Limits

- The PCSK9, APOC3 and CETP figures for heart disease are for carriers of any change of that kind, not for the single variant.
- 19 blood-fat leads passed the study's ancestry-aware test but not its averaged one, and say so. Two more differ so much
  between ancestry groups that no single effect is shown.
- One APOE spot alone does not show the APOE type; it takes two.

Original curation: Olga Borysova (versions 1.x). Versions 2.0 and 3.0.0 were made with AI help. No human has reviewed the rows.
