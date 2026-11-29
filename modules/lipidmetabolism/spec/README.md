# Lipid Metabolism (v2.0.0)

Which versions of your DNA shift blood cholesterol, triglycerides and lipoprotein(a), the blood fats
that drive narrowing of the arteries. Each result is one small piece of a picture that a routine blood
lipid test (and, once in life, an Lp(a) test) shows directly. Nothing here is a diagnosis.

Original expert curation: **Olga Borysova** (v1.x, 15 variants). v2.0.0 is an AI-assisted evidence
rebuild (2026-11-03) that keeps every one of her rows unchanged and adds the 2021–2026 GWAS and
functional-variant evidence described below. No human has reviewed the v2.0.0 additions yet.

## What is in the module

| Group (`method` column) | Variants | Genotype rows | Source |
|---|---|---|---|
| Legacy, expert-curated (`expert-curated`, curator `just-dna-seq`) | 15 | 45 | O. Borysova, v1.1.0 |
| Tier A — LDL-C / triglyceride GWAS index variants (`gwas-index-beta`) | 1,016 | 3,048 | Graham et al. 2021, *Nature* (GLGC, 1.65 M people, five ancestry groups), PMID 34887591 |
| Tier A — Lp(a) conditionally independent variants in *LPA* (`gwas-conditional-beta`) | 21 | 63 | Sinnott-Armstrong et al. 2021, *Nat Genet* (UK Biobank), PMID 33462484 |
| Tier B — functional / high-impact variants (`published-OR`) | 10 | 30 | PMIDs 29020353, 16554528, 24941081, 20032323, 28506971 |
| **Total** | **1,062** | **3,186** | 45 papers, 1,102 `studies.csv` rows, 854 gene labels |

Of the 1,016 Tier A variants, 802 are multi-ancestry index variants for LDL-C or triglycerides, and
214 are HDL-C index variants kept because the same variant also reaches p < 5×10⁻⁸ for LDL-C or
triglycerides. Across all 1,016, 430 are scored on LDL-C and 586 on triglycerides.

### Selection rule (Tier A)

1. **LDL-C and triglycerides — all of them.** Every multi-ancestry index variant with genome-wide
   significance (MR-MEGA p < 5×10⁻⁸) flagged `independent = yes` in GLGC 2021 Supplementary Table 5,
   for LDL-C (416) or log-triglycerides (461): 843 unique variants. No subsampling.
2. **HDL-C only where it also moves a causal lipid.** HDL-C index variants (461 not already in step 1)
   are kept only if the same variant has p < 5×10⁻⁸ for LDL-C or triglycerides in the GLGC
   multi-ancestry summary statistics (GWAS Catalog harmonised files GCST90239655 / GCST90239661), or
   for ApoB in any GWAS Catalog association: 225 qualified (via LDL-C/TG; none via ApoB alone),
   **236 excluded**, because raising HDL-C has not been shown to lower heart risk.
3. **Non-HDL-C and total-cholesterol-only index variants (445) are not included** (outside the rule;
   decision for a human).
4. **One set of rows per variant.** When a variant is significant for both LDL-C and triglycerides, the
   weight uses the trait with the larger |β|; the other trait is mentioned in the conclusion and
   recorded in `studies.csv`. 46 variants move LDL-C and triglycerides in opposite directions and carry
   `flags = pleiotropic`.
5. **Lp(a):** the 22 conditionally independent genome-wide significant variants mapped to *LPA* in
   GWAS Catalog GCST90019513; rs3798220 is authored once, in Tier B. These are joint-model
   (conditional) effects and carry `flags = conditional`.
6. **Legacy overlap:** where a GWAS index variant equals one of Olga Borysova's rsIDs (rs12740374,
   rs676210, rs429358, rs7412, rs1800961), her rows are kept and the GWAS evidence is added to
   `studies.csv` only.

### Tier B

| Gene | Variant | Effect allele | Published effect (CHD) | PMID |
|---|---|---|---|---|
| PCSK9 | R46L (rs11591147) | T | OR 0.77 per allele | 29020353 (also 16554528) |
| PCSK9 | Y142X (rs67608943), C679X (rs28362286) | G, A | HR 0.11 (carriers of either) | 16554528 |
| APOC3 | R19X (rs76353203), IVS2+1G>A (rs138326449), IVS3+1G>T (rs140621530), A43T (rs147210663) | T, A, T, A | OR 0.60 (carriers of any) | 24941081 (also 34548093) |
| LPA | rs10455872, rs3798220 | G, C | OR 1.70, 1.92 per allele | 20032323 |
| CETP | IVS14+1G>A (rs5742907) | A | OR 0.70 (PTV carriers; 0.69 in Japanese) | 28506971 |
| APOE | ε2/ε4 (rs7412 / rs429358) | — | Olga Borysova's legacy rows, unchanged | — |

Aggregate (carrier-of-any) estimates are applied to each variant in the group. ANGPTL3 and LPL
loss-of-function alleles were **not** authored as Tier B rows: the primary studies (PMID 28538136 for
ANGPTL3, OR 0.59; PMID 28267856 for LPL) report pooled carrier estimates for many ultra-rare alleles
without per-variant effect alleles. The ANGPTL3 and LPL loci are represented by their Tier A index
variants and by the legacy LPL rows (rs328, rs268).

## Weights — the module mixes three scales

Positive = favourable, negative = risk; a homozygote for the non-effect allele scores 0.0 (`neutral`).

* **Legacy rows** — Olga Borysova's curator-set values in [−3, 3].
* **Tier A rows** — `weight = −β × copies`, β in standard-deviation units of the trait per effect
  allele (GLGC: inverse-normal-transformed LDL-C or log-TG, METAL fixed-effect β; UK Biobank: SD of
  Lp(a)). Most rows are between 0.005 and 0.2 per copy.
