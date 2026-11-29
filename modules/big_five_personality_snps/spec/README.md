# Big Five Personality SNPs

Genome-wide-significant common variants associated with the Big Five personality dimensions
(neuroticism, extraversion, openness, agreeableness, conscientiousness) and related affective
traits (wellbeing, worry, loneliness, mood instability), filtered to protein-coding gene loci
with measurable effect sizes. Curated from the GWAS Catalog (GRCh38), coordinates resolved
via Ensembl with GA4GH VRS allele identifiers.

**Not a curated clinical product.** These are statistical associations for extremely polygenic
traits; no single variant here determines the phenotype. Read every row as a small, probabilistic,
population-average shift — never as a deterministic or causal assignment.

## Files

```
module_spec.yaml   variants.csv   studies.csv   pgs.csv   resolution.csv   literature.csv   licensing.csv
```

| Table | Rows | What it holds |
|---|---:|---|
| `variants.csv` | 990 | 330 SNPs x 3 genotypes (ref/ref wild-type + het + hom) |
| `studies.csv` | 390 | >= 1 GWAS Catalog citation per SNP, with PMID + DOI |
| `pgs.csv` | 11 | published PGS Catalog polygenic scores for neuroticism, wellbeing, loneliness, worry |
| `resolution.csv` | 330 | rsid -> GRCh38 coordinate facts (330 resolved, 565 GA4GH VRS allele ids) |
| `literature.csv` | 24 | every distinct PMID, verified to exist against PubMed |
| `licensing.csv` | 3 | GWAS Catalog, Ensembl, PubMed — licence and terms each was used under |

`resolution.csv` and `literature.csv` are **enricher-shaped and committed**, so the module compiles
without a network round-trip: the coordinates and the PMID checks travel with the module.

## Filtering

Two filters were applied to the original 735 SNPs:

1. **Protein-coding genes only.** Non-coding RNA loci (LINC*, MIR*, RN7SL*, SNORD*, SNORA*),
   uncharacterised loci (LOC*), pseudogenes, and RNA families (Y_RNA, Metazoa_SRP) were dropped.
   Stale gene symbols were updated (AATK -> LMTK1, TMEM241 -> SLC35D4). Gene-locus agreement
   was verified against HGNC. This reduced the set from 735 to 632 SNPs.

2. **Effect size cutoff.** Only SNPs with |weight| >= 1.0 (the within-module normalised effect
   magnitude) were retained, removing the weakest signals. This reduced the set from 632 to 330
   SNPs. All seven phenotype categories remain represented.

Five rsIDs valid in dbSNP but absent from the Ensembl variation cache were also removed
(rs1558804, rs3742021, rs3824535, rs62064598, rs707928).

## Phenotype coverage

| Phenotype | SNPs |
|---|---:|
| neuroticism | 153 |
| worry | 78 |
| mood instability | 49 |
| wellbeing | 33 |
| loneliness | 12 |
| extraversion | 4 |
| personality trait | 1 |

## Where these SNPs came from

Per-SNP attribution lives in `studies.csv` (one row per SNP x publication, carrying PMID, DOI,
population, p-value and effect size); `literature.csv` records the PubMed existence check for each
PMID; `sources.csv` records the databases and their licence terms.

## Database provenance

- **Associations** — NHGRI-EBI GWAS Catalog, genome-wide significant only (p < 5e-8), accessed 2026-08-05.
- **Coordinates** — Ensembl variation cache (GRCh38), resolved via the just-dna enricher.
- **Literature** — every PMID verified to exist via PubMed, DOI resolved.
- **VRS** — GA4GH VRS allele identifiers minted during enrichment (565 across 330 loci).

## Polygenic scores (pgs.csv)

11 published polygenic scores from the [PGS Catalog](https://www.pgscatalog.org/) are referenced,
covering four of this module's phenotypes. The module carries the score identity and provenance;
the consumer computes the number from their own genotypes.

| Group | Scores | Example PGS ID | Variants |
|---|---:|---|---:|
| neuroticism | 6 | PGS002610 | 196 - 1,059,939 |
| wellbeing | 2 | PGS001936 | 10,628 - 806,011 |
| worry | 2 | PGS001021 | 7,714 - 9,747 |
| loneliness | 1 | PGS001091 | 660 |

All scores were developed in European-ancestry cohorts. No published PGS was found for
extraversion, openness, agreeableness, or conscientiousness as of August 2026.

## Methodology

This module was created using the **just-module-creator** plugin for Claude Code, which wraps the
just-dna toolchain (format, compiler, enricher, registry). The workflow:

1. **Discovery.** Genome-wide significant associations (p < 5e-8) were queried from the NHGRI-EBI
   GWAS Catalog for Big Five personality traits, neuroticism, extraversion, wellbeing, worry,
   loneliness, and mood instability.
2. **Gene filtering.** Non-coding RNA loci, pseudogenes, uncharacterised loci (LOC*), and RNA
   families were removed, keeping only protein-coding genes with biological interpretability.
   Stale gene symbols were updated against HGNC (AATK -> LMTK1, TMEM241 -> SLC35D4).
3. **Effect size filtering.** Variants with the weakest standardised effect sizes were removed,
   reducing the set from 632 to 330 SNPs.
4. **Weight normalisation.** The GWAS effect sizes (`effect_size` column) span two measurement
   scales: standardised betas (0.01-0.09) from large meta-analyses and raw betas (5-12) from
   smaller studies. These cannot be compared directly. Each scale group was z-normalised
   independently, then both were mapped to a common [-1.5, 1.5] range. Dosage follows an additive
   model: heterozygous genotypes carry half the per-allele weight, homozygous the full amount,
   reference genotypes are 0. The original GWAS beta is preserved in the `effect_size` column.
5. **Resolution.** rsIDs were resolved to GRCh38 coordinates via the Ensembl variation cache
   (just-dna-enricher), and GA4GH VRS allele identifiers were minted. Five rsIDs valid in dbSNP
   but absent from Ensembl were excluded.
6. **Literature verification.** All 24 PMIDs were verified to exist against PubMed.
7. **Polygenic scores.** 11 published scores from the PGS Catalog were added for neuroticism,
   wellbeing, worry, and loneliness. The module carries score identity and provenance; the
   consumer computes PRS from their own genotypes using just-dna-lite / just-prs.
8. **Compilation.** Strict-mode compilation with `just-dna-compiler`, producing content-addressed
   parquet artifacts with a reproducible manifest.

## Curation notes

- **`direction`** is `unknown` for carrier genotypes by design: for most of these traits the
  *clinical valence* of a trait-increasing allele is genuinely undefined (is higher openness
  protective or risk?). The trait direction lives in the `conclusion` text.
- **Ancestry.** All associations derive from European-ancestry discovery cohorts. Transferability
  to other populations is not established for these traits.
- **`provenance_quote`** is empty throughout `studies.csv`. Filling it requires a human curator to
  read each paper and locate the sentence that supports the association claim.
