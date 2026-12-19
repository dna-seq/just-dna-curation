# Lipid metabolism (version 3.0.3)

**Read first: the 21 Lp(a) spots lie close together in one gene and share one signal. Never add their effects up.**

This module reads places in your DNA linked to the fats in your blood: LDL cholesterol, HDL cholesterol, triglycerides and
lipoprotein(a), or Lp(a). Nearly every place moves a level only a little. A routine blood test, and one Lp(a) test in a
lifetime, show your actual levels, and those numbers are what a doctor acts on. Nothing here is a diagnosis.

## How heritable is it

In a study of Chinese adult twins, genes accounted for about 66 % of the differences in LDL cholesterol and 27 % of those in
HDL cholesterol.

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
- **The Lp(a) warning comes first**, in the module's description and at the top of this page.

## What changed in 3.0.0

Every row was re-read against its source, and each claim rests on a verbatim quote of the paper.

- **Values from the study's own table.** The main block comes from Supplementary Table 5 of Graham 2021, 1.65 million people.
  54 variants carried an effect that table does not show; they now carry the table's.
- **HDL cholesterol is reported.** 212 variants are in that table for HDL only. The old module scored them on LDL or
  triglycerides.
- **Evidence grades lowered.** Most variants are "found in one study" (B). The studies that seemed to confirm them used people
  already counted in Graham 2021.
- **The Lp(a) spots are not independent of each other.** The old module called their effects conditional on one another. The
  paper's tables give one-variant results, so the effects overlap and must not be added up.
- **No per-variant weights.** Nothing is summed into a score.
- **Two old candidates show no effect.** CETP rs708272 and APOC3 rs5128: the paper cited for them does not name them.
- **One variant left out.** rs1528662: the versions in the study's table do not fit the public record.

## What is in it

| Group | Tier | Variants | Source |
|---|---|---|---|
| Blood-fat leads | B | 1,015 | Graham 2021 (PMID 34887591): 378 LDL, 425 triglycerides, 212 HDL |
| Lp(a) spots in the LPA gene | S 4, B 17 | 21 | Sinnott-Armstrong 2021 (PMID 33462484), UK Biobank |
| Strong single changes (PCSK9, APOC3, LPA, CETP) | S 8, B 1, C 1 | 10 | PMIDs 16554528, 29020353, 24941081, 20032323, 28506971, 33462484 |
| Older candidate variants | S 1, B 12, C 2 | 15 | Graham 2021 and PMIDs 33462484, 19060906, 18193044, 19060911 |

Tier S: moves a lipid by at least 0.5 standard deviations, or changes the risk of coronary disease at least 1.5-fold. B:
genome-wide significant in one study. C: weaker evidence.

## Limits

- The PCSK9, APOC3 and CETP figures for heart disease are for carriers of any change of that kind, not for the single variant.
- 19 blood-fat leads passed the study's ancestry-aware test but not its averaged one, and say so. Two more differ so much
  between ancestry groups that no single effect is shown.
- One APOE spot alone does not show the APOE type; it takes two.

Original curation: Olga Borysova (versions 1.x). Versions 2.0 and 3.0.0 were made with AI help. No human has reviewed the rows.
