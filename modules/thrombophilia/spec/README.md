# Thrombophilia: inherited blood-clotting risk (version 3.0.17)

This module reads the places in your DNA that change the odds of a blood clot in a vein (venous
thromboembolism: deep vein thrombosis or a clot in the lungs). It covers the classic inherited
thrombophilias (factor V Leiden, prothrombin G20210A), rare disease-causing changes in the three natural
brakes on clotting (antithrombin *SERPINC1*, protein C *PROC*, protein S *PROS1*), and the common risk
spots of large genetic studies of these clots.

Most common spots change the odds by a few percent each. A result here is not a diagnosis: age, body
weight, surgery, long immobility, cancer, pregnancy and hormone medicines matter far more, and a clotting
blood test, not a DNA file, confirms a deficiency.

## What changed in 3.0.17

- **One blood clot figure moved in its last place.** At rs28519971 the odds now read 1.038, where they read 1.037. That is the figure as its source records it.
- No spot or direction of a result changed.

## What changed in 3.0.16

- **The headlines at 140 spots no longer seem to give one copy and two copies the same figure.** They now give it to the version, as in
  "Blood clots: A version ×1.05 odds". The three large studies behind them do not say how two copies compare with one, in what we could read of them.
- Factor V Leiden, the prothrombin change and the rare protein faults are not touched: their figures belong to one copy or to two.
- No spot, figure or direction of a result changed.

## What changed in 3.0.15

- **Two results now have their next step marked.** For people with factor V Leiden (rs6025) or the prothrombin version (rs1799963), the report can list the result among
  those to confirm with a doctor, with the step beside it: a clotting blood test, and telling the doctor before surgery, pregnancy or a medicine with
  oestrogen.
- No spot, figure or direction of a result changed.

## What changed in 3.0.14

- **One result pointed the wrong way and is corrected: rs2394251, near the HCG9 gene.** Earlier versions said that its C version went with
  slightly higher odds of a clot, 1.04. The study's figure is for the other strand of the DNA: read on the strand a
  person's file uses, C went with slightly lower odds, 0.96. The effect is small either way.
- The other six spots of that study whose letters read the same on both strands were checked for the same fault, and none has it.
- No other spot, figure or direction changed.

Version 3.0.13 was made by the registry itself when its file format changed. It has the same content as 3.0.12.

## What changed in 3.0.12

- **Five results at spots on the X chromosome no longer count copies wrongly for men.** Two equal letters in a person's file mean two copies with two X chromosomes and one copy with
  one X, as most men have. Earlier versions told everyone "two copies". The spots are
  rs12388118, rs3002416, rs4898406, rs6048 and rs6632109.
- **Factor V Leiden and prothrombin G20210A now name the contraceptives that matter.** United States guidance of 2024 rates the combined pill, patch and
  ring as an unacceptable risk with these changes, and the injection as usually not recommended. The coils, the implant and the progestogen-only pill
  remain open.
- **At rs3002416 the figure from the second group of people is now given for the same version as the main figure,** about 1.08 for C. It was printed for T, as 0.93,
  and read as the opposite result.
- No spot, main figure or direction of a result changed.

Version 3.0.11 was a test build and was never released.

## What changed in 3.0.10

- **rs11224340 names the right gene, ARHGAP42,** on chromosome 11, where the spot is. The study's table prints ARHGAP4, a gene on the X chromosome.
- **A new table says how common blood clots in the veins are,** and how many people carry the well-known changes.
- One section has a plainer name, "Blood clots in the veins in studies across several continents".
- No spot, figure or direction of a result changed.

Version 3.0.9 was made by the registry itself when its file format changed. It has the same content as 3.0.8.

## What changed in 3.0.8

- **Two copies of a rare fault in antithrombin, protein C or protein S now read "not studied"**, in 72 results. They used
  to show the figure for one copy, which says nothing about two. A person with one copy sees the same result as before.
- The module says that its common spots come from large studies, and no longer that these are the largest.
- No spot was added or removed.

## What changed in 3.0.7

- **Two copies of factor V Leiden, or of prothrombin G20210A, now show their own figure**: 11.45 and 6.74 times the
  odds, each from the study the row cites. Until now two copies showed the one-copy figure.
