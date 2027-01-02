# Brain ageing: curation progress

The curator's order of work for this module, and why that order.

## Next

- **Done 2026-12-26, three points of the review of 0.1.1 that did not hold it (655131814;
  `curator-scripts/brain_review2/review_0_1_1c.py`).** Every stroke text says what the separate set of 89,084 people
  found, read from the "External replication" column of each row's own Supplementary Table 14 line: seen again, seen
  again weakly, or not seen again. The paper's "high confidence" can rest on the check inside the discovery data, so
  the letter alone did not say it; every tier A row does have the external test. The 15 rows on one kind of stroke say
  that the repeat counted stroke in general (pmid-36180795#q130). The 24 epilepsy rows warn that some Finnish patients
  may be in both the scan and FinnGen; the note's "took no part" is corrected (pmid-37653029#q26, q27), and the tiers
  stand because those cohorts are a small part of the scan. Two mirror-letter epilepsy texts (rs2905552) carry no
  figure and so no warning.
- **The second page review of 0.1.0 (cohort_pages_2100/review_brain), the curator's points, done 2026-12-25**
  (`curator-scripts/brain_review2/turn.py` and `rest.py`).
  **24 rows turned to the less common version** (14 Parkinson's, 10 stroke): every row whose text said "most people
  carry two copies" of the counted version. The module seat's default was the lipids line, 88 % and over, which would
  have turned 4 and left 20 headlines pointing against their own text; the line used is the one our own sentence
  draws, and those rows' counted version was on 72 to 97 % of chromosomes. Each carries `oriented_from`, the size is
  the table's turned over (1/0.80 = 1.25) with its interval, and the study line keeps the table's own letter and
  figure. The lead may still rule another line; the script turns rows one way only, so say before rerunning it.
  **rs60401382 (HTRA1) is tier B.** Its "HIGH" in Supplementary Table 14 carries the mark for inherited single-gene
  stroke; external replication is FALSE. **A "confidence" column is read with its footnote before a tier rests on
  it**: the other 36 stroke rows at tier A have external replication TRUE (the reviewer's count, not rechecked here).
  **Dementia's proxy cases** reported a parent or a sibling, as the Methods say (a new quote in the paper's note);
  270 texts, 90 study cells and 90 reasons said a parent alone.
  Also: two mirror-letter rows' same-letter texts, "lists no result for this spot" in six texts, and tier B's meaning
  in `vocab.yaml`, which said "no repeat" while 12 of the 15 stroke rows at B had a weak one.

- Done 2026-12-25: the 13 tier A epilepsy rows say "each copy" for the Finnish figure, after the lead's check change (def5f9467).
- Done 2026-12-25 (curator-scripts/brain_review/review_0_1_0b.py), from the first page review (module seat 655030707): four
  unflagged mirror-letter spots say in the row what settles the letter; no text speaks about the row; FinnGen is introduced.
  rs5011439 is flagged on a stated 0.396 although the European reference reads 0.41 for the same letter: the flag could be
  lifted on the same evidence, left for the model-reviewer.
- **Parkinson's, the other 52 signals of Nalls 2019**: they wait for Supplementary Table S2. The publisher and PMC serve only the PDF,
  which describes the table without holding it. The GWAS Catalog lists 107 variants for this paper where the paper keeps 90, so it is no
  stand-in.
- **Parkinson's, an upgrade to tier A** for the 11 spots FinnGen release 12 agrees with at P < 0.05 still waits. Kim 2024 tested for people
  shared between Nalls 2019 and FinnGen and found none, but for release 4 only (1,587 cases, against 5,861 in release 12). Read at the
  same 38 spots, release 4 is too small to confirm any: 26 point the same way, 11 the other, one has no record.
- **Brain structure: PMID 39433889** (Nature Genetics 2024), volumes of the whole head and nine deep structures in 74,898
  Europeans, 254 independent signals. The article is cached; the lead tables are in its workbook. On 2026-12-25 Springer's
  whole site answered 503, Europe PMC would not serve the file and PMC asked for a reCAPTCHA. Try
  `41588_2024_1951_MOESM3_ESM.xlsx` on static-content.springer.com again; the file's number is a guess.
- **Kim 2024's 66 known loci** (PMID 38155330) are in its Supplementary Tables 2 to 5, which nothing serves yet.
- **A heritability figure for the dementia section.** The source scan measures none, so the vocabulary says so
  rather than quoting a number from a study this module does not cite.

## Done

- 2026-12-25: the 11 tier B epilepsy rows corrected on the lead's reading (654982260). Direction from the scan's Z score, no effect entry and no figure in the headline, the Finnish result said in words. Two had told the reader the opposite of the scan. A database record cannot be a study line, so the Finnish numbers stay in each row's verdict.
- **The nine tier C rows are `dropped`** (2026-12-25): rs113916171, rs114798023, rs1487504, rs1973765, rs4298492, rs73852583, rs2405068,
  rs2738158 and rs141749679. The exporter leaves out only a dropped row, so a verdict reason that said "kept out of the report" kept
  nothing out. 212 spots remain. A tier C row added later is `dropped` from the start.

- **Nine more Parkinson's rows, from Kim 2024's Table 2** (2026-12-25, corpus/pmid-38155330.md), all tier B with `proxy_cases`. Its other three
  new loci (IRS2, MYLK2, USP25) differ between ancestries and have no single figure to give a reader, so they make no row. The odds
  ratios are worked out from the log odds the table prints.

- **The Parkinson's section is written, 38 rows** (2026-12-25), from Nalls 2019's Table 1 (corpus/pmid-31701892.md), all tier B with
  `proxy_cases`. rs6658353 (C/G at 0.50) carries `strand_unconfirmed`. FinnGen R12's full file was read at each spot
  (corpus/db-finngen-r12.md): 32 of 36 point the same way, 11 of them at P < 0.05; rs2042477, rs55961674, rs11950533 and rs2904880 point the
  other way, none of them near significance; rs11578699 and rs3742785 have no record. FinnGen's web service leaves weak results
  out, so the full file is the source. The module's README does not have the section yet: that file is the module seat's.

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

## For the README: how common is it (written 2026-12-26, for the module seat)

Every figure is quoted in its paper's note in `corpus/`. The three kinds of stroke have no lifetime share, only new cases in a year (scout/leads/how-common.tsv). No row for: Stroke from a clot that travelled from the heart, which an irregular heartbeat can throw; Stroke from a furred-up large artery: a clot on a narrowed vessel in the neck or head; Stroke in one of the brain's smallest vessels, which leaves a small deep scar.
Nothing may multiply a percentage by an odds ratio (docs/ROADMAP.md, the item on this table).

| Report section | How common | Population | Source |
|---|---|---|---|
| Dementia: common spots, not counting the APOE gene | about 42 in 100, from age 55 to 95 | United States; more in women | PMID 39806070 |
| Stroke: a blood clot or a bleed that cuts the brain's blood supply | about 25 in 100 women and 25 in 100 men, from age 25 on | worldwide, 2016; 18 in 100 by a clot and 8 in 100 by a bleed | PMID 30575491 |
| Epilepsy of any kind: repeated seizures a doctor diagnoses | about 8 in 1,000 have had it, 6 in 1,000 have it now | worldwide | PMID 27986877 |
| Generalised epilepsy: seizures that take in the whole brain from the start | 1 to 3 in 1,000 adults | the Danish island of Funen | PMID 31838768 |
| Parkinson's disease: common spots | 5 to 6 in 100 women and 6 to 7 in 100 men, from age 45 on | France, 2010; male doctors in the United States | PMID 30145805, PMID 19188574 |

## For the README: heritability figures that replace "not yet found" (written 2026-12-26, for the module seat)

The entries are in `vocab.yaml`; the README table follows at the next build, and `check rows` fails on these lines until it does.
Each figure is quoted in its paper's note in `corpus/`.

| Report section | Genes overall | Who was studied | Source |
|---|---|---|---|
| Parkinson's disease: common spots | 27 to 34 % | twins in the United States and Sweden | PMID 30786044, PMID 21482443 |
| Epilepsy of any kind: repeated seizures a doctor diagnoses | 70 to 88 % | Danish twins, two studies | PMID 11325572, PMID 12948623 |
| Stroke: a blood clot or a bleed that cuts the brain's blood supply | 17 to 32 %; the higher figure is for dying of a stroke | Danish twins | PMID 11872902 |

Dementia and the three kinds of stroke stay "not yet found", now with a related figure in the reason (Alzheimer's with the APOE gene, furring of the neck
arteries, atrial fibrillation, damage to the white matter): a related figure never goes in the table's own column. Generalised epilepsy has no share either;
among Danish twins both had it in 65 % of identical and 12 % of other pairs (pmid-12948623#q2).

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported, never how large its effect is. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. |
| B | Found in one very large study at the strict standard such studies use; a check in a separate group of people was not made, or pointed the same way without being strong enough to confirm it. |
| C | Reported, but below the strict standard that large studies use: a weaker signal, one seen only in people whose parent had the illness, or a small study's finding. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |

## The gene a spot most likely acts on (2027-01-02)

Most spots here sit beside a gene and not inside one, and the row's gene is the label its paper prints. For every row whose text says "in or beside", Open Targets was asked which gene the spot most likely acts on (its public service, data version 26.09). A row counts as clear when every finding of the row's own trait at that place puts the same gene first, and every such score is at least 0.5.

| Answer | Rows | What happened to the text |
|---|---|---|
| Clear, and the gene the row names | 71 | all gained the sentence |
| Clear, and another gene | 19 | read one by one: 4 gained the sentence with the predicted gene, 15 keep their text |
| One gene first, but a score under 0.5 | 41 | text kept |
| The findings name different genes | 22 | text kept |
| No finding of the row's own trait | 50 | text kept |
| The place is not held there | 17 | text kept |

So 75 of 220 rows, 225 results, now say after their first sentence: "The gene it most likely acts on is X. This is a prediction from the region and was not tested in an experiment." Each of those rows' `verdict_reason` names the data version, the number of findings and the scores. No evidence letter moved, and no `gene` field moved.

The four that name another gene: SLC26A1 for an Alzheimer's spot labelled IDUA (six findings), SERPINF2 for one labelled WDR81, FCER1G for one labelled ADAMTS4, and AZI2 for a Parkinson's spot whose label is no protein-coding gene. Among the 15 kept is the stroke spot labelled HDAC9: all 27 findings put TWIST1 first, but experiments in the literature point to HDAC9 there as well, so the region is contested and the text stays. The rest have low scores or a single finding against a protein-coding gene of ours.

**Agreement is not proof.** The score counts the distance from the spot to the gene among its inputs, so it leans towards the nearest gene, which most of our labels are too.

### For the README (for the module seat)

> Some results name "the gene it most likely acts on". That is a prediction by Open Targets, a public database, from everything known about the region. No experiment tested it, and it can be wrong.
