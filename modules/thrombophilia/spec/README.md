# Thrombophilia — inherited blood-clotting risk (v2.0.0)

This module reads the places in your DNA that change the chance of a blood clot forming in a vein
(venous thromboembolism, VTE: deep vein thrombosis or a clot in the lungs). It covers the classic
inherited thrombophilias (factor V Leiden, the prothrombin change), rare disease-causing changes in the
three natural "brake" genes of clotting (antithrombin *SERPINC1*, protein C *PROC*, protein S *PROS1*),
and the common risk spots found by the largest genetic studies of VTE up to 2025.

Most of the common spots change risk by only a few percent each. A result here is not a diagnosis:
age, body weight, surgery, long immobility, cancer, pregnancy and hormone medicines matter far more,
and a clotting blood test, not a DNA file, is how a deficiency is confirmed.

## What is in it

| Tier | What | rsIDs | Rows | Source |
|---|---|---|---|---|
| A | every genome-wide-significant lead of Ghouse et al. 2023 (93 loci; 1 dropped, 2 already legacy rows) | 90 new (+2 legacy) | 270 | PMID 36658437, Supplementary Table 2 |
| A | loci genome-wide significant in Thibord et al. 2022 lying >500 kb from every Ghouse lead | 48 | 144 | PMID 36154123, GWAS Catalog v2 |
| A | GBMI 2025 novel loci with an expressible allele and consistent direction | 2 | 6 | PMID 40554366, Table 1 |
| B | functional variants: *F5* rs4524, *ABO* non-O rs8176719, *PROCR* rs867186 | 3 | 9 | PMIDs 31420334, 38561338 |
| B | *SERPINC1*/*PROC*/*PROS1* changes ClinVar classifies Pathogenic or Pathogenic/Likely pathogenic with ≥2 review stars | 72 | 144 | ClinVar (snapshot 2026-06-27 via eutils/registry); ORs PMIDs 29452444, 7742536, 40029645 |
| C | Olga Borysova's original expert-curated rows, kept verbatim | 8 | 24 | legacy studies.csv |
| | **total** | **223** | **597** | 244 study rows, 31 papers, 146 genes |

## Selection rule

1. **Anchor**: Ghouse J et al., *Nat Genet* 2023 (PMID 36658437), 81,190 VTE cases and 1,419,671 controls
   from six cohorts, 93 independent loci at p<5×10⁻⁸. All 93 lead variants were taken with the paper's
   effect allele, EAF and per-allele log-OR (beta). Positions in that table are GRCh37, so rows are
   authored by rsID only and placed on GRCh38 by enrichment.
2. **Merged loci**: Thibord F et al., *Circulation* 2022 (PMID 36154123). Associations at p<5×10⁻⁸ from the
   combined discovery+replication analyses (cross-ancestry GCST90797305, European GCST90244158, African
   GCST90244159, Hispanic GCST90244160; discovery-only GCST90797304 excluded) whose GRCh38 position is
   more than 500 kb from every retained Ghouse lead were clustered at 500 kb, and the smallest-p variant
   with a usable effect allele and beta was kept per cluster (59 clusters → 48 kept).
3. **GBMI**: the 4 potentially novel loci of the GBMI multipopulation GWAS (PMID 40554366, Table 1);
   2 kept. The 34 known GBMI loci sit in a supplement no reachable host serves; they are known loci and
   were not re-added.
4. **Tier B** as in the table; the 72 ClinVar variants are every SERPINC1/PROC/PROS1 record that is
   Pathogenic or Pathogenic/Likely pathogenic, ≥2 stars, has an rsID and a single matching allele
   (SERPINC1 28, PROC 29, PROS1 15). rs2227624 (*SERPINC1*, 3★) is already a Ghouse lead and is scored once.
5. **Drops**: strand-ambiguous A/T or C/G SNPs whose effect-allele frequency does not settle the strand;
   effect alleles not among the variant's alleles; a direction not replicated; structural alleles;
   LD proxies of a kept functional variant. The full list is in `REBUILD_REPORT.md`.

## Weights — two scales in one module

- **Rows with `curator = ai-agent:module-rebuild-2026`** (all Tier A and B rows): `weight = −ln(OR)` for VTE,
  additive per allele and oriented on the risk-increasing allele (where a study reported the
  lower-risk allele, its OR was inverted) — one copy of the risk allele = −ln(OR per allele), two
  copies = −2·ln(OR), two copies of the lower-risk allele = 0 (`state = neutral`), 3 decimals. All these
  weights are therefore ≤ 0; negative = higher risk than the lower-risk homozygote.
  `effect_size`/`effect_allele` on each row give the per-allele OR and the allele it refers to.
  Tier-B deficiency variants use the published gene-level carrier OR (antithrombin 14.0; protein C 6.5;
  protein S loss-of-function 14.01, other protein S 1.977), capped to [−3, 3]. Only carrier genotypes
  are authored for these rare variants; non-carriers get no row.
