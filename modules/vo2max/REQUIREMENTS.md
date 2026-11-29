# VO2max / Athletic Performance: requirements

Draft 1, 2026-11-29, by the curator, from the module's 2.0 rebuild (`spec/README.md` and the `weighting:` block of
`spec/module_spec.yaml`). Anton reads and corrects it; he is not asked to write it. Where this draft and the rebuild
README disagree, the README is the source and this file is the bug.

The curator reads it whole before the first row. What it lists under "Decisions" is the author's; each carries the
default the work follows until he says otherwise.

## What the module reports

Spots in the reader's DNA linked to cardiorespiratory fitness (how much oxygen the body can use in hard exercise,
VO2max) and, in the original rows, to how much VO2max improves with training. Every effect is small: training, age,
sex and body composition matter far more, the whole 160-variant instrument explained about 1 % of fitness variance,
and candidate-gene evidence does not support talent identification or training prescription (PMID 42931598).
Nothing is a diagnosis.

## Seed list

The 152 variants (456 genotype rows) of the 2.0 rebuild, by the README's selection rule:

| Group | Variants | Source |
|---|---|---|
| A, fitness GWAS leads | 14 | Cai 2023, PMID 37400433, Suppl. Table 3 / Suppl. Data 1 (UK Biobank submaximal cycle test, N = 69,416, p<5e-8) |
| A, heart-rate-informed loci | 123 | the same instrument: resting-heart-rate variants kept for directionally consistent, nominally significant fitness effects |
| B, candidate genes with a 2019–2026 meta-analysis | 2 | ACTN3 R577X rs1815739 (PMIDs 40845214, 38609671), PPARGC1A Gly482Ser rs8192678 (PMIDs 41574190, 31938000) |
| C, legacy expert-curated (training response) | 13 | Olga Borysova, HERITAGE and related studies |

The 22 instrument variants the rebuild dropped (no rsID, unmappable repeats, strand-ambiguous near 0.5) stay dropped.

## What counts as evidence

The rebuild's tier ladder, kept as it is. The tier never changes `weight`.

| Tier | Holds when |
|---|---|
| S | an effect that matters on its own (≥ 0.5 SD, or OR ≥ 1.5 or ≤ 0.67), robustly supported (none in this module) |
| A | genome-wide significant for fitness in the anchor GWAS and in ≥ 1 further publication, same allele and direction |
| B | genome-wide significant for fitness in the anchor GWAS only |
| C | not genome-wide significant for fitness: the heart-rate-informed loci, the training-response rows |
| D | contradicted, or null in a meta-analysis (ACTN3 for endurance) |

- **Fitness level and training response are different traits**; a row says which one its evidence is for, and a
  training-response study never supports a fitness-level tier or the reverse.
- **The heart-rate-informed loci were selected on the same data** that gives their fitness β, so that β is optimistic
  and their tier stays C unless an independent fitness study supports them.
- **Effect numbers** come from the paper's own table or supplement, never from memory, with the table and row named.
  Where the GWAS Catalog and the paper disagree (rs67622553), the paper is followed and the row says so.
- **A row is dropped** when its effect allele cannot be established or the cited study does not support it. A
  legacy row is re-tiered, not dropped, unless its studies contradict it.

## What each row carries (for RM1, the row format)

- `tier` (S to D) and the studies that set it, each with its reading depth;
- `trait`: `fitness` (estimated VO2max) or `training_response`;
- `effect_allele` (the fitness-raising allele), `effect_size`, `effect_measure` (β in ml O₂·min⁻¹·kg⁻¹ fat-free mass
  per allele; OR for PPARGC1A), `direction`;
- `weight_scale`: `sd` (A: +β/6.9 per copy), `log-odds` (B) or `legacy` (Borysova's {−1, −0.5, 0, 0.5, 1});
- `selection_on_same_data` on the 123 heart-rate-informed rows;
- `ancestry` (all Tier A is EUR, UK) and `eur_only_evidence`; `also_in:<module>` (6 now);
- a verbatim quote for every claim the row's conclusion makes about its effect.

## Order of curation

1. The 13 legacy training-response rows: hand-set weights that outweigh the GWAS rows, each checked against its
   cited studies (HERITAGE); the likeliest rows to move.
2. The two candidate-gene rows, against their meta-analyses.
3. The 14 fitness GWAS leads, from the Cai supplement read once; replication sought for each (A against B).
4. The 123 heart-rate-informed rows: checked against the same table (by the RM2 check once it exists), tier left at C
   unless an independent study is found.

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **Training-response legacy rows in a fitness-level module.** Default: kept, labelled `training_response`, their
   weights unchanged.
2. **The 123 heart-rate-informed loci.** Default: kept at tier C with `selection_on_same_data`.
3. **Three weight scales in one module.** Default: kept as the rebuild defines them.
