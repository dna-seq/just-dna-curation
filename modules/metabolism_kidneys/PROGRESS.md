# Metabolism and kidneys: curation progress

The curator's order of work for this module, and why that order.

## Next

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
- Kidney stones, after the pilot: the 16 regions known before Hao 2023 (its Supplementary Data 1 and 2), the five new
  regions the Japanese lookup did not support, and Cao 2025 (PMID 40216741), whose 13 new leads were checked in the
  Million Veteran Program.
- Gout as a diagnosis (Major 2024, PMID 39406924) when its paper can be read; kept apart from the urate level.
- Deferred: a second study per urate lead for tier A. Cho 2024 contains UK Biobank and CKDGen, so only a study with
  neither can confirm a lead.

## Done

- 2026-12-25: the kidney stones pilot, 23 rows from Hao 2023's Table 1 and Supplementary Data 5. The Japanese
  replication validates a region and never the lead, so it gives no tier A; the Michigan lookup of each lead does for
  two (rs729761, rs34819316), at the paper's own 0.05/28, and the other 21 are tier B. Odds ratios are for the effect
  allele against the other, never per copy. The generator is `stones/rows.py` in the account's curator-scripts folder.
- 2026-12-25: the vocabulary and the urate section, 348 rows from Cho 2024's Supplementary Data 2, tier B, no weight.
  The frequencies come from the deposited summary statistics (`corpus/db-gwas-catalog-gcst90319904.md`). Twelve
  mirror-letter spots carry `strand_unconfirmed`. Three probabilities are too small for a number and are left unverified.
  The generator is `urate/rows.py` in the account's curator-scripts folder.
- 2026-12-13: plan review of the first draft (649709884), folded into REQUIREMENTS.md.
