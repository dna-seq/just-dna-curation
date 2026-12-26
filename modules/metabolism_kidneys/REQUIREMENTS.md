# Metabolism and kidneys: requirements

Draft 1, 2026-12-13, by the curator, from the scout's module plan (`scout/MODULE_IDEAS.md`, v6 row 10, and its overlap
note: type 2 diabetes, weight and waist, fatty liver, urate and gout, kidney stones; "partial: test diabetes module").
The scout queue holds no entry for it yet. Anton reads and corrects it; he is not asked to write it. What it lists under
"Decisions" is the author's; each carries the default the work follows until he says otherwise. It follows the
plan-review rules model-reviewer set for the other RM13 drafts (649633018, 649707750, 649707940, 2026-12-13).

## What the module reports

Where the reader's DNA sits on blood sugar and type 2 diabetes, body-fat distribution, kidney stones, thyroid hormone
level and a few blood metabolites, each from the largest genome-wide study of that trait the scout found. Blood lipids
stay in `lipidmetabolism`. Sections:

| Section | Trait | Source GWAS (scout plan; each PMID taken from a search when the trait is curated) |
|---|---|---|
| sugar | type 2 diabetes | Vujkovic 2020; Walters 2023 |
| sugar | youth-onset type 2 diabetes | Srinivasan 2021 |
| body | waist-to-hip ratio | Lotta 2018 |
| kidneys | kidney stones | Hao 2023; Cao 2025 (PMID 40216741), its 13 new regions (added 2026-12-25) |
| urate | urate level in the blood | Cho 2024 (PMID 38658550), its 351 cross-ancestry leads (added 2026-12-25) |
| thyroid | thyroid-stimulating hormone (TSH) level | Zhou 2020; Williams 2023 |
| metabolites | eicosanoids | Rhee 2023 (Decision 3) |
| metabolites | blood metabolome | Feofanova 2020 (Decision 3) |
| mitochondria | mitochondrial DNA copy number | Guyatt 2019 (Decision 2) |
| mitochondria | mitochondrial heteroplasmy | Nandakumar 2021 (Decision 2) |

Every common effect is small and none is a diagnosis: a result says which version of a DNA spot went, on average, with
slightly higher or lower odds, or a slightly higher or lower level, in the study's participants. The diabetes rows say
that weight, activity and diet move the risk far more than any spot here and that a blood sugar test, not a DNA file,
says where someone stands; the kidney stone rows give no recurrence, composition or genotype-specific water advice
(model-reviewer, 649709884).

## Seed list

There is no published version and no seed (`seed/` holds only headers). The rows are written from the source studies,
each study's own genome-wide significant lead variants (P < 5e-8, the independent leads the paper reports), taken from
its tables or supplement, never from memory or the GWAS Catalog alone. Every row is verdict `added`.

- **One independent signal, one row**; a variant reported only as correlated with a lead is not a row; two studies of
  one trait reporting one signal give one row with both studies.
- **Diagnosed cases.** A clinical claim needs genome-wide significance in diagnosed cases against controls; a
  self-report or registry-proxy result is recorded apart and its row says what was measured.
- **A variant in two traits** is one row per release question: the displayed trait is the one its section asks about,
  never chosen by the smaller P across traits; no tier passes between traits; the other trait is a `locus_overlap:`
  flag; a variant in another just-dna module (a diabetes or lipid module) is flagged `also_in:<module>`.
