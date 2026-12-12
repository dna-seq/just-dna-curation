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
- no per-variant weights (`scale: none`, D9): every genotype state `neutral`; the report shows direction and tier,
  never a sum (Decision 2);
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
