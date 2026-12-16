# Bodybuilding genetics — lean mass, strength & fibre-type variants

Common variants and published polygenic scores associated with appendicular
lean mass, hand-grip strength, and muscle fibre-type composition, drawn from
large-scale GWAS and candidate gene studies relevant to bodybuilding and
strength sports.

## What is in this module

### Individual variants (variants.csv)

**13 variants, 39 genotype rows** across three phenotype axes:

| Axis | Variants | Source |
|---|---|---|
| Appendicular lean mass | rs143384 (GDF5), rs76895963 (CCND2), rs1472852 (LCORL), rs72656010 (PLAG1), rs4338565 (HMGA2), rs2871960 (ZBTB38) | Pei 2020 (PMID 33097823), UK Biobank GWAS |
| Hand-grip strength | rs13107325 (SLC39A8), rs11642015 (FTO), rs1044299 (PAPPA2), rs2273684 (GSS) | Willems 2017 (PMID 29313844), Schoeler 2025 (PMID 40374629) |
| Fibre-type / candidate markers | rs1815739 (ACTN3 R577X), rs8192678 (PPARGC1A Gly482Ser), rs1042713 (ADRB2 Arg16Gly) | Yang 2003 (PMID 12879365), Yvert 2020 (PMID 32867330), Semenova 2023 (PMID 37372415) |

### Published polygenic scores (pgs.csv)

**9 PGS Catalog scores** for genome-wide polygenic risk computation:

| PGS ID | Trait | Variants | Ancestry | Source |
|---|---|---|---|---|
| PGS003901 | Whole body fat-free mass | 42,786 | Multi (EUR, SAS, AFR) | Tanigawa 2023 |
| PGS001169 | Whole body fat-free mass | 34,486 | EUR | Tanigawa 2022 |
| PGS001950 | Whole body fat-free mass | 128,827 | EUR | Privé 2022 |
| PGS005315 | Appendicular lean mass | 630 | — | Pei 2024 (PMID 38632276) |
| PGS001927 | Hand grip strength (mean) | 73,846 | EUR | Privé 2022 |
| PGS001119 | Hand grip strength (left) | 13,767 | EUR | Tanigawa 2022 |
| PGS001120 | Hand grip strength (right) | 12,644 | EUR | Tanigawa 2022 |
| PGS003917 | Arm fat-free mass (right) | 38,650 | Multi (EUR, SAS, AFR) | Tanigawa 2023 |
| PGS003899 | Body fat percentage | 34,374 | Multi (EUR, SAS, AFR) | Tanigawa 2023 |

These are pointers to published scores in the PGS Catalog (pgscatalog.org).
The consumer downloads the weight files and computes the score against their
sample. The individual variants in `variants.csv` are the top replicated loci
from within these broader genome-wide scores; the PGS entries capture the
full polygenic architecture (tens to hundreds of thousands of variants).

## Methodology

### Variant selection

Variants were selected from two tiers:

1. **GWAS-scale loci** (10 variants): genome-wide significant or near-significant
   lead SNPs from large UK Biobank studies. Lean-mass loci from
   Pei et al. 2020 (N ≈ 450k); grip-strength loci from Willems et al. 2017
   (N ≈ 195k) and Schoeler et al. 2025. These are the top replicated common
   variants for their respective traits.

2. **Candidate-gene markers** (3 variants): ACTN3 R577X, PPARGC1A Gly482Ser,
   and ADRB2 Arg16Gly. These are widely studied in exercise physiology with
   plausible biology but smaller and less reproducible effect sizes than the
   GWAS loci. They are expressed as categorical fibre-type and adrenergic
   markers without numeric weights.

### PGS Catalog score selection

Published polygenic scores were selected from the PGS Catalog for the traits
most relevant to bodybuilding genetics: fat-free mass (lean body mass proxy),
grip strength (direct strength measure), appendicular lean mass (limb muscle
specifically), and body fat percentage (composition). Selection criteria:

- Scores trained on UK Biobank with large sample sizes
- Both sparse (interpretable, ~10k-40k variants) and dense (maximum
  prediction, ~100k+ variants) options included
