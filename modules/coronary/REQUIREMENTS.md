# Coronary Artery Disease: requirements

Draft 1, 2026-11-29, by the curator, from the module's 2.0 rebuild (`spec/README.md` and the `weighting:` block of
`spec/module_spec.yaml`, version 2.0.1). Anton reads and corrects it; he is not asked to write it. Where this draft and
the rebuild README disagree, the README is the source and this file is the bug.

**Amended 2026-12-02 (desk https://github.com/longevity-genie/desk/issues/121, Anton chose option 1): the module writes
no weights.** Every scale in `vocab.yaml` is `compute: none`, the 26 legacy rows lost their hand-set `weight:` lines,
and the export blanks the seed's weights too (commit 4603716). Wherever this file below says a weight is kept, set to
0 or re-scored, read it as history: tier, `state`, effect and conclusions still follow those rules, but no number is
written. Row verdicts from before 2026-12-02 that say "weights kept" or "weights 0" record that earlier state.

The curator reads it whole before the first row. What it lists under "Decisions" is the author's; each carries the
default the work follows until he says otherwise.

## What the module reports

DNA spots linked to coronary artery disease (CAD): narrowing of the heart's own arteries, angina, heart attack. For
each spot the reader learns whether their version is linked to a slightly higher, slightly lower or typical chance,
compared with people who carry the most common version. Almost every effect is small; blood pressure, cholesterol,
smoking, diabetes and family history matter far more, and nothing is a diagnosis. It is a set of per-variant
annotations, not a polygenic score (a validated score comes from the PGS Catalog).

## Seed list

The 342 variants (1,026 genotype rows) of the 2.0 rebuild, in four groups, by the README's exact inclusion rule:

| Group | Variants | Source |
|---|---|---|
| A, anchor GWAS leads | 257 | Aragam 2022, PMID 36474045, Suppl. Tables 3 and 17 (COJO-independent, p<5e-8; 38 cross-ancestry loci with BBJ) |
| A, merged novel loci | 56 | Tcheandjieu 2022, PMID 35915156, Suppl. Tables 2 and 3 (fixed-effect p<5e-8, >500 kb GRCh37 from every Aragam lead) |
| B, rare functional | 2 | APOB R3527Q (PMID 9603795), APOC3 R19X (PMID 24941081) |
| C, legacy expert-curated | 27 | Olga Borysova, v1.1.0, with the 2026 audit's corrections (README table) |

Candidates the rebuild dropped (allele checks, locus distinctness) are listed in its `REBUILD_REPORT.md` and stay
dropped unless a reading shows the drop was wrong.

## What counts as evidence

The rebuild's tier ladder, kept as it is. The tier never changes `weight`.

| Tier | Holds when |
|---|---|
| S | an effect large enough to matter on its own (OR/HR ≥ 1.5 or ≤ 0.67, or ≥ 0.5 SD), robustly supported |
| A | genome-wide significant in the anchor GWAS and in ≥ 1 further publication, same allele and direction |
| B | genome-wide significant in the anchor GWAS only |
| C | not genome-wide significant for CAD (most legacy rows) |
| D | contradicted, or null in a large GWAS or meta-analysis |

- **Replication** is a further publication with an independent sample, same effect allele, same direction. The
  rebuild read it from the GWAS Catalog, where cohorts of different papers overlap (CARDIoGRAMplusC4D, UK Biobank,
  MVP): a replication whose sample is a subset of the anchor's is not independent, and the curator says so in the row.
- **Effect numbers** come from the paper's own table or supplement, never from memory, with the table and row named.
- **Significance labels**: `significant` at p < 5e-8, `suggestive` at p < 0.05 above that (a nominal result),
  `not_significant` otherwise; the label a study row carries follows its own printed p.
- **A tier D row carries no effect its evidence denies.** Tier D is not a neutral tier here: legacy rows at D keep
  their hand-set risk weights until read (rs515135, APOB, −0.5 and −0.7). The rebuild's own precedent decides what reading does: where a
  cited estimate is not significant, a risk weight asserted an effect the study did not find, and the weight went
  to 0 (its corrections table). So a D row whose studies are null or contradict it is re-tiered with its weights
  set to 0 and `state: neutral`, the seed's weight named in the verdict; one whose studies support the weight is
  re-tiered upward instead.
- **A legacy row whose own variant is an anchor lead, with the direction reversed** (it scores as risk the allele the
  anchor finds lower-risk), is re-scored as the module scores every anchor lead: group `anchor_lead`, `log_odds`, the
  common homozygote neutral; the seed's hand-set weights and text are replaced and named in the verdict.
- **A row is dropped** when its effect allele cannot be established, the cited study does not support it, or it is
  an LD proxy of a kept lead in the same signal. A legacy row is re-tiered, not dropped, unless the cited studies
  contradict it; its hand-set weight stays (see Decisions).

## What each row carries (for RM1, the row format)

- `tier` (S to D) and the studies that set it, each with its reading depth;
- `effect_allele`, `effect_size`, `effect_measure` (OR per allele for A; carrier OR for B), `direction`, from the
  anchor;
- `weight_scale`: `log-odds` (A, B: −ln OR per copy of the effect allele, B capped to [−3, 3]) or `legacy`
  (Borysova's hand-set scale); never mixed in one row;
- `ancestry` of the supporting studies (EUR, EAS, AFR, AMR), and `eur_only_evidence` where every one is European;
- `locus_overlap`: the Tier A lead a legacy row shares a region with (9p21, SORT1/CELSR2, LPA, PCSK9, LDLR, SMAD3,
  MIA3, CXCL12, GUCY1A1 and others), so a reader is told the two count one signal;
- `also_in:<module>` where the variant is in another just-dna module (23 now);
- `x_linked` for the eight Tcheandjieu X-chromosome leads (written as two-copy calls; male dosage unstated);
- a verbatim quote for every claim the row's conclusion makes about its effect.

## Order of curation

1. The four S rows and the two Tier B rows: large effects, the ones a reader acts on.
2. The 27 legacy rows: hand-set weights and the audit's ten corrections, each checked against its cited studies.
3. Tier A rows: each anchor supplement read once into its corpus note; every row's effect allele, OR and p
   checked against that table (by the RM2 check once it exists, not by hand), and replication re-read for the
   rows whose tier rests on it (A against B).

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **Two weight scales in one module.** Decided 2026-12-02 (desk https://github.com/longevity-genie/desk/issues/121):
   no weights at all. The scales stay in `vocab.yaml` as `compute: none`, with their formulas kept as a record.
2. **Legacy rows that duplicate a Tier A signal.** Default: kept beside the lead, marked by `locus_overlap`; neither
   is dropped.
3. **Replication by overlapping cohorts.** Default: a GWAS Catalog replication counts unless the curator finds the
   sample is a subset of the anchor's; such a row drops from A to B, said in its verdict.
