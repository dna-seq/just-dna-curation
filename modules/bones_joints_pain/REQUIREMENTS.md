# Bones, joints and pain: requirements

Draft 1, 2026-12-13, by the curator, from the scout's module plan (`scout/MODULE_IDEAS.md`, v6 row 5, and the scout
queue's entries for this module, 2026-12-13). Anton reads and corrects it; he is not asked to write it. What it lists
under "Decisions" is the author's; each carries the default the work follows until he says otherwise.

## What the module reports

Where the reader's DNA sits on common complaints of bones, joints, muscles and pain, and on how the body holds up
with age, each from the largest genome-wide study of that trait the scout found. Sections, one per trait:

| Section | Trait | Source GWAS (scout queue) |
|---|---|---|
| pain | migraine | Choquet 2021, PMID 34294844 |
| pain | multisite chronic pain | Johnston 2019, PMID 31194737 |
| pain | chronic back pain | Stanaway 2025, PMID 39934103 (author correction PMID 40032882); Suri 2018, PMID 30261039 (Decision 1) |
| joints | osteoarthritis | Boer 2021, PMID 34450027 |
| bones | fracture | Morris 2019, PMID 30598549 (its fracture leads only) |
| bones | forearm fracture | Nethander 2023, PMID 37919453 |
| hands | carpal tunnel syndrome | Wiberg 2019, PMID 30833571 |
| hands | trigger finger | Patel 2022, PMID 36043126 |
| hands | Dupuytren disease | Ng 2017, PMID 28886342 |
| ageing | muscle weakness in older people | Jones G 2021, PMID 33510174 |
| ageing | frailty index | Atkins 2021, PMID 34431594 |
| ageing | falling risk | Trajanoska 2020, PMID 32999390 |

Every effect is small and none is a diagnosis: a result says which version of a DNA spot went, on average, with more
or less of a trait in the study's participants. Activity, weight, strength training and injuries matter far more.
Pain, fractures and the hand conditions are health matters: their rows say that a doctor assesses them.

## Seed list

There is no published version and no seed (`seed/` holds only headers). The rows are written from the source
studies, each study's own genome-wide significant lead variants (P < 5e-8, the independent leads the paper reports),
taken from its tables or supplement, never from memory or the GWAS Catalog alone. Every row is verdict `added`.

- **One independent signal, one row.** Each lead the paper calls independent is a row; a variant reported only as
  correlated with a lead is not a row. Two studies of one trait reporting one signal (the two fracture studies, the
  two back pain studies) give one row with both studies.
- **A variant in two traits** (carpal tunnel and trigger finger share loci) is one row with both studies and a
  `locus_overlap:` flag, the row's trait the one with the smaller P, the other trait's studies kept.
- **Fracture** takes Morris 2019's fracture leads, not its bone density loci.
- **Frailty**: six of its variants are already in other just-dna modules; `index/variants.csv` is read first, and such
  a variant is flagged `also_in:<module>`.

## What counts as evidence

| Tier | Holds when |
|---|---|
| A | a lead of the source GWAS that replicated: in the paper's own independent replication sample, or genome-wide significant in a later GWAS of the same trait with a sample independent of the source's, same allele and direction |
| B | a lead of the source GWAS, genome-wide significant there only |
| C | not genome-wide significant for the trait (a suggestive lead the paper lists, a candidate variant) |
| D | contradicted: the opposite direction, or null, in a larger study of the same trait |

No tier S unless a source reports an effect of OR ≥ 2 per allele, robustly replicated (Dupuytren disease has some of
the larger common effects; its rows are checked for it).

- **Replication** is read from the paper first (its replication cohort and table): P < 0.05 with the same allele and
  direction in a cohort independent of the discovery sample. A later GWAS counts only when its sample is not the
  source's. Most sources here are UK Biobank, so a later UK Biobank analysis is never a replication (the scout notes
  this for Johnston 2021's sex-stratified follow-up); the row says which cohorts it shares.
