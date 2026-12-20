# Thrombophilia: inherited blood-clotting risk (version 3.0.1)

This module reads the places in your DNA that change the odds of a blood clot in a vein (venous
thromboembolism: deep vein thrombosis or a clot in the lungs). It covers the classic inherited
thrombophilias (factor V Leiden, prothrombin G20210A), rare disease-causing changes in the three natural
brakes on clotting (antithrombin *SERPINC1*, protein C *PROC*, protein S *PROS1*), and the common risk
spots of the largest genetic studies of these clots.

Most common spots change the odds by a few percent each. A result here is not a diagnosis: age, body
weight, surgery, long immobility, cancer, pregnancy and hormone medicines matter far more, and a clotting
blood test, not a DNA file, confirms a deficiency.

## What changed in 3.0.1

- NEK4 rs11130326 listed C and T, but the two common versions are C and G, so many people got no result. It now reads C/G.
- That variant and rs2030291 (A/T) carry `strand_unconfirmed`: the two letters of each pair look alike from the other DNA
  strand, so the direction is less certain, and their texts say so.

## What changed in 3.0.0

Every row was re-read against its sources (curated rows in the curation repository, one per variant, each
claim resting on a verbatim quote of the paper or the database record it came from).

- **No per-variant weights.** Nothing is summed into a score. Factor V Leiden, prothrombin G20210A and the
  deficiency variants say "risk" for their carriers; every other row is neutral and shows its odds ratio.
- **Factor V Leiden and prothrombin G20210A** carry their odds ratios by genotype from a pooled analysis of
  31 studies (Simone 2013): one copy 4.22 and 2.79, two copies 11.45 and 6.74.
- **MTHFR C677T, SERPINE1 4G/5G, ITGB3 PlA2 and FGB -455** no longer score as clotting risks. The
  individual-data pool found MTHFR homozygosity not significant (odds ratio 1.38, 0.98 to 1.93), and the
  others were studied for heart attack or stroke, or found null for clots in the veins.
- **The 72 deficiency variants** were re-read in ClinVar on 2026-12-16: all are still Pathogenic or
  Pathogenic/Likely pathogenic with two or more stars. Each shows its gene's carrier odds ratio (antithrombin
  14.0, protein C 6.5, protein S 14.01 for damaging changes and 1.977 for missense) and says a single change
  may carry less.
- **Effects are as reported.** Where a paper states no dosage model (Ghouse 2023, Thibord 2022, GBMI), the
  odds ratio is shown without "per copy".
- **One variant dropped:** F11 rs2036914, whose risk allele no readable source names. The F11 signal stays
  through Ghouse 2023's lead rs2289252.
- **21 Thibord loci** carry the GWAS Catalog's record of the paper's combined analysis, which the paper's own
  tables do not print; their study is marked unchecked.

## What is in it

| Group | Tier | Variants | Source |
|---|---|---|---|
| Factor V Leiden, prothrombin G20210A | S | 2 | Simone 2013 (PMID 23900608); Ghouse 2023 |
| Antithrombin, protein C, protein S changes | S | 72 | ClinVar, read 2026-12-16; PMIDs 29452444, 7742536, 40029645 |
| ABO rs8176719, PROCR rs867186 | A | 2 | He 2024 (PMID 38561338), replicated in FinnGen |
| Ghouse 2023 leads | B | 90 | PMID 36658437, Supplementary Table 2 |
| Thibord 2022 loci away from every Ghouse lead | B | 48 | PMID 36154123, Tables 1 and 2; GWAS Catalog |
| GBMI 2025 novel loci | B | 2 | PMID 40554366, Table 1 |
| ABO rs2519093 | B | 1 | Heit 2011 (PMID 21463476) |
| F5 rs4524, FGB rs1800790 | C | 2 | Heit 2011; arterial studies |
| MTHFR, SERPINE1, ITGB3 | D | 3 | Simone 2013; PMIDs 31948344, 8598867 |
| **total** | | **222** | |

Tiers: S, an effect that matters on its own; A, genome-wide significant and replicated in an independent
sample; B, genome-wide significant in one study; C, not genome-wide significant for these clots; D, null or
contradicted.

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
| Inherited thrombophilia | about 52 % (family study without known cancer) | not yet found | Moderate (genes overall; common spots not yet found) |
| Older candidate variants | about 52 % (family study without known cancer) | not yet found | Moderate (genes overall; common spots not yet found) |
| Venous thromboembolism | about 52 % (family study without known cancer) | not yet found | Moderate (genes overall; common spots not yet found) |
| Clotting brake deficiency | about 52 % (family study without known cancer) | not yet found | Moderate (genes overall; common spots not yet found) |

## Read rows, not a sum

Some signals are carried by more than one row (ABO by rs8176719, rs2519093 and rs635634), marked
`locus_overlap`. Counting them together would count one signal twice.

## Authors

Created by Olga Borysova; rebuilt by the module-rebuild agent (2026-11-03); curated from its sources by
claude-opus-5-5 (2026-12-16).
