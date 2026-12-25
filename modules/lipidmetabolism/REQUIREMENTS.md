# Lipid Metabolism: requirements

Draft 1, 2026-11-29, by the curator, from the module's 2.0 rebuild (`spec/README.md` and the `weighting:` block of
`spec/module_spec.yaml`). Anton reads and corrects it; he is not asked to write it. Where this draft and the rebuild
README disagree, the README is the source and this file is the bug.

The curator reads it whole before the first row. What it lists under "Decisions" is the author's; each carries the
default the work follows until he says otherwise.

## What the module reports

Which versions of the reader's DNA shift blood LDL cholesterol, triglycerides and lipoprotein(a), the blood fats that
drive narrowing of the arteries. Each result is one small piece of what a routine lipid test (and, once in life, an
Lp(a) test) shows directly: the measured value matters more than the genotype. Nothing is a diagnosis. Monogenic
familial hypercholesterolaemia (LDLR, LDLRAP1 P/LP variants) belongs to the `cardio` module and is not duplicated here.

## Seed list

The 1,062 variants (3,186 genotype rows) of the 2.0 rebuild, by the README's selection rule:

| Group (`method`) | Variants | Source |
|---|---|---|
| A, LDL-C / TG index variants (`gwas-index-beta`) | 1,016 | Graham 2021 (GLGC), PMID 34887591, Suppl. Table 5: every multi-ancestry independent index variant for LDL-C or log-TG; HDL-C index variants only where the same variant is p<5e-8 for LDL-C or TG |
| A, Lp(a) conditional variants in LPA (`gwas-conditional-beta`) | 21 | Sinnott-Armstrong 2021, PMID 33462484 (GCST90019513) |
| B, functional / high-impact (`published-OR`) | 10 | PCSK9 R46L, Y142X, C679X; APOC3 R19X and three more LoF; LPA rs10455872, rs3798220; CETP IVS14+1 (PMIDs 29020353, 16554528, 24941081, 20032323, 28506971) |
| C, legacy expert-curated | 15 | Olga Borysova, v1.1.0, with the 2026 audit's correction |

## What counts as evidence

The rebuild's tier ladder, kept as it is. The tier never changes `weight`.

| Tier | Holds when |
|---|---|
| S | moves a lipid by ≥ 0.5 SD, or changes coronary risk ≥ 1.5-fold (or ≤ 0.67), robustly supported (APOE ε2, PCSK9 and APOC3 LoF, the main LPA variants) |
| A | genome-wide significant in the anchor GWAS and in ≥ 1 further publication, same allele and direction |
| B | genome-wide significant in the anchor GWAS only |
| C | not genome-wide significant for a lipid trait |
| D | contradicted, or null in a large GWAS or meta-analysis |

- **Replication** is a further publication with an independent sample, same effect allele, same direction. GLGC
  absorbed most earlier lipid cohorts, so an earlier GLGC paper or a UK Biobank analysis is not independent of
  Graham 2021; the curator says which replication was independent.
- **Effect numbers** come from the paper's own table or supplement, never from memory, with the table and row named.
  A Tier A β is in SD units of the inverse-normal-transformed trait (LDL-C, log-TG) or of Lp(a).
- **Lp(a) effects are conditional** on each other: never read as independent, and flagged `conditional`.
- **A row is dropped** when its effect allele cannot be established (the 124 kept strand-ambiguous SNPs are
  provisional until a reference frequency confirms the strand), the cited study does not support it, or it is an LD
  proxy of a kept variant. A legacy row is re-tiered, not dropped, unless its studies contradict it.

## What each row carries (for RM1, the row format)

- `tier` (S to D) and the studies that set it, each with its reading depth;
- `trait`: what the weight is scored on: LDL-C (EFO_0004611), TG (EFO_0004530) or Lp(a) (EFO_0006925) for Tier A,
  coronary heart disease (MONDO_0005010, as the spec labels it) for the Tier B published ORs; for a variant
  significant on both LDL-C and TG, the larger |β|, the other trait in the conclusion. The legacy rows carry the
  trait their cited studies measured;
- `effect_allele`, `effect_size`, `effect_measure` (β in SD; OR for Tier B, coronary heart disease), `direction`;
- `weight_scale`: `sd` (A: −β per copy), `log-odds` (B: −ln OR per copy, capped to [−3, 3]) or `legacy`
  (Borysova's [−3, 3] scale);
- `pleiotropic` where LDL-C and TG move in opposite directions (46 now), `conditional` on the Lp(a) rows;
- `ancestry` of the supporting studies and `eur_only_evidence`; `strand_provisional` on the 124 kept A/T or C/G SNPs
  until confirmed;
- `gene` as the README's gene rule (containing gene, else nearest within 100 kb as `gene:nearest`, else blank), never
  a causal claim; `also_in:<module>` (29 now);
- a verbatim quote for every claim the row's conclusion makes about its effect.

## Which genotypes are marked, and which stay grey

Added 2026-12-24 on Anton's reading of the cohort report: "for bad stuff we should give red". Rows reading
"Higher LDL" were showing grey, because the module marked every genotype neutral below its top tier.

- **A genotype is marked by the direction its variant pushes the measurement, never by how much.** Raising LDL
  cholesterol, triglycerides or lipoprotein(a) is the unhelpful direction at any size, so a genotype carrying
  the raising version is `risk` and one carrying a lowering version is `protective`. The genotype with no copy
  of the effect allele stays neutral. 833 rows and 1,666 genotypes were marked this way.
- **Where the raising version is the usual one, the row counts the rarer, lowering version instead** (2026-12-25, after
  the review of 3.0.10). The cut is 88 % of chromosomes, where more than three people in four carry two copies of the raising
  version. Marked the other way, one copy read as `risk` although it means a lower level than most people have. 133 rows;
  two copies of the common version are neutral. rs7412 with two T is neutral as well, since that spot alone does not give
  the APOE type.
- **HDL rows stay neutral, and that is a judgment rather than an omission.** Raising HDL has repeatedly failed
  to show benefit when it has been tested, so neither end of that measurement is the bad one. Colouring it
  would tell a reader something nobody has shown. 216 rows.
- **Tier C and D rows stay neutral**: a row that is sub-threshold or contradicted has no direction worth
  colouring.
- **The mark is not a weight and cannot become one.** The module's only scale computes none, so nothing here
  can be summed into a score, and the mark says one thing: this version pushes the measure the unhelpful way.

## Order of curation

1. The ten S rows and the Tier B rows: the large effects.
2. The 15 legacy rows, checked against their cited studies.
3. The 21 Lp(a) conditional rows, read together from one source.
4. Tier A GLGC rows: the supplement read once into its corpus note; every row's effect allele, β and p checked
   against it (by the RM2 check once it exists, not by hand); the 124 strand-provisional SNPs confirmed or dropped
   against a reference frequency; replication re-read only where it sets A against B.

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **Non-HDL-C and total-cholesterol-only index variants (445)**, which the rebuild left out and named "a decision for
   a human". Default: still left out; the module scores LDL-C, TG and Lp(a), and these add no trait it reports.
2. **Three weight scales in one module.** Default: kept as the rebuild defines them, the README's "not a polygenic
   score" warning kept.
3. **About a thousand tiny Tier A rows.** Default: all kept (the rebuild's "no subsampling"); the report orders by
   tier, so S and B lead.