- **Effect numbers** come from the paper's own table, the table and row named; the unit is the paper's (an odds ratio
  per allele for a condition, a beta on the paper's scale for a score), confirmed from its Methods.
- **Significance labels**: `significant` at P < 5e-8, `suggestive` at P < 1e-5, else `not_significant`.
- **Sex-specific loci** (migraine, multisite pain) carry the sex they were found in, and their text says so.
- **A row is dropped** when its effect allele cannot be resolved on GRCh38 (the source's pair is not the record's).
  An A/T or C/G pair at a frequency between 0.4 and 0.6 is kept with `strand_unconfirmed`, as in sleep_rhythm_quirks.
- **A predictor score is no evidence** for a row (docs/FORMATS.md).

## What each row carries (for the row format)

- `trait` (one of the section traits) and `tier` with its cites;
- `effect_allele`, `effect_size`, `effect_measure` (OR or beta), `effect_unit`, `direction`, from the source;
- no per-variant weights (`scale: none`, D9): the report shows direction and tier, never a sum (Decision 2).
  **A genotype still carries a state** — `risk`, `protective` or `neutral`. The first draft of this line said every
  state is `neutral`, which conflated two different things: weightlessness is what keeps the report from summing
  spots, while the state is what lets it draw the risk-to-protection picture Anton asked for (2026-12-13, "in a
  protective-risk scale we want to see something visual"). Written as `neutral_tiers: []` in the vocabulary, with
  the `none` scale doing the weightlessness. Changed by the curator on 2026-12-21, with the osteoarthritis rows;
- `gene` as in sleep_rhythm_quirks (the paper's gene, else the VEP gene, else the nearest protein-coding gene; a label,
  never a causal claim);
- `ancestry`; `locus_overlap:` and `also_in:<module>` where they apply;
- a verbatim quote (the paper's table row) for every effect claim.

## Order of curation

1. The vocabulary (`vocab.yaml`): traits, tiers, flags.
2. One trait at a time, largest study first: osteoarthritis, back pain, migraine, fracture, forearm fracture,
   multisite pain, carpal tunnel, Dupuytren, trigger finger, muscle weakness, frailty, falling. Each source's lead
   table read once into its note, the rows generated from it and checked by `curate check`, a sample reviewed by a
   second model.
3. Replication (A against B), trait by trait, from each paper's replication table, then from later GWAS.

## Settled while curating

- **A finding whose direction the source contradicts itself about is not written at all.** Smith 2023's one
  genome-wide result for falling has a table and a sentence that disagree about which letter raises the risk,
  and the frequency column settles neither. No row guesses, no row averages, and the trait goes without a
  section until a source gives it in a form that can be oriented. Settled 2026-12-22.

- **A heritability figure for a near-neighbour measure is named as that, never as the section's own.** Jones
  2021 reports 4.4 % from common spots for gripping weakly and quotes 48 % to 55 % from twins for grip strength
  as a number, and says the two are different things. The vocabulary carries both, the twin figure under its own
  trait name with the difference written out. Settled 2026-12-22 while writing the muscle weakness section.

- **Where a paper's two tables point opposite ways about one variant, the row reports the discovery figure and
  is not called replicated.** Patel 2022 gives the Finnish odds for rs4244811 as 0.90 against a discovery figure
  of 1.17 in one table, and marks the same variant as moving the same way in both samples in the next. Neither
  is averaged and neither is dropped: the row carries the discovery figure, states the conflict, and stays tier
  B. Settled 2026-12-22 while writing the trigger finger section.
- **A decimal point printed as a middle dot defeats the heritability check.** Lancet journals write 0·8%, and
  `curate check rows` reads the figures out of a quote with a plain number reader, so it finds no 0.8 and
  reports the vocabulary entry as unprinted. The entry stays true and the failure is reported to whoever owns
  the checker; no figure is bent to make a check pass. Settled 2026-12-22.

- **A study's own significance threshold is the one that decides its rows.** Morris 2019 estimated a threshold
  of 6.6e-09 for the UK Biobank rather than taking the usual 5e-08, and one of its fourteen fracture signals
  meets that threshold only in the conditional analysis. That row reports the conditional pair and says so;
  this module does not promote a variant on the looser threshold the paper declined to use. Settled
  2026-12-22 while writing the fracture section.
- **A replication that this module calls suggestive is still a replication**, where the paper's own design makes
  it one. The weakest of Morris 2019's fourteen replications has a p-value of 1.54e-07, above this module's bound
  for significance and far below any threshold allowing for fourteen tests. The study entry is marked suggestive,
  the tier stays A, and the row carries both facts rather than one of them.
- **Where a paper counts the same thing twice and gets two answers, the table wins and the note records both.**
  Morris 2019 gives 373,611 controls in its text and 373,661 in the table every row is written from.

- **Dupuytren's source is Riesmeijer 2024** (PMID 38172110), not Ng 2017: 11,320 cases to Ng's smaller British
  sample, which sits inside it. Settled 2026-12-22 while writing the section.
- **A replication threshold the source sets for itself is recorded, not substituted.** Riesmeijer 2024 looks its
  85 variants up in FinnGen and counts one replicated only below a p-value that allows for all 85 lookups. This
  module's own rule for tier A is a p-value below 0.05 with the same allele and direction, which is looser. Both
  are kept: a row that meets this module's rule is tier A, and a row that also meets the paper's own threshold
  carries `replicated_strictly`, so a later reader can take either set without the paper being read again.
- **Where two tables of one paper disagree, the row says so and the disagreement is not averaged.** Riesmeijer
  2024 prints the effect allele of two variants as complementary letters in its two tables, and prints an odds
  ratio for a third that cannot go with its own p-value. The first two are written from the table that prints
  both alleles, flagged `allele_spelled_on_other_strand`; the third, rs11126214, has no row, and the note says
  why.

- **Osteoarthritis's source is Hatzikotoulas 2025** (PMID 40205036), not Boer 2021: 489,975 cases to Boer's
  826,690 individuals, and Boer's cohorts are inside it. Three sections — any joint, hip, knee — one row per
  independent signal, 292 rows. Settled 2026-12-20 with the lead and the model-reviewer.
- **The surgery endpoints are out of scope.** Total hip, total knee and total joint replacement count who had an
  operation, which depends on a health system as much as on a joint. Hip-and-or-knee is left out as well, because
  it would double-count the two joint sections. All four go to the research queue.
- **No osteoarthritis row is tier A.** The source is one meta-analysis with no replication sample, and the earlier
  scans that first reported many of its loci are among its 87 datasets, so under the replication rule above they
  do not replicate it. The tier table is unchanged; nothing in this source reaches A.
- **Heritability comes from a twin study, not from the source.** Hatzikotoulas 2025 reports no figure for a whole
  trait. Hip 28 % (15-40) and knee 37 % (28-48) from MacGregor 2009, said as twin estimates of everything
  inherited; osteoarthritis at any joint carries no figure, with the reason in the vocabulary.
- **Rows are oriented on the allele the source prints.** Not on the less common European allele: the odds ratio is
  from a multi-ancestry meta-analysis, a European frequency would come from Ensembl, and `curate check alleles`
  checks rows against Ensembl, so orienting by it would fill a value from the source that checks it.
- **Chronic back pain's source is Stanaway 2025** (PMID 39934103): 553,601 participants of the Million Veteran
  Program, chronic back pain defined from health records as two or more back pain codes at least 90 days apart.
  One section, one row per locus lead, 85 rows for its 87 loci (two of the loci already had osteoarthritis rows
  in this module and carry the back pain finding there).
- **Back pain rows can be tier A, and 55 of the 85 are.** This source has its own independent, non-overlapping
  replication sample, so the tier table's A applies. 57 of the locus leads replicated at p < 0.05; 55 of them
  have a back pain row of their own and the remaining two are the loci recorded on their osteoarthritis rows.
  The 25 that also cleared the stricter threshold say so with a flag, and the other 30 rows are tier B.
- **A locus is called new or known only where the paper and its own supplement agree.** They disagree about
  exactly one, rs2298526, whose prior report the authors themselves query; that row calls it neither.
- **Every back pain conclusion says who was studied.** About 91 % of the participants are men and all are United
  States veterans, which bears on how far the finding carries; no row leaves it out.
- **Carpal tunnel syndrome's source is Skuladottir 2022** (PMID 35332129): 48,843 cases and 1,190,837 controls
  from Iceland, the United Kingdom, Denmark and Finland. Wiberg 2019 is a quarter the size and its data sit inside
  it, so it is neither a source nor a replication. Settled 2026-12-22.
- **A second signal at a locus gets its own row**, where the source's conditional analysis keeps it significant
  once the locus's first variant is allowed for; the row says so with the `secondary_signal` flag.
- **No carpal tunnel row is tier A**, for the same reason as osteoarthritis: one meta-analysis, no replication
  sample, and the earlier study inside it.
- **Migraine's source is Hautakangas 2022** (PMID 35115687), the largest published migraine study: 102,084 cases
  and 771,257 controls, all of European ancestry, 123 independent risk loci. Choquet 2021 is smaller and shares the
  UK Biobank with it, so it is neither a source nor a replication. Settled 2026-12-22.
- **Migraine replication comes from a second paper, read only for that.** Gasperi 2026 (PMID 41420111) is a
  migraine study in more than 433,000 United States veterans whose sample did not contribute to Hautakangas 2022.
  It looks up earlier migraine variants in its own data and prints a p-value for each, with no allele and no
  effect, so direction can be checked only for the three leads that are also its own lead variants. Those three
  are tier A; the rest are tier B and say what the veterans study found.
- **No migraine row calls a locus new or known.** The paper counts 86 new and 37 known but prints the count as a
  total, not against each lead. The 16 leads that are themselves a previously reported migraine variant say so.
- **Two migraine leads get no row.** rs200314499 and rs56019088 are insertion and deletion variants whose alleles
  the paper writes as `I` and `D`; our format needs the sequence, and deciding which sequence each letter stands
  for would be our inference, not the paper's.

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **Back pain's source.** The DNA Complete report rests on Suri 2018 (three loci); Stanaway 2025 is far larger, with
   67 new loci. Default: Stanaway 2025 is the source, Suri 2018's loci rows only where Stanaway reports them too, citing
   both. Against it: the module departs from the report it was planned from, and back pain grows from four spots to
   about seventy.
2. **No weights.** Default: `scale: none`, direction and tier only (D9). Against it: the app shows no number per
   trait.
3. **Ageing traits here or in a longevity module.** Muscle weakness, frailty and falling are traits of ageing.
   Default: here, as the scout grouped them, flagged `also_in:` where a variant is in a longevity module. Against it:
   a reader looking for ageing finds them under bones.
