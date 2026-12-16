# Lactose Tolerance & Lactase Persistence: requirements

Draft 1, 2026-12-16, by the curator, on Anton's ask (650560449: "please quickly extend it, give general information
about trait and heritability. If it is low heritable the user must know"). Anton reads and corrects it; what it lists
under "Decisions" is the author's, each with the default the work follows until he says otherwise.

## What the module reports

Whether the reader's DNA carries a version that keeps the lactase enzyme working into adulthood (lactase
persistence). Most adults in the world lose most of the enzyme after childhood. In some populations one DNA change, in a
switch region about 14,000 letters upstream of the lactase gene (LCT), keeps it on. That is why a few spots suffice: the
trait is close to single-gene, and in Europeans one spot largely decides it.

- **One copy is enough.** Persistence is dominant: one persistence version gives about the same enzyme as two.
- **The enzyme is not the symptoms.** The genotype predicts the enzyme well and the discomfort after milk only partly:
  in a Danish clinic many people with no persistence version tested tolerant, and a few with one tested intolerant
  (Khan 2024). Gut bacteria, the dose of lactose and other gut conditions matter. A doctor, not a DNA file, diagnoses
  lactose intolerance.
- **Ancestry decides which spot matters.** The European version (-13910*T) is rare in most of Africa and Asia; other
  versions (-14010*C in East Africa, -13915*G in Arabia, -13907*G, -14009*G) do the same job there. A reader with
  none of them may still be lactase persistent through a version not tested here; the text says so.
- **Heritability** is said in the module's description, with its source: the enzyme's persistence is close to fully
  genetic where the causal version is known; symptoms are much less so.

## Seed list

The published module (eric-mods 1.0.5): rs4988235 (-13910*T) and rs182549 (-22018*A, a marker linked to it in
Europeans). Added: the four functional variants of other ancestries Liebert 2017 names (rs41525747, rs41380347,
rs869051967, rs145946881), each from the study that tested it against measured lactase persistence.

## What counts as evidence

| Tier | Holds when |
|---|---|
| S | a functional persistence variant associated with measured lactase persistence (a tolerance test or enzyme assay) in two or more independent samples, with in-vitro evidence that it raises lactase promoter activity |
| A | associated with measured persistence in one population sample at a corrected threshold, with in-vitro evidence |
| B | associated before correction only, or a marker linked to a functional variant |
| C | in-vitro or frequency evidence only |

- There are no odds ratios: the studies report genotype-phenotype association (chi-square P) and frequencies. A row
  carries the study's P and sample, and its headline names the allele and copies, never a word grade.
- The papers number the gene's strand (-13910 C/T); the rows use the forward strand of GRCh38, each derived allele
  checked against its record.

## Decisions left to the module's author

1. **States.** Default: a persistence version (one or two copies) is `protective` against lactose intolerance and none
   is `neutral` for rs4988235 and the functional variants, as the published module had them; rs182549, a linked
   marker, says it only stands in for rs4988235. Against it: "protective" may read as health advice.
2. **Weights.** Default: none for any variant (`scale: none`, the new-module default): the trait is one dominant
   switch, where a sum of variants means nothing, and the report shows each variant's state. The published weights of
   rs4988235 and rs182549 (0 to 1.2) are dropped. Against it: a reader of the old module loses its total.
