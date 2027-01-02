# Cognitive and intelligence: curation progress

The curator's order of work for this module, and why that order.

## Done

- **The ancestry sentence in six rows, 2026-12-25 (RM35's last condition).** rs2075650, rs4420638 and rs6857 rest on studies of
  European ancestry only (Lahti 2022 says so; the Archer 2024 lines are its non-Hispanic white ones). rs28399637's finding
  study is the same white subset. rs429358 has one cross-ancestry line, labelled EUR and AFR, and says "most". The KIBRA pooling
  calls its samples "primarily Caucasian", so that row says "most" too.

- **The eight candidate-gene spots, decided 2026-12-23 (RM35).** Each carried one paper and no statistics at
  all: no probability, no effect size, no population anywhere in the module. Each paper is now read, noted with
  verified quotes, and answered. Anton's word on the day was "Just fix it, do whatever you can do without asking
  me" (654304841), so the eight are decided here rather than sent back one by one.

  | Spot | Verdict | Why |
  |---|---|---|
  | KIBRA rs17070145 | kept, tier E | the one real measurement: pooled over 8,909 people, and worth half of one percent of the differences between them |
  | COMT rs4680 | dropped | its cited paper measures elite athlete status, not cognition |
  | ANKK1 rs1800497 | dropped | its cited paper tested this spot and found nothing |
  | FKBP5 rs1360780 | dropped | its citation is a narrative review and measures nothing |
  | SNAP25 rs363050 | dropped | one 2006 family study of 667 people, unrepeated in twenty years |
  | OXTR rs53576 | dropped | a questionnaire about empathy, with no effect size we could read |
  | BDNF rs6265 | dropped | confined to people who already have amyloid, and the direction flips by stage |
  | APOE rs7412 | dropped | a real spot, cited to a paper about how spots travel together; five other modules already curate it |

  **What the catalogue added.** Five of the eight have no genome-wide significant association with anything at
  all, ever, read 2026-12-23: KIBRA, ANKK1, FKBP5, SNAP25 and OXTR. That is not proof of no effect, and no
  verdict rests on it alone; it is said in each row beside the reading of the paper, because intelligence has
  been scanned in millions of people and silence in that setting is worth stating.

  **Two of the drops are findings rather than tidying.** The COMT row told a reader about executive cognition
  and stress resilience under the folklore names warrior and worrier, and cited a meta-analysis of athletes. The
  ANKK1 row claimed dopamine-dependent learning, and the paper it cites tested exactly that spot and reported
  nothing. Both were in production.

- **The module's vocabulary, written the same day.** Its tiers are built for what this module actually holds: a
  candidate-gene finding is not a weaker scan but a different thing, so tier E names it and says the reader is
  told the size, and tier U names a row whose citation measures nothing. No heritability figure is quoted,
  because the only share available answers a different question; the module says that in the reader's own words
  instead.

- **All 24 genome-wide spots now have rows, written 2026-12-23** (32 rows in all). `check rows` passes with
  nothing to fix, `check alleles` exits 0, and the module's notes carry 167 located quotes. What the writing
  found:

  **Two rows reach tier A and thirty do not.** Tier A here asks for the spot to be seen again at genome-wide
  significance in a sample that shares nobody with the first, with the version named both times. Only
  `rs429358` (APOE, memory, Kang 2023 in five American cohorts, repeated by Schoeler 2025 in the UK Biobank)
  and `rs4420638` (Lahti 2022 in European cohorts, repeated by de la Fuente 2021 in the UK Biobank) meet it.
  Everything else rests on scans that share the UK Biobank, so a repeat there is largely the same people seen
  again.

  **`rs429358` is the only spot in the module whose effect a person could notice**: a third of a standard step
  of memory per copy, widening with age, against hundredths of a step everywhere else. It is the spot that
  defines the APOE e4 type, and the row says so, says this module does not measure dementia risk, and says that
  reading APOE in full needs a second spot the module does not carry.

  **Five rows sit within a few hundred thousand bases of APOE** (`rs429358`, `rs2075650`, `rs6857`, `rs4420638`,
  `rs28399637`). They are largely one signal, and each row tells the reader to read the APOE row rather than
  count five findings.

  **`rs28399637` is the module's second wrong citation.** The seed carried it as a schooling result citing
  Kulminski 2022; that paper gives schooling a probability of 0.157, and the figures the catalogue stored are a
  joint statistic of schooling with Alzheimer's disease. The row now rests on Archer 2024's memory scan and
  carries `cited_paper_mismatch`.

  **Three spots are spelt wrongly in the seed**: `rs12448902` (A against C, where every paper measured C
  against G), `rs2726513` (C against G, where the papers measured G against T) and `rs62140599` (A against G,
  where the papers measured A against T). Each row reads the versions the studies read, which is also what
  Ensembl's record for the position carries.

  **`rs34518736` cannot be given a direction at all.** Its two versions are C and G, which swap under a strand
  flip, and they are equally common, so no reading settles which one the study's C was. The row carries
  `strand_unconfirmed`, prints no direction, and says so to the reader; a new flag of that name went into the
  vocabulary with it.

  **`rs73485231` is the only non-European row in the module**, from 1,887 adults of a rural South African
  community, and its version is carried by about 2 in 100 chromosomes outside Africa. Its effect is ten times
  anything else here, which is what a small study looks like rather than a large effect, and the row says that.

  **Three rows can give a direction and no size**, because the papers publish a z score or a share of variance
  and no effect: `rs56116382`, `rs7594645` and, for memory itself, the Lahti results. Those rows say the size
  is not published rather than borrowing one.

  **Archer 2024's sheet never says which version its effect belongs to.** Its column named effect allele
  frequency matches the version it lists first in every case, and the independent studies agree on direction,
  so four rows read it that way and declare the reading in the field where the number sits.

  **The catalogue's sample size for Kang 2023 is not a count of people**: its 60,296 is a count of visits in
  part of the study, where the people number 23,066.

## Next

- **~~The other 24 spots~~, done 2026-12-23.** Formerly: 81 study lines, every one a genome-wide scan with
  a probability recorded and most with an effect size. The scout is fetching and noting their 24 papers
  (654305955); `pmid-30595370` is already in the corpus from big_five. Rows follow the notes.
- **~~The 60 hand-set weights come out~~, done and measured 2026-12-23.** `curate export cognitive_intelligence`
  writes 75 lines and every one of them carries an empty weight; the run names each of the 60 changes, "seed
  0.1268 -> export (none)" and so on. No row of this module carries a weight, and the vocabulary's only weight
  scale computes none, so nothing can put one back by accident.

- **~~`conclusion_lay` is empty on all 96 seed rows~~, and that is the right state, checked 2026-12-23.** The
  field is empty in the exports of bones_joints_pain and statin_response too, both of which passed review on
  rendered reports, so `conclusion` is the field a reader meets. This module's conclusions are written in the
  reader's own words from the start, so there is no specialist text left for a lay field to replace.

- **The ancestry limit belongs in the reader's own words, not an appendix.** Almost every sample behind this
  module is of European ancestry, and on this trait more than any other a reader will carry a number further
  than it goes.
- **No spot in the module is cited by more than one paper.** Nothing here carries independent replication, and
  the module's own text should say so rather than leave a reader to assume otherwise.
- 2026-12-25, the review of 3.0.2 (the curator's sleep_review/cognitive.py): 42 headlines name the letter they count ("Thinking:
  1 C, -0.016 standard steps"); the one-copy texts of rs8056683, rs12150530 and rs56116382 say that most people carry two
  copies. rs8056683 is not turned: these rows carry no effect entry, and a headline may only count the study's own letter.
- 2026-12-26, the hold of 3.0.4: the KIBRA section's name and its heritability note in `vocab.yaml`. The README table follows at the build.

## For the README: heritability figures that replace "not yet found" (written 2026-12-26, for the module seat)

The entries are in `vocab.yaml`; the README table follows at the next build, and `check rows` fails on these lines until it does.
Each figure is quoted in its paper's note in `corpus/`.

| Report section | Genes overall | Who was studied | Source |
|---|---|---|---|
| How long people stayed in education | about 43 %; what twins shared at home explained a further 31 % | 193,518 twins, 16 countries | PMID 32728164 |
| Scores on tests of thinking and reasoning | 81 % up to the age of 65, 54 % from 65 to 85 | twins in Minnesota and Sweden | PMID 7487839 |
| Remembering events | about 36 % for learning and recalling a word list | 573 pairs of men in their fifties | PMID 21463045 |
| Memory for events and the KIBRA gene | the same 36 % | the same men | PMID 21463045 |
| How quickly people answer a simple test | about 48 %; the section still has no rows | Australian twins aged 65 and over | PMID 21617952 |

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported, never how large its effect is. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| A | Found in a very large study of thinking skills and found again in a separate group of people, with the same version of the spot pointing the same way. |
| E | A gene studied by itself, over several groups pooled; its own authors say how little of the differences between people it accounts for, and the report gives that size. |
| B | Found in one very large study of thinking skills, at the strict standard such studies use, and not yet confirmed in a separate group of people. |
| N | Tested against a measure of thinking skills and nothing was found, or a larger study did not see what a smaller one reported. No result in this module has this letter yet. |
| U | No measurement of thinking skills that we could read stands behind it: the source is a review, measures something else, or gives no figure for this spot. |