- Multi-ancestry scores (Tanigawa 2023) included alongside EUR-only, since
  bodybuilding is not an ancestry-restricted interest
- PGS005315 (appendicular lean mass, 630 variants) is the most trait-specific
  score — it measures limb muscle mass directly rather than whole-body fat-free mass
- PGS003899 (body fat percentage) complements the lean-mass scores, since
  bodybuilding is as much about low body fat as it is about muscle mass
- Left and right grip strength scored separately (PGS001119/PGS001120)
- All scores marked `research_only` with a `match_rate_floor` of 0.70–0.80

### GWAS weights

The 10 GWAS variants carry per-allele effect sizes (beta, in trait SD units)
from UK Biobank European-ancestry cohorts. Weights in `variants.csv` are
computed as: heterozygous = 1x beta, homozygous = 2x beta, reference = 0.

These betas can be summed into a simple polygenic indicator for relative
lean mass or grip strength. Important orientation notes:

- `effect_allele` in each row is the allele whose beta is reported. Whether it
  is the ref or alt on GRCh38 varies per variant — `resolution.csv` carries the
  full allele mapping from Ensembl for harmonisation.
- Betas are in UK Biobank trait-SD units. A raw sum is a relative index, not
  an absolute prediction (e.g. kg of muscle), and should not be transferred
  across ancestries without re-weighting.
- The three candidate markers (ACTN3, PPARGC1A, ADRB2) have no numeric weight
  and must be scored separately as categorical classifications, not summed into
  the GWAS beta total.

### Honest framing: body-size genes, not "muscle genes"

A FinnGen R12 PheWAS (2,470 endpoints) run on each variant revealed that
the lean-mass and grip-strength loci are overwhelmingly body-size and
metabolic genes, not muscle-specific genes. For almost every locus, the
single strongest association in the phenome is height, BMI, or type-2 diabetes:

- GDF5, LCORL, HMGA2, PLAG1, ZBTB38: strongest signal is **height**
- FTO: strongest signal is **BMI** (canonical adiposity locus)
- CCND2: strongest signal is **type-2 diabetes**
- SLC39A8: strongest signal is **BMI** (coding pleiotropic variant)
- ACTN3, PPARGC1A, ADRB2: weak or no genome-wide disease associations

These variants surface in lean-mass GWAS because bigger skeletal frame and
body mass carry more lean tissue. A consumer should not present them as
"muscle-specific" — they are systemic growth/metabolism regulators.

Notable clinical pleiotropy:
- **CCND2 rs76895963**: strong T2D locus — its "muscle" interpretation is
  entangled with metabolic biology
- **GDF5 rs143384**: large osteoarthritis/joint effects alongside height/lean mass
- **FTO/HMGA2**: obesity and T2D associations

## Population

All GWAS results are from European-ancestry participants in UK Biobank.
ACTN3 and ADRB2 studies used multi-ethnic cohorts. The PPARGC1A association
was reported in a Japanese female cohort (Yvert 2020). The PGS Catalog
scores from Tanigawa 2023 include multi-ancestry training (EUR, SAS, AFR).
Betas are not transferable across ancestries without re-estimation.

## What this module does not cover

- No pharmacogenomics. Drug-response variants are a separate table kind.
- No training or dietary recommendations. This is annotation only — the
  consumer supplies the measurement.
- No rare/clinical variants. All entries are common polymorphisms.
- No trainability variants. Response-to-exercise genetics has weaker and less
  reproducible signals than baseline trait genetics.

## Curation

AI-authored (ai-module-creator). Every PMID was verified by title against
PubMed. Gene symbols were checked against HGNC. Coordinates and VRS ids
were resolved by enrichment from Ensembl, not authored by hand. One draft
PMID (29691431, attributed to Willems) was caught as incorrect (actually
Tikkanen 2018) and replaced with the verified PMID 29313844. PGS Catalog
score IDs were verified against the PGS Catalog REST API (August 2026).

Research/informational use only.