- **The 72 rare faults in antithrombin, protein C and protein S open in plain words**: which protein the gene makes,
  that the reader carries a change, and how ClinVar classes it. The technical name closes the text, for a doctor or
  a laboratory.
- The study details say "blood clots in the veins" in full and describe methods in words. Twenty-three that were
  cut short are whole again.
- Headline figures have at most two decimals. Eight deletions read "change not carried", "1 copy" and "2 copies".
- One factor V spot, rs4524, moved to "smaller or less certain effects", and that section's introduction says why
  its two spots are less certain.
- The evidence letters are explained for a reader under "How to read the evidence letter".
- No spot was added or removed.

## What changed in 3.0.6

- Five study details had words cut short, and they are whole again. No result changed.

## What changed in 3.0.5

- **At two spots, some results changed** (rs2030291 and rs11130326). Their two letters mirror each other on the two strands
  of DNA. People with two of the same letter now read "cannot be matched", because nobody can tell which version their
  file means; before, the headline gave them a count or odds. People with one of each carry one copy either way.
- **P values left the results' text.** They stay in the module's study table, which the report does not print. The study details
  now describe each study in plainer words.
- **One rare change in the SERPINC1 gene, rs1572088853, is listed in one direction only.** The position table behind it
  had also held the reverse of that change.
- No spot was added or removed. Versions 3.0.3 and 3.0.4 were the registry's own recompiles and carried no change of ours.

## What changed in 3.0.2

- **Headlines say "× odds"**, never "OR": Livia's factor V Leiden line reads "Blood clots: 1 T, 4.22× odds".
- **Every section name says what its rows are.** "Older candidate variants" is gone: the four panel markers with no proven effect have
  their own section, and the ABO spot with a smaller effect has another. Each section has a short introduction above.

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

| Report section | Variants | Tier | Source |
|---|---|---|---|
| The well-known inherited clotting changes | 4 | S, A | Simone 2013 (PMID 23900608); He 2024 (PMID 38561338); Heit 2011 |
| Rare faults in the body's own clot brakes | 72 | S | ClinVar, read 2026-12-16; PMIDs 29452444, 7742536, 40029645 |
| Blood clots in the veins (leg and lung clots) | 90 | B | Ghouse 2023 (PMID 36658437), Supplementary Table 2 |
| Blood clots in the veins, from a second large study | 48 | B | Thibord 2022 (PMID 36154123); GWAS Catalog |
| Blood clots in the veins in studies across several continents | 2 | B | PMID 40554366, Table 1 |
| Blood clots in the veins, smaller or less certain effects | 2 | B, C | Heit 2011 (PMID 21463476) |
| Still sold in clotting test panels, no proven effect on clots | 4 | C, D | Simone 2013; PMIDs 31948344, 8598867 |

Tiers: S, an effect that matters on its own; A, genome-wide significant and replicated in an independent
sample; B, genome-wide significant in one study; C, not genome-wide significant for these clots; D, null or
contradicted.

## What each section is

The report lists one section per entry below.

- **The well-known inherited clotting changes:** factor V Leiden and prothrombin G20210A, the two classic inherited
  clotting changes, with two other spots of the same kind (ABO non-O blood group, PROCR). One copy of factor V
  Leiden goes with about 4.22 times the odds of a clot in a vein. A clotting blood test confirms them.
- **Rare faults in the body's own clot brakes:** rare changes in the genes for antithrombin, protein C and protein S, the
  proteins that stop blood clotting too much. Each is listed in ClinVar as disease-causing. A blood test of these proteins
  confirms a deficiency.
- **Blood clots in the veins (leg and lung clots):** common spots from a large genetic study of clots in the leg veins
  and lungs (Ghouse 2023). Each changes the odds by a few percent.
- **Blood clots in the veins, from a second large study:** common spots from a second large study (Thibord 2022), away from
  every spot in the section above.
- **Blood clots in the veins in studies across several continents:** two further spots from a study pooling biobanks on several
  continents.
- **Blood clots in the veins, smaller or less certain effects:** two spots. One sits in the gene for clotting factor V and
  is not factor V Leiden; its link to clots did not meet the strict standard that large studies use. The other sits near
  the ABO blood-group gene; its figure is larger, but it comes from one study that looked only at chosen genes, which
  makes it less certain.
