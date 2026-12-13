# Immune and inflammation: requirements

Draft 1, 2026-12-13, by the curator, from the scout's module plan (`scout/MODULE_IDEAS.md`, v6 row 8, and its overlap
notes: rheumatoid arthritis, lupus, thyroid, asthma, hay fever, myasthenia, biliary cholangitis; new). The scout queue
holds no entry for it yet. Anton reads and corrects it; he is not asked to write it. What it lists under "Decisions" is
the author's; each carries the default the work follows until he says otherwise. It follows the plan-review rules
model-reviewer set for the other RM13 drafts (649633018, 649707750, 649707940, 2026-12-13).

## What the module reports

Where the reader's DNA sits on common autoimmune conditions, on lung and airway inflammation, on severe infection and
on blood levels of inflammatory proteins, each from the largest genome-wide study of that trait the scout found.
Sections:

| Section | Trait | Source GWAS (scout plan; each PMID taken from a search when the trait is curated) |
|---|---|---|
| autoimmune | autoimmune thyroid disease | Saevarsdottir 2020 |
| autoimmune | rheumatoid arthritis | Ishigaki 2022 |
| autoimmune | systemic lupus erythematosus | Wang 2021 |
| autoimmune | type 1 diabetes | Chiou 2021 |
| autoimmune | IgA nephropathy | Kiryluk 2023 |
| autoimmune | Addison's disease | Eriksson 2021 |
| autoimmune | myasthenia gravis | Chia 2022 |
| autoimmune | pernicious anaemia | Laisk 2021 |
| airways and lungs | asthma and COPD overlap | John 2021 |
| airways and lungs | upper respiratory infections | Saarentaus 2023 |
| airways and lungs | idiopathic pulmonary fibrosis | Partanen 2022 |
| infection | critical COVID-19 | Pairo-Castineira 2020; 2023 (Decision 3) |
| inflammation | inflammatory proteins in blood | Hillary 2020 |
| inflammation | IL-18 and S100B levels | Wang 2020 |

Every common effect is small and none is a diagnosis: a result says which version of a DNA spot went, on average, with
slightly higher or lower odds, or a slightly higher or lower protein level, in the study's participants. The condition
rows say that most carriers of any of these versions never develop the condition, and carry no prompt to get tested
(model-reviewer, 649709873).

## Seed list

There is no published version and no seed (`seed/` holds only headers). The rows are written from the source studies,
each study's own genome-wide significant lead variants (P < 5e-8, the independent leads the paper reports), taken from
its tables or supplement, never from memory or the GWAS Catalog alone. Every row is verdict `added`.

- **One independent signal, one row**; a variant reported only as correlated with a lead is not a row; two studies of
  one trait reporting one signal give one row with both studies.
- **Diagnosed cases.** A clinical claim needs genome-wide significance in diagnosed cases against controls; a
  self-report or registry-proxy result is recorded apart and its row says what was measured.
- **The HLA region** (chromosome 6, the MHC as the source paper bounds it) carries the strongest autoimmune signals;
  its leads are rows only as the SNP the paper reports, flagged `hla_region`, and their text says that HLA types are
  read better by direct typing (Decision 1).
- **A variant in two traits** (autoimmune conditions share many spots) is one row per release question: the displayed
  trait is the one its section asks about, never chosen by the smaller P across traits; no tier passes between traits;
  the other trait is a `locus_overlap:` flag.
- **Not here:** celiac disease, hay fever and primary biliary cholangitis, named in the overlap notes but without a
  source in the plan, wait for the scout.

## What counts as evidence

| Tier | Holds when |
|---|---|
| A | a lead of the source GWAS that replicated: in the paper's own independent replication sample (its own criterion, multiplicity included), or genome-wide significant in a later GWAS of the same trait whose sample is independent of the source's, same allele and direction |
| B | a lead of the source GWAS, genome-wide significant there only |
| C | not genome-wide significant for the trait (a suggestive lead, a multi-trait or proxy signal, a small study's hit): kept in a research queue, not in a release |
| D | contradicted convincingly: the opposite direction, or a well-powered null, in a larger study of the same trait, after alleles, endpoint, ancestry and cohort overlap are aligned; an underpowered or inconclusive finding is recorded apart, not as D |

- **Replication** is read from the paper first. UK Biobank, FinnGen, deCODE and the large disease consortia recur; a
  later GWAS counts only when its sample is not the source's, and an upgrade to A waits while independence is unknown.
- **Effect numbers** come from the paper's own table, the table and row named, in the paper's unit (an odds ratio per
  allele for a condition, a beta on the paper's scale for a protein level), confirmed from its Methods.
- **Significance labels**: `significant` at P < 5e-8, `suggestive` at P < 1e-5, else `not_significant`. Protein
  studies that test many proteins use the paper's own multiplicity-corrected threshold where it is stricter.
- **Ancestry is said** on every row (Ishigaki 2022 and Wang 2021 are multi-ancestry; a lead from one ancestry says so).
  Strand-ambiguous (A/T, C/G) pairs carry no directional claim until resolved.
- **A row is dropped** when its effect allele cannot be resolved on GRCh38.
- **Small studies** (under 3,000 cases, as Addison's and myasthenia studies are) stay at C at most until an independent
  study replicates them.
- **A predictor score is no evidence** for a row (docs/FORMATS.md).

## What each row carries (for the row format)

- `trait` and `tier` with its cites; `effect_allele`, `effect_size`, `effect_measure`, `effect_unit`, `direction`;
- no per-variant weights (`scale: none`, D9): every genotype state `neutral`; direction and tier only, never a sum or
  a count of risk alleles (Decision 4);
- `gene` as in sleep_rhythm_quirks (a label, never a causal claim); `ancestry`; `locus_overlap:`; `hla_region`;
  `also_in:<module>`;
- a verbatim quote (the paper's table row) for every effect claim.

## Order of curation

1. The vocabulary (`vocab.yaml`).
2. First release (D13; conditional, by model-reviewer's plan review, 649709873, 2026-12-13): an autoimmune thyroid
   disease pilot outside the HLA region, labelled as a pilot; then stop for Anton's and Livia's reports before
   expanding. Saevarsdottir 2020 (PMID 32581359) is checked against its expanded study (PMC11233504); the Icelandic
   and UK cohorts recur in both, so one never replicates the other. Its inclusion by prescription is accounted for
   apart: a diagnosed-case claim needs a diagnosis-only estimate with its own genome-wide result, else the claim is
   held. The MHC bounds and genome build are recorded. No subtype, TSH, other autoimmune condition or HLA type is
   inferred from a pooled association. The omitted HLA coverage is explained even in an empty report.
3. Later increments: rheumatoid arthritis, type 1 diabetes and lupus, then the airway traits, the protein levels, the
   rarer conditions; replication (A against B) trait by trait.

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **The HLA region.** Default: its leads are rows as the reported SNP, flagged, with the direct-typing caveat, after
   the pilot. Against it: a tag SNP stands in for an HLA type imperfectly, and it differs between ancestries.
2. **Type 1 diabetes here or in metabolism_kidneys.** Default: here, as an autoimmune condition. Against it: readers
   may look for it beside type 2 diabetes.
3. **Critical COVID-19.** Default: included as a later curiosity, its text saying that vaccination and age matter far
   more. Against it: a pandemic-era trait may read as dated or alarming.
4. **No weights.** Default: `scale: none`, direction and tier only (D9). Against it: the app shows no number per trait.
