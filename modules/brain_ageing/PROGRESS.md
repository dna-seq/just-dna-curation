# Brain ageing: curation progress

The curator's order of work for this module, and why that order.

## Next

- **The rest of the dementia section.** Supplementary Table 2 of the source carries 91 index variants reaching
  genome-wide significance; seven have rows. The remaining 84 are written the same way, in descending order of
  how much they move the odds, and the 18 the paper marks as needing validation elsewhere are not written at all
  while they stand at tier C.
- **Stroke and epilepsy next**, in that order: the scout is noting Mishra 2022 and the 2023 epilepsy consortium
  paper, both already cached, and then a brain-structure paper of its choice (654488468).
- **Parkinson's has no cached text yet** for either of the two queued papers.
- **A heritability figure for the dementia section.** The source scan measures none, so the vocabulary says so
  rather than quoting a number from a study this module does not cite.

## Done

- **The dementia section's tier 1 variants are written, 90 rows.** Every index variant the European Alzheimer and
  Dementia Biobank's 2026 meta-analysis files as tier 1 now has a row, in descending order of how much it moves the
  odds, except APOE.

  **APOE's rs429358 is the largest of them and stays out**: reading the type needs two spots rather than one, a
  single-spot row would have to hedge both ways, and `antonkulaga/apoe_epsilon` reads it properly in production.

  **Two are written and are not letter swaps**, rs35228710 beside UBFD1 and rs5827412 beside LRRC25. At each, some
  people's DNA is missing a stretch of letters, two at the first and nine at the second, and the study measured that
  shortened version. Their headlines count shortened copies rather than letters, because "2 C" would tell a reader
  nothing when C is the name of a gap.

  **Two spots cannot be matched for a person carrying the same letter twice**, rs5011439 beside TMEM106B and
  rs13346658 beside LILRB1. Both read the same on either strand and neither letter is rare, so a file saying two
  copies of one of them cannot be lined up with what the study measured. Those two genotypes carry no figure and
  say why; the person with one of each keeps the figure, because one copy is one copy whichever strand was read.


- **Taken 2026-12-24**, the queue's first module with no holder. Its seed is empty, so every row comes from the
  source studies rather than from a pulled spec.

- **The dementia section's source is read and noted** (pmid-42237039, the European Alzheimer and Dementia
  Biobank's 2026 meta-analysis). Its supplement workbook is cached as text, 25 sheets; Supplementary Table 2
  carries one line per index variant with the effect allele, its frequency, the odds ratio and interval, the
  probability and the heterogeneity. The article body carries no table of leads.

  **The finding that shapes every row here: 128,681 of the cases are cases or proxy cases.** A proxy case is a
  person who reported a parent with dementia, not a person with the diagnosis. That changes what an odds ratio
  means, so every row says it in the reader's own words and carries a `proxy_cases` flag.

- **Seven rows, all tier B** (rs6733839 BIN1, rs10792832 PICALM, rs679515 CR1, rs7232 MS4A6A, rs1532276 CLU,
  rs12151021 ABCA7, rs75932628 TREM2). Tier B and not A because the earlier studies that found these loci share
  samples with this one, which the requirements already rule on. `check rows` 14 computed, 28 ok, 7 rows, no
  rule failure; `check alleles` exit 0; `check quotes` located 12.

  **TREM2's row is the one to read twice.** Its version is carried on about 4 in 1,000 chromosomes and more than
  doubles the odds, so it is the largest effect in the module and almost nobody has two copies; the row says
  that the figure is in practice what one copy does.

- **The module's vocabulary is written**, with one section so far. It records why APOE is not in it: the type
  needs two spots rather than one, a single-spot row would have to hedge both ways, and `antonkulaga/apoe_epsilon`
  reads it properly in production. Every dementia row tells the reader that the strongest inherited factor known
  is not in the section and where it is read, so that a section without it is not read as a section with nothing
  in it.
