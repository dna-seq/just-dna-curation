# Cancer risk: requirements

Draft 1, 2026-12-13, by the curator, from the scout's module plan (`scout/MODULE_IDEAS.md`, v6 row 11, "Cancer risk
(low action)", and its note that cancers "report polygenic risk with little a person can do, so they rank low here").
The scout queue holds no entry for it yet. Anton reads and corrects it; he is not asked to write it. What it lists
under "Decisions" is the author's; each carries the default the work follows until he says otherwise. It follows the
plan-review rules model-reviewer set for the other RM13 drafts (649633018, 649707750, 649707940, 2026-12-13).

## What the module reports

Where the reader's DNA sits on the common, small-effect variants found in genome-wide studies of five cancers. It is
not a test for inherited cancer syndromes: the rare variants of large effect (BRCA1, BRCA2, the Lynch syndrome genes
and others) belong to clinical genetic testing and are not here (Decision 1). Sections:

| Section | Trait | Source GWAS (scout plan; each PMID taken from a search when the trait is curated) |
|---|---|---|
| men | prostate cancer | Conti 2021 |
| men | testicular cancer | Pluta 2021 |
| men | male breast cancer | Maguire 2020 |
| smoking-related | lung cancer | Gorman 2024 |
| smoking-related | head and neck (aerodigestive) cancer | Lesseur 2021 |

Every effect here is small and none is a diagnosis or a forecast: a result says which version of a DNA spot went, on
average, with slightly higher or lower odds of the cancer in the study's participants. Each row says what the study measured
and makes no claim about the reader's lifetime outcome or about lifestyle effect sizes (model-reviewer, 649710043);
a report with no calls gives no reassurance and clears no inherited syndrome.

## Seed list

There is no published version and no seed (`seed/` holds only headers). The rows are written from the source studies,
each study's own genome-wide significant lead variants (P < 5e-8, the independent leads the paper reports), taken from
its tables or supplement, never from memory or the GWAS Catalog alone. Every row is verdict `added`.

- **One independent signal, one row**; a variant reported only as correlated with a lead is not a row; two studies of
  one trait reporting one signal give one row with both studies.
- **Diagnosed cases** only: every source compares diagnosed cases with controls; a proxy or self-report result is
  recorded apart.
- **A variant in two cancers** (the 8q24 region recurs) is one row per release question: the displayed trait is the one
  its section asks about, never chosen by the smaller P across traits; no tier passes between traits; the other is a
  `locus_overlap:` flag.
- **Melanoma** is drafted in `skin_looks` (its Decision 1); it moves here only if Anton decides so there.
- **Sex-specific cancers** (Decision 2): prostate, testicular and male breast cancer rows say they apply to people
  with that organ.

## What counts as evidence

| Tier | Holds when |
|---|---|
| A | a lead of the source GWAS that replicated: in the paper's own independent replication sample (its own criterion, multiplicity included), or genome-wide significant in a later GWAS of the same cancer whose sample is independent of the source's, same allele and direction |
| B | a lead of the source GWAS, genome-wide significant there only |
| C | not genome-wide significant for the cancer (a suggestive lead, a subtype-only or multi-trait signal, a small study's hit): kept in a research queue, not in a release |
| D | contradicted convincingly: the opposite direction, or a well-powered null, in a larger study of the same cancer, after alleles, endpoint, ancestry and cohort overlap are aligned; an underpowered or inconclusive finding is recorded apart, not as D |

- **Replication** is read from the paper first. PRACTICAL, ILCCO and UK Biobank recur across these studies; a later
  GWAS counts only when its sample is not the source's, and an upgrade to A waits while independence is unknown.
- **Subtypes.** A lead found only in one subtype (an aggressive prostate cancer, a histological lung subtype) counts
  for that subtype, said as such, not for the cancer overall.
- **Effect numbers** come from the paper's own table, the table and row named: an odds ratio per allele, confirmed
  from its Methods.
- **Significance labels**: `significant` at P < 5e-8, `suggestive` at P < 1e-5, else `not_significant`.
- **Ancestry is said** on every row (Conti 2021 is multi-ancestry). Strand-ambiguous (A/T, C/G) pairs carry no
  directional claim until resolved.
- **A row is dropped** when its effect allele cannot be resolved on GRCh38.
- **Small studies** (male breast cancer has under 3,000 cases) stay at C at most until an independent study replicates
  them.
- **A predictor score is no evidence** for a row (docs/FORMATS.md).

## What each row carries (for the row format)

- `trait` and `tier` with its cites; `effect_allele`, `effect_size`, `effect_measure` (OR), `effect_unit`,
  `direction`;
- no per-variant weights (`scale: none`, D9): every genotype state `neutral`; direction and tier only, never a sum or a
  count of risk alleles (Decision 3);
- `gene` as in sleep_rhythm_quirks (a label, never a causal claim); `ancestry`; `locus_overlap:`; `also_in:<module>`;
- a verbatim quote (the paper's table row) for every effect claim.

## Order of curation

The last module in the queue (low action, by the scout's ranking).

1. The vocabulary (`vocab.yaml`).
2. First release (D13; amended by model-reviewer's plan review, 649710043, 2026-12-13): prostate cancer only, a pilot
   labelled "Prostate cancer associations in research", its applicability (people with a prostate) explained before
   the rows, an empty report included. Conti 2021 is crosswalked to Wang's Supplementary Table 4 (PMC10841479): across
   prior studies 114 leads remained, 150 changed and 18 fell below threshold. The pilot starts with the retained common
   leads for overall diagnosis, after checking effect allele, ancestry, case definition and PSA detection bias
   (PMC10287565). Reused cohorts never upgrade replication. A replacement lead can tag the same signal: LD and
   conditional results are checked before two leads count separately. The 18 are held pending a power and direction
   review; a loss of significance alone is no contradiction. Subtype-only evidence stays apart. No personal odds, no
   screening recommendation, no clearance of an inherited syndrome. Then stop for Anton's and Livia's reports.
3. Later increments: lung and head and neck cancer, testicular and male breast cancer; replication (A against B)
   cancer by cancer.

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **Rare high-risk genes.** Default: not here; the module's description and every row say it is not a test for
   inherited cancer syndromes. Against it: a reader may expect BRCA in a module called "cancer risk" and read its
   absence as a clear result.
2. **Sex-specific cancers.** The app shows every row to every reader. Default: rows say they apply to people with that
   organ. Against it: a reader without a prostate still sees prostate cancer lines.
3. **No weights.** Default: `scale: none`, direction and tier only (D9). Against it: the app shows no number per
   cancer, where a published polygenic score would give one.
4. **Build it at all, now.** The scout ranks it low action. Default: drafted, curated last. Against it: effort spent
   here is effort not spent on modules a reader can act on.
