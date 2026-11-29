# Thrombophilia Risk: requirements

Draft 1, 2026-11-29, by the curator, from the module's 2.0 rebuild (`spec/README.md` and the `weighting:` block of
`spec/module_spec.yaml`). Anton reads and corrects it; he is not asked to write it. Where this draft and the rebuild
README disagree, the README is the source and this file is the bug.

The curator reads it whole before the first row. What it lists under "Decisions" is the author's; each carries the
default the work follows until he says otherwise.

## What the module reports

The places in the reader's DNA that change the chance of a blood clot in a vein (venous thromboembolism: deep vein
thrombosis, pulmonary embolism): the classic inherited thrombophilias (factor V Leiden, prothrombin G20210A), rare
disease-causing changes in the three natural brakes of clotting (antithrombin SERPINC1, protein C PROC, protein S
PROS1), and the common risk spots of the largest VTE GWAS to 2025. Age, weight, surgery, immobility, cancer,
pregnancy and hormones matter far more for most people; a clotting blood test, not a DNA file, confirms a deficiency.
Nothing is a diagnosis.

## Seed list

The 223 variants (597 genotype rows in the README; 669 with the deficiency variants' reference rows) of the 2.0
rebuild, by the README's selection rule:

| Group | Variants | Source |
|---|---|---|
| A, anchor GWAS leads | 90 new + 2 legacy | Ghouse 2023, PMID 36658437, Suppl. Table 2 (93 loci, p<5e-8) |
| A, merged loci | 48 | Thibord 2022, PMID 36154123 (combined analyses, >500 kb from every Ghouse lead, smallest p per 500 kb cluster) |
| A, GBMI novel loci | 2 | PMID 40554366, Table 1 |
| B, functional | 3 | F5 rs4524, ABO non-O rs8176719, PROCR rs867186 (PMIDs 31420334, 38561338) |
| B, deficiency variants | 72 | SERPINC1 28, PROC 29, PROS1 15: ClinVar Pathogenic or P/LP, ≥ 2 stars, snapshot 2026-06-27; gene-level ORs PMIDs 29452444, 7742536, 40029645 |
| C, legacy expert-curated | 8 | Olga Borysova, with the 2026 audit's six corrections |

## What counts as evidence

The rebuild's tier ladder, kept as it is. The tier never changes `weight`.

| Tier | Holds when |
|---|---|
| S | an effect that matters on its own (OR ≥ 1.5 or ≤ 0.67), robustly supported: factor V Leiden, prothrombin G20210A, the ABO non-O tag, the ClinVar deficiency variants |
| A | genome-wide significant in the anchor GWAS and in ≥ 1 further publication, same allele and direction |
| B | genome-wide significant in the anchor GWAS only |
| C | not genome-wide significant for VTE |
| D | contradicted, or null in a large GWAS or meta-analysis |

- **Replication** is a further publication with an independent sample, same effect allele, same direction. Ghouse
  and Thibord share cohorts (UK Biobank, FinnGen, MVP); the curator says which replication was independent.
- **Effect numbers** come from the paper's own table or supplement, never from memory, with the table and row named.
- **A deficiency variant** stands on its ClinVar record (classification, stars, the snapshot date) and the gene-level
  carrier OR; the row says the variant's own risk may be lower (antithrombin type II heparin-binding-site variants).
  A ClinVar record that has since lost its P/LP classification or its stars is re-tiered.
- **A tier D row carries no effect its evidence denies.** Tier D is not a neutral tier here: legacy rows at D keep
  their hand-set risk weights until read (rs1801133 MTHFR, rs1799889 SERPINE1, rs5918 ITGB3). The rebuild's own precedent decides what reading does: where a
  cited estimate is not significant, a risk weight asserted an effect the study did not find, and the weight went
  to 0 (its corrections table). So a D row whose studies are null or contradict it is re-tiered with its weights
  set to 0 and `state: neutral`, the seed's weight named in the verdict; one whose studies support the weight is
  re-tiered upward instead.
- **A row is dropped** when its effect allele cannot be established, the cited study does not support it, its
  direction did not replicate, or it is an LD proxy of a kept functional variant. A legacy row is re-tiered, not
  dropped, unless its studies contradict it.

## What each row carries (for RM1, the row format)

- `tier` (S to D) and the studies (or ClinVar record) that set it, each with its reading depth;
- `effect_allele` oriented on the risk-raising allele, `effect_size` (OR per allele; gene-level carrier OR for
  deficiency variants), `effect_measure`, `direction`;
- `weight_scale`: `log-odds` (A, B: −ln OR per copy of the risk allele, ≤ 0, deficiency variants capped to [−3, 3])
  or `legacy` (Borysova's −2 to 0 scale);
- `clinvar`: the record's accession, classification, stars and snapshot date, on deficiency rows;
- `ancestry` and `eur_only_evidence`; `ancestry_specific:AFR` on COL6A2; `x_linked` on the five Thibord X loci;
- `locus_overlap` where a signal is carried twice (ABO, F11, PROCR, fibrinogen); `also_in:<module>` (7 now);
- a verbatim quote for every claim the row's conclusion makes about its effect.

## Order of curation

1. The S rows that are not ClinVar records: factor V Leiden, prothrombin G20210A, ABO non-O; then F5 rs4524 and PROCR.
2. The 8 legacy rows, checked against their cited studies and the six corrections.
3. The 72 deficiency variants: the three gene-level OR papers read once; each ClinVar record re-read at a dated
   snapshot.
4. Tier A rows: the Ghouse and Thibord tables read once into their corpus notes, every row checked against them (by
   the RM2 check once it exists), replication re-read where it sets A against B.

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **Gene-level carrier ORs on single deficiency variants.** Default: kept, with the row saying an individual variant
   may carry less risk.
2. **Signals counted twice (ABO, F11, PROCR, fibrinogen).** Default: both rows kept, marked by `locus_overlap`; the
   README's "read rows, not the sum" kept.
3. **Two weight scales in one module.** Default: kept as the rebuild defines them.