- **Rows with the module default curator (`just-dna-seq`, `expert-curated`)** are Olga Borysova's 2019-era
  rows on her own curator-set scale (−2 … 0). They were not rescaled.
- The two scales are not interchangeable, and the module's summed "net weight" also double-counts a few
  signals that appear twice (ABO, F11, PROCR, fibrinogen; see `weighting.note`). Read rows, not the sum.

## Limits

- Effect sizes come mostly from people of European ancestry; Thibord adds African, Hispanic and some
  Asian ancestry, and one locus (*COL6A2*) is African-ancestry-specific.
- Five Thibord loci are on the X chromosome. Men carry one X, so a DNA file may show a man as
  homozygous; those rows are written for two copies.
- Rare deficiency rows use gene-level risks; individual variants (for example antithrombin type II
  heparin-binding-site variants) can carry lower risk. Rare positions are where DNA files most often err.
- Positions of indels follow the resolver's left-aligned representation (e.g. rs8176719 is G/GC at
  9:133257520).

## Origin and review

Version 1.x was curated by Olga Borysova (dna-seq/just_thrombophilia). Version 2.0.0 (2026-11-03) is an
AI-assisted Data + Evidence pass that added Tier A/B rows on the rules above; no human has reviewed the
new rows yet, and no legacy value was edited. Enrichment ran on the polygon registry (`remote_derive`,
target test); literature was checked with `enrich_literature_pass` (31/31 PMIDs resolve).

## Evidence tiers

Every variant carries an evidence tier in `flags` (`tier:S` … `tier:D`) and in `priority`
(S = high, A = medium, B/C/D = low). The tier never changes `weight`. Most variants in this module are
weak signals, so the top tier is **S**, kept for the few variants that matter on their own. New (2026) rows
also start their conclusion with the tier's label.

| Tier | Meaning | Variants (of which legacy) |
|---|---|---|
| S | Strong evidence: an effect large enough to matter on its own (OR/HR ≥ 1.5 or ≤ 0.67, or ≥ 0.5 SD), robustly supported | 75 (3) |
| A | Well established, small effect (research grade): genome-wide significant in the anchor GWAS and in ≥ 1 further publication, same direction | 20 (1) |
| B | Single-study signal, small effect (research grade): genome-wide significant in the anchor GWAS only | 124 (0) |
| C | Early evidence (research only): not genome-wide significant for this trait | 1 (1) |
| D | Not supported: contradicted, or null in large GWAS / meta-analysis | 3 (3) |

S holds factor V Leiden, prothrombin G20210A, the ABO non-O tag and the ClinVar antithrombin, protein C and protein S deficiency variants. Replication was read from the GWAS Catalog (REST v2, retrieved 2026-11-03; cohorts of different
publications may overlap). `also_in:<module>` marks the 7 variants that also appear in another just-dna
module. Summing weights across modules counts those twice. The rules are adapted from the Longevity Map v2
requirements (`docs/longevitymap_v2/`).

## Corrections to the original expert-curated rows

The 2026 audit of the Generation I content (Supplementary Table S14 of the Just-DNA-Lite paper) found errors that were still present in v1.1.0. Version 2.0.0 corrects them, changing only the cell that was wrong. Each change is recorded with its reason in `provenance.json` and `logs/authoring.log`.

| Variant | Genotype | Field | What was wrong |
|---|---|---|---|
| rs1799963 | A/A | conclusion | the homozygote (A/A) row named 'GA carriers' |
| rs1800790 | A/A | conclusion | the homozygote (A/A) row named the 'GA variant' |
| rs2519093 | C/T | conclusion | the heterozygote (C/T) row repeated the T/T sentence ('TT genotype is associated...') |
| rs6025 | T/T | conclusion | the Leiden homozygote row opened with the C/C sentence ('CC genotype is NOT associated with increased risk') |
| rs6025 | C/T | conclusion | the genotype was written 'CA', mixing the genomic reference base with the coding-strand Leiden base |
| rs1799889 | G/G | weight | the row's own text says that for G/G (5G/5G) the risk of blood clotting is not increased, while the row carried a risk weight (-0.3) in this venous-thrombosis module |

### Reference rows for the deficiency variants

Each of the 72 ClinVar antithrombin, protein C and protein S deficiency variants has a neutral row for the reference genotype, so a person who does not carry the variant sees that result rather than no row.