* **Tier B rows** — `weight = −ln(OR) × copies` for coronary heart disease, capped to [−3, 3]
  (the PCSK9 nonsense homozygote rows hit the cap).

A summed "net weight" across this module is dominated by about a thousand tiny Tier A rows. It is **not**
a validated polygenic score and is not comparable with any other module. The `weighting:` block in
`module_spec.yaml` says the same.

## What this module does not duplicate

The ClinVar **cardio** module (just_dna_seq/cardio 2.0.0) already reports ClinVar pathogenic and
likely-pathogenic variants for monogenic familial hypercholesterolaemia (*LDLR*, *LDLRAP1*). None of
those rsIDs is authored here (all 1,062 candidates were checked against its 37,901 rsIDs; no overlap was
found), and *APOB*/*PCSK9* gain-of-function FH variants are not added. Read the two modules together.

## Limits

* GWAS effects are averages from mostly European samples (1.32 M of 1.65 M in GLGC; 273 k of 284 k
  in the Lp(a) study). Frequencies quoted in conclusions are estimated from the study's allele
  frequency under Hardy–Weinberg proportions.
* 124 strand-ambiguous (A/T, C/G) Tier A SNPs were kept because their effect-allele frequency is
  outside 0.40–0.60 and the GWAS Catalog harmonised GRCh38 file reports them on the forward strand
  (harmonisation codes 1, 2, 5 or 6); no gnomAD frequency table was produced in this enrichment run, so
  this orientation is not independently confirmed (provisional). 21 others were dropped.
* 24 indels were dropped because the study's allele spelling did not match the Ensembl GRCh38 record.
* Lp(a) per-variant effects are conditional on each other and on nearby variants and should not be
  added up as if independent.
* Conclusions were written from templates for the Tier A rows; the module-voice lay-reader and
  scientific reviews have not been run yet.

## Sources

Graham SE et al. *The power of genetic diversity in genome-wide association studies of lipids.*
Nature 2021 (PMID 34887591; Supplementary Table 5 = `41586_2021_4064_MOESM4_ESM.xlsx`, sheet
"ST.5 Multiancestry Results"; GWAS Catalog GCST90239649/55/61). Sinnott-Armstrong N et al. *Genetics of
35 blood and urine biomarkers in the UK Biobank.* Nat Genet 2021 (PMID 33462484; GCST90019513). Tier B
papers as in the table above. Searches for 2023–2026 lipid, ApoB and Lp(a) GWAS (PubMed, Europe PMC,
web) found no larger multi-ancestry LDL-C/TG meta-analysis with a published index-variant table; the
2025 GLGC review (PMID 39602359) summarises the consortium's results as over 923 loci from more than
1.65 million individuals, i.e. the 2021 study used here.

## Changelog

* **2.0.0** (2026-11-03, AI-assisted) — tiered evidence rebuild (Tier A GWAS, Tier B functional,
  legacy kept), `weighting:` declared, authorship recorded.
* 1.1.0 — Olga Borysova's expert-curated module (15 variants).

## Evidence tiers

Every variant carries an evidence tier in `flags` (`tier:S` … `tier:D`) and in `priority`
(S = high, A = medium, B/C/D = low). The tier never changes `weight`. Most variants in this module are
weak signals, so the top tier is **S**, kept for the few variants that matter on their own. New (2026) rows
also start their conclusion with the tier's label.

| Tier | Meaning | Variants (of which legacy) |
|---|---|---|
| S | Strong evidence: an effect large enough to matter on its own (OR/HR ≥ 1.5 or ≤ 0.67, or ≥ 0.5 SD), robustly supported | 10 (1) |
| A | Well established, small effect (research grade): genome-wide significant in the anchor GWAS and in ≥ 1 further publication, same direction | 341 (11) |
| B | Single-study signal, small effect (research grade): genome-wide significant in the anchor GWAS only | 711 (3) |
| C | Early evidence (research only): not genome-wide significant for this trait | 0 (0) |
| D | Not supported: contradicted, or null in large GWAS / meta-analysis | 0 (0) |

S holds the variants that move a lipid by half a standard deviation or more, or change coronary risk by 1.5-fold or more: APOE ε2, the PCSK9 and APOC3 loss-of-function alleles and the main LPA variants. Replication was read from the GWAS Catalog (REST v2, retrieved 2026-11-03; cohorts of different
publications may overlap). `also_in:<module>` marks the 29 variants that also appear in another just-dna
module. Summing weights across modules counts those twice. The rules are adapted from the Longevity Map v2
requirements (`docs/longevitymap_v2/`).

## Corrections to the original expert-curated rows

The 2026 audit of the Generation I content (Supplementary Table S14 of the Just-DNA-Lite paper) found errors that were still present in v1.1.0. Version 2.0.0 corrects them, changing only the cell that was wrong. Each change is recorded with its reason in `provenance.json` and `logs/authoring.log`.

| Variant | Genotype | Field | What was wrong |
|---|---|---|---|
| rs429358 | C/T | conclusion | the conclusion ended mid-sentence ('Some studies') |

### Gene column for GWAS rows

The GWAS index variants' gene cell names the HGNC gene the variant lies in (33 variants), or the nearest HGNC protein-coding gene when it is within 100 kb (13 variants, flag `gene:nearest`). Otherwise the cell is blank (28 variants), with the nearest gene and its distance in `flags` (`nearest_gene:`, `nearest_kb:`). Neither is a claim that the gene causes the effect. The anchor study's own label is kept as `gwas_label:`.
