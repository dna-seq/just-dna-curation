# Brain ageing: curation progress

The curator's order of work for this module, and why that order.

## Next

- **Parkinson's first, 38 rows from Nalls 2019** (PMID 31701892). The article is cached and its Table 1 prints the 38 new
  signals in full, with the effect allele, odds ratio, interval and probability. No corpus note and no row exists yet.
  - **Cases are mixed**: 37,688 cases, some of whom reported the diagnosis themselves, and 18,618 people with a parent, brother,
    sister or child who has it. Rows carry `proxy_cases`, as the dementia rows do.
  - **FinnGen R12 checks them in 5,861 people with a register diagnosis**, read from the full file `finngen_R12_G6_PARKINSON.gz`. Of
    38 places it holds 36: 32 point the same way, 11 of them at P < 0.05, and 4 point the other way (rs2042477, rs55961674,
    rs11950533, rs2904880), none of those 4 near significance. rs11578699 and rs3742785 have no record.
  - **FinnGen's web service leaves out weak results.** `/api/variant` gave figures for those 11 alone, so agreement looked
    complete. The full file is the source, never that page.
  - **No tier A yet.** Nalls 2019 includes a Finnish Parkinson's study, and whether its patients are in FinnGen too is unknown.
  - **The other 52 signals wait for Supplementary Table S2.** The publisher and PMC serve only the PDF, which describes the
    table without holding it. The GWAS Catalog lists 107 variants for this paper where the paper keeps 90.
- **Brain structure: PMID 39433889** (Nature Genetics 2024), volumes of the whole head and nine deep structures in 74,898
  Europeans, 254 independent signals. The article is cached; the lead tables are in its workbook. On 2026-12-25 Springer's
  whole site answered 503, Europe PMC would not serve the file and PMC asked for a reCAPTCHA. Try
  `41588_2024_1951_MOESM3_ESM.xlsx` on static-content.springer.com again; the file's number is a guess.
- **Kim 2024** (PMID 38155330, Parkinson's, several ancestries): the fetch timed out during the same outage. Try again.
- **A heritability figure for the dementia section.** The source scan measures none, so the vocabulary says so
  rather than quoting a number from a study this module does not cite.

## Done

- **The epilepsy section is written, 24 rows**, four for epilepsy of any kind and twenty for generalised
  epilepsy. Thirteen are tier A and eleven tier B.

  **The places and the figures come from different studies, on purpose.** The 2023 consortium scan found the
  places and publishes no effect size at all: it weighted each contributing study by how many people it had
  rather than by how large the effect was, and the summary statistics the authors deposited say so in their own
  metadata. Each row's odds ratio therefore comes from FinnGen's public results, measured in people who took no
  part in finding the place, which also means the figure is not inflated by the search that found it. Every row
  says which letter each figure is counted for, whether the figure had to be turned over to the paper's letter,
  that it was measured in Finland alone, and that the diagnosis came from health registers.

  **Tier A is FinnGen agreeing**: the same direction at a probability under 0.05, which is a place seen again
  outside the scan that found it. Tier B is a place that rests on the scan.

  **Six places are left out and the corpus note says why**: one FinnGen's quality control dropped, one where the
  two sources disagree so far on the frequency that which version each means is unknown, and four found in
  childhood absence or juvenile myoclonic epilepsy, for which FinnGen measures no matching endpoint.

  `check rows`, `check alleles` and `check quotes` all pass on 174 rows, with 306 quotes located.

- **The three kinds of clot-caused stroke have sections of their own, 16 rows.** The paper scanned stroke by where
  the clot came from, and those leads are now written: six in the brain's smallest vessels, six from a clot that
  travelled from the heart, three from a furred-up large artery, and one more in the main stroke section, found in
  people followed from the start rather than asked afterwards. Eleven are tier A, two tier B and three tier C.
  `check rows`, `check alleles` and `check quotes` all pass on 150 rows, with 224 quotes located.

  **One identifier in the paper is wrong and the row says so.** Supplementary Table 4A prints the ZFHX3 lead as
  rs235917, which is a spot on chromosome 1 rather than the place the table describes. Supplementary Table 14
  names the same position with the same two letters as rs2359171, in that gene, and that is what the row carries.

- **The stroke section's general leads are written, 44 rows** from GIGASTROKE 2022 (pmid-36180795): every lead of
  its main analysis whose outcome was any stroke or ischaemic stroke of any kind. Twenty-six are tier A, thirteen
  tier B and five tier C, read off the confidence class the paper itself prints for each place, which is the first
  section in this module able to carry a tier A at all.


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
