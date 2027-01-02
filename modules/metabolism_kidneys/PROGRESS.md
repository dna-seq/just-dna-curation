# Metabolism and kidneys: curation progress

The curator's order of work for this module, and why that order.

## Next

- **Type 2 diabetes, written 2026-12-28: 40 rows from Suzuki 2024 (PMID 38374256), tier B**, on the model-reviewer's
  cleared plan (655662054). Supplementary Table 4's fixed-effects odds ratio per risk allele, pooled over six ancestry
  groups (2,535,601 people, 428,452 with diabetes); each row names every group's own odds from Supplementary Table 15
  and whether it points the same way. Selection: single letters, no mirror pair, both heterogeneity P above 3.9e-5,
  ranked by MR-MEGA P, the first 40 that have no row here yet; rs1260326 (GCKR) and rs6567160 (MC4R) keep their urate
  rows (a spot has one row), so leads 41 and 42 took their places. Generator: `t2d_gen.py` (session scratchpad, copied to
  the cache as `curator-t2d-gen.py`). Waits for the reviewer's reading of the rows before any build.
- **Type 2 diabetes, the reviewer's reading (655671549), applied:** rs7903146 (TCF7L2) added as an exception to the
  heterogeneity rule, its text saying the size varies between studies more than ancestry explains; its P printed as 0 is
  left out of the study line (below the table's precision). rs145532103 deferred for an ancestry-specific reading (only
  the East Asian estimate has clear support). Reader texts name no group's bare number: a group whose own P is 0.05 or
  more reads "too little evidence to tell"; every group's estimate and P stay in the verdict reason. rs2233580 stays
  deferred. The README's heritability rows (19 % common spots, 69 % family) are the module seat's.
- The model-reviewer never answered the urate plan or the pilot's; a substitute reviewer (a subagent, D32) read both on
  2026-12-25 and its seven faults are applied or answered (`kidney_review/plan_review.py`). Its unknowns stand: the allele
  behind Michigan's figure is not printed, and the supplementary note PDFs of both papers were not read.
- The module seat builds 0.1.0 from the urate section; fix what the build or the page review reports.
- Three urate leads held, each with its reason in `corpus/pmid-38658550.md`: rs62257806 (its rs number and its position
  disagree), rs587601104 and rs10910845 (the strand differs between GRCh37 and GRCh38, in the rearranged part of
  chromosome 1). The last two can be written with their GRCh38 letters once the lead says how a row records a study's
  letters on another build's strand.
- The module seat adds the kidney stones line to the README's heritability table (`check rows` and the export refuse
  until it does), then builds the next version; the model-reviewer reads the pilot's plan.
- Kidney stones, done 2026-12-25: Cao 2025 (PMID 40216741), the leads of its 13 new regions, by `stones3/rows.py`
  (curator-scripts). Eight pass the paper's own 0.05/13 in its Million Veteran Program lookup and are tier A; five are
  tier B. It pools Hao 2023's own UK Biobank and FinnGen data, so it confirms none of the earlier rows here.
- Kidney stones, not written: 28 leads of Cao 2025's Supplementary Data 2, each another lead of a region a Hao 2023
  row covers, pooled with Hao 2023's own data. A second row in such a region would count one signal twice.
- Kidney stones, held for the lead: one spot in two sections. rs9895661 and rs17216707 lead both scans; a spot has one
  row, so the kidney stones finding is a flag and a sentence in their urate rows and the kidney stones section shows no
  row for them, though rs17216707 (beside CYP24A1) is among that section's strongest. A second study line of another
  trait would carry another unit, and the compiler then writes no unit for the spot.
- Kidney stones, not written: the twelve signals of Hao 2023's conditional analysis that are not a region's lead
  (Supplementary Data 1). Their single-variant figure is partly the lead's, and their joint figure rests on 1,000
  people's linkage; two of them are not genome-wide significant on their own.