- **Still sold in clotting test panels, no proven effect on clots:** MTHFR C677T, SERPINE1 4G/5G, FGB -455 and ITGB3 PlA2, still
  sold in commercial clotting panels and printed on old test reports, often as a risk. For MTHFR and SERPINE1, pooled studies found no
  clear overall link to clots in the veins. For FGB and ITGB3, the studies cited here looked at other outcomes (heart attack
  or stroke). They are shown so a reader holding such a report sees that answer.

## How to read the evidence letter

- **Tiers.** The letter says how well a spot's link to blood clots is supported, never how large its effect is.
  **S**: an effect that matters by itself. **A**: found in a large study and found again in a separate group of
  people. **B**: found in one large study. **C**: the link did not meet the strict standard that large studies use.
  **D**: looked for and not found, or contradicted.

## How common is it

How many people get a blood clot in a vein, or carry a change, so that "higher odds" means something. Each figure is for the people named
beside it, and it may differ where you live. Do not multiply a percentage here by the odds of a DNA spot: the answer would be wrong.

| Report section | How common | Population | Source |
|---|---|---|---|
| Blood clots in the veins (leg and lung clots) | about 9 in 100 women and 8 in 100 men by age 100; by age 70 about 4 in 100 of each | the whole of Denmark, 1995 to 2016, a first clot in a leg or lung | PMID 34746973 |
| Blood clots in the veins, from a second large study | about 9 in 100 women and 8 in 100 men by age 100; by age 70 about 4 in 100 of each | the whole of Denmark, 1995 to 2016, a first clot in a leg or lung | PMID 34746973 |
| Blood clots in the veins in studies across several continents | about 9 in 100 women and 8 in 100 men by age 100; by age 70 about 4 in 100 of each | the whole of Denmark, 1995 to 2016, a first clot in a leg or lung | PMID 34746973 |
| Blood clots in the veins, smaller or less certain effects | about 9 in 100 women and 8 in 100 men by age 100; by age 70 about 4 in 100 of each | the whole of Denmark, 1995 to 2016, a first clot in a leg or lung | PMID 34746973 |
| Still sold in clotting test panels, no proven effect on clots | about 9 in 100 women and 8 in 100 men by age 100; by age 70 about 4 in 100 of each | the whole of Denmark, 1995 to 2016, a first clot in a leg or lung | PMID 34746973 |
| The well-known inherited clotting changes | about 4 in 100 carry factor V Leiden and 3 in 100 the prothrombin change; a clot by age 100: about 9 in 100 women and 8 in 100 men, carriers or not | carriers: France, people with no clot in their history; clots: Denmark | PMID 19730248, PMID 34746973 |
| Rare faults in the body's own clot brakes | 1 to 2 in 1,000 for protein C, and the same for antithrombin | blood donors, nearly all with a mild form; protein S not found | PMID 7740502, PMID 7947234 |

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
| The well-known inherited clotting changes | about 52 % (family study without known cancer) | not yet found | Moderate (genes overall; common spots not yet found) |
| Still sold in clotting test panels, no proven effect on clots | about 52 % (family study without known cancer) | not yet found | Moderate (genes overall; common spots not yet found) |
| Blood clots in the veins, smaller or less certain effects | about 52 % (family study without known cancer) | not yet found | Moderate (genes overall; common spots not yet found) |
| Blood clots in the veins (leg and lung clots) | about 52 % (family study without known cancer) | not yet found | Moderate (genes overall; common spots not yet found) |
| Blood clots in the veins, from a second large study | about 52 % (family study without known cancer) | not yet found | Moderate (genes overall; common spots not yet found) |
| Blood clots in the veins in studies across several continents | about 52 % (family study without known cancer) | not yet found | Moderate (genes overall; common spots not yet found) |
| Rare faults in the body's own clot brakes | about 52 % (family study without known cancer) | not yet found | Moderate (genes overall; common spots not yet found) |

## Read rows, not a sum

Some signals are carried by more than one row (ABO by rs8176719, rs2519093 and rs635634), marked
`locus_overlap`. Counting them together would count one signal twice.

## Authors

Created by Olga Borysova; rebuilt by the module-rebuild agent (2026-11-03); curated from its sources by
claude-opus-5-5 (2026-12-16).