- **Not here:** fatty liver, named in the overlap note without a source in the plan, waits for the scout. Gout as a
  diagnosis waits for Major 2024 (PMID 39406924), whose paper is closed: the urate section reports a level and never
  gout (amended 2026-12-25, when the scout's urate source was read).

## What counts as evidence

| Tier | Holds when |
|---|---|
| A | a lead of the source GWAS that replicated: in the paper's own independent replication sample (its own criterion, multiplicity included), or genome-wide significant in a later GWAS of the same trait whose sample is independent of the source's, same allele and direction |
| B | a lead of the source GWAS, genome-wide significant there only |
| C | not genome-wide significant for the trait (a suggestive lead, a multi-trait or proxy signal, a small study's hit): kept in a research queue, not in a release |
| D | contradicted convincingly: the opposite direction, or a well-powered null, in a larger study of the same trait, after alleles, endpoint, ancestry and cohort overlap are aligned; an underpowered or inconclusive finding is recorded apart, not as D |

- **Replication** is read from the paper first. MVP, UK Biobank, DIAGRAM and FinnGen recur; a later GWAS counts only
  when its sample is not the source's, and an upgrade to A waits while independence is unknown.
- **Effect numbers** come from the paper's own table, the table and row named, in the paper's unit (an odds ratio per
  allele for a condition, a beta on the paper's scale for a level), confirmed from its Methods.
- **Significance labels**: `significant` at P < 5e-8, `suggestive` at P < 0.05 (1e-5 until the kidney stones pilot,
  2026-12-25, whose lookups of a lead in a separate group need a label for a nominal result), else `not_significant`. Metabolite
  studies that test many traits use the paper's own multiplicity-corrected threshold where it is stricter.
- **Ancestry is said** on every row (Vujkovic 2020 and Srinivasan 2021 are multi-ancestry). Strand-ambiguous (A/T,
  C/G) pairs carry no directional claim until resolved.
- **A row is dropped** when its effect allele cannot be resolved on GRCh38.
- **Small studies** (under 3,000 cases, as youth-onset diabetes is) stay at C at most until an independent study
  replicates them.
- **A predictor score is no evidence** for a row (docs/FORMATS.md).

## What each row carries (for the row format)

- `trait` and `tier` with its cites; `effect_allele`, `effect_size`, `effect_measure`, `effect_unit`, `direction`;
- no per-variant weights (`scale: none`, D9): every genotype state `neutral`; direction and tier only, never a sum or
  a count of risk alleles (Decision 4);
- `gene` as in sleep_rhythm_quirks (a label, never a causal claim); `ancestry`; `locus_overlap:`; `also_in:<module>`;
- a verbatim quote (the paper's table row) for every effect claim.

## Order of curation

1. The vocabulary (`vocab.yaml`).
2. First release (D13; confirmed and narrowed by model-reviewer's plan review, 649709884, 2026-12-13): a kidney
   stones pilot, labelled as such, starting with the 23 of Hao 2023's 28 novel loci that passed its Japanese
   replication (P < 0.00179, its Table 1). Before tier A: the replication sample is independent, the variant is the
   same (not a proxy), and the effect allele and direction match; a missed replication threshold alone does not
   contradict the discovery. UK Biobank's case ascertainment is checked beside FinnGen's N20 (which includes ureter
   stones). No recurrence, stone-composition or genotype-specific water advice. Then stop for Anton's and Livia's
   reports.
3. Later increments: type 2 diabetes (its diagnosed-case leads; youth-onset and adult kept apart; the existing
   diabetes module's coverage checked before expanding), waist-to-hip ratio, TSH level, then
   the metabolites and mitochondrial traits; replication (A against B) trait by trait.

**Amended 2026-12-25: urate went first.** The scout queued Cho 2024 on 13 December and its text and tables were in the
cache, so the urate section was written before the kidney stones pilot, which stays next. The plan went to the
model-reviewer the same day (654972948). The urate rows give a figure in mg/dl for the effect allele against the other and
never per copy, because the paper states no dosage model; they are tier B throughout, because the paper pools UK Biobank
and the kidney consortium's earlier results and tests none of its leads in a separate group.

**Amended 2026-12-25: what the kidney stones pilot found in the paper.** Hao 2023's Japanese replication validates a
region and never a lead: in every line of its Table 1 the Japanese variant is another one, and those Japanese figures
were derived from a meta-analysis that holds UK Biobank. By the rule above (the same variant, not a proxy) it gives no
row tier A. The paper's second lookup, in the Michigan Genomics Initiative, is of each lead itself in people outside
both pooled collections, and the paper sets no threshold for it. The pilot applies the paper's own 0.05/28 there: two
leads pass and are tier A (rs729761, rs34819316), the other 21 are tier B. The rows give an odds ratio for the effect
allele against the other and never per copy, because the paper states no dosage model. UK Biobank's cases include
self-reported ones, which every row's text says. The plan went to the model-reviewer the same day.

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **Type 2 diabetes beside another diabetes module.** The scout notes a diabetes module on the test registry. Default:
   here, rows flagged `also_in:` that module where they overlap. Against it: a reader with both sees one variant twice.
2. **The mitochondrial traits.** Heteroplasmy is read from mitochondrial sequence reads, which a genotype file does not
   carry; copy number has nuclear GWAS leads. Default: copy number's nuclear leads in a later increment, heteroplasmy
   left out. Against it: the module loses its one mitochondrial curiosity that ties to ageing research.
3. **Metabolome and eicosanoids.** Hundreds of metabolite traits, each a lead or two. Default: a later increment taking
   only metabolites with a plain-language meaning (a named vitamin, amino acid or fatty acid). Against it: a curated
   subset reflects the curator's choice of what is interesting.
4. **No weights.** Default: `scale: none`, direction and tier only (D9). Against it: the app shows no number per trait.