- Gout as a diagnosis (Major 2024, PMID 39406924) when its paper can be read; kept apart from the urate level.
- Deferred: a second study per urate lead for tier A. Cho 2024 contains UK Biobank and CKDGen, so only a study with
  neither can confirm a lead.

## Done

- 2026-12-26: the 16 kidney stone rows of Hao 2023 whose spot Cao 2025 also has as a lead each gain the East Asian half
  of Cao 2025's Supplementary Data 2 as a study, and a sentence in the reader's text. That half pools Biobank Japan and
  the China Kadoorie Biobank alone, so it is a look at the same spot in people outside UK Biobank and FinnGen. Five are
  genome-wide significant there for the same allele and direction and are now tier A (rs838717, rs10051765, rs1155347,
  rs2206271, rs77924615); ten point the same way without reaching that; rs823121 is too rare in East Asians to tell.
  For rs55637647 (C/G) the East Asian frequency is near one half, so the letter there rests on the authors' alignment;
  the reason says so. The script is `stones4/eas.py` in the account's curator-scripts folder.
- 2026-12-25: the rest of Hao 2023's leads, 19 new rows and two urate rows extended; the section now holds 42 rows.
  The five new regions the Japanese lookup did not support are tier B (one, at 3-48823625-A-AT, is missing from the
  Michigan results). Each of the 16 known regions is read for the scan's own lead: 14 rows, tier B, since the earlier
  reports share UK Biobank or measured another variant; their odds ratio is exp of the log-odds figure Supplementary
  Data 1 prints, which returns Table 1's odds ratio for all 28 new leads. Two leads are an extra letter and are named
  on their position; `check indels` passes on both, and `check alleles` reads no record for a row named by position,
  so those two were held by hand against Ensembl's GRCh38 sequence and frequencies. The generator is `stones2/rows.py`
  in the account's curator-scripts folder.
- 2026-12-25: the kidney stones pilot, 23 rows from Hao 2023's Table 1 and Supplementary Data 5. The Japanese
  replication validates a region and never the lead, so it gives no tier A; the Michigan lookup of each lead does for
  two (rs729761, rs34819316), at the paper's own 0.05/28, and the other 21 are tier B. Odds ratios are for the effect
  allele against the other, never per copy. The generator is `stones/rows.py` in the account's curator-scripts folder.
- 2026-12-25: the vocabulary and the urate section, 348 rows from Cho 2024's Supplementary Data 2, tier B, no weight.
  The frequencies come from the deposited summary statistics (`corpus/db-gwas-catalog-gcst90319904.md`). Twelve
  mirror-letter spots carry `strand_unconfirmed`. Three probabilities are too small for a number and are left unverified.
  The generator is `urate/rows.py` in the account's curator-scripts folder.
- 2026-12-13: plan review of the first draft (649709884), folded into REQUIREMENTS.md.

## For the README: how common is it (written 2026-12-26, for the module seat)

Every figure is quoted in its paper's note in `corpus/`. 
Nothing may multiply a percentage by an odds ratio (docs/ROADMAP.md, the item on this table).

| Report section | How common | Population | Source |
|---|---|---|---|
| Urate in the blood: a waste product that raises the chance of gout when it stays high | 20 in 100 have high urate; 5 in 100 men and 3 in 100 women have gout | adults in the United States, 2015 to 2016 | PMID 30618180 |
| Kidney stones: hard mineral lumps that form in the kidney and hurt when they move | 11 in 100 men and 7 in 100 women have had one | adults in the United States, 2007 to 2010, by their own answer | PMID 22498635 |
| Type 2 diabetes: blood sugar that stays too high because the body stops responding well to insulin | about 31 in 100 get diabetes from age 45 on | Rotterdam, the Netherlands; diabetes of any type, nearly all of it type 2 at that age | PMID 26575606 |

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported, never how large its effect is. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. |
| B | Found in one very large study, at the strict standard such studies use, and not yet confirmed in a separate group of people. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. No result in this module has this letter yet. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |
