# Cognitive & Intelligence

Curated variants with known biological mechanisms affecting cognition, memory, learning, and brain
development. Each SNP was selected because its gene has an understood role in the brain, not merely
because it reached genome-wide significance in a GWAS. 32 SNPs across 31 genes, plus three
published polygenic scores from the PGS Catalog.

## What this module covers

| Category | Genes | What they do |
|---|---|---|
| APOE / cognitive aging | APOE, TOMM40, NECTIN2, APOC1, BCAM | Lipid transport, mitochondrial import, and cell adhesion in the APOE locus — the strongest common-variant risk region for Alzheimer disease |
| Neurotransmitter signaling | COMT, DRD2, ANKK1, HTR2A | Dopamine metabolism, D2 receptor density, serotonin receptor — reward learning, executive function, memory consolidation |
| Synaptic structure | BSN, SNAP25, NRXN1 | Presynaptic scaffolding, vesicle fusion, synapse formation — the physical machinery of neurotransmission |
| Synaptic plasticity | GRIN2A | NMDA receptor subunit — the molecular switch for long-term potentiation |
| Brain development | MEF2C, NEGR1, TCF4, RBFOX1, CELF4, LRRN2, NT5DC2, SLC39A8 | Neuronal differentiation, neurite outgrowth, Wnt signaling, RNA splicing, ion-channel regulation, zinc transport |
| Memory / hippocampal | FASTKD2, KIBRA, SH2B1 | Hippocampal volume, PKMzeta-dependent memory consolidation, BDNF/TrkB signaling |
| Neuroplasticity | BDNF | Activity-dependent neurotrophic factor secretion |
| Neurodegeneration / tau | MAPT | Microtubule-associated protein tau — axonal transport, neurodegeneration |
| Longevity / stress response | FOXO3 | Oxidative-stress resistance, autophagy, neuronal proteostasis |
| Stress response | FKBP5 | Glucocorticoid receptor sensitivity — cortisol feedback and stress-dependent cognition |
| Epigenetic regulation | TET2-AS1 | DNA demethylation via TET2 — activity-dependent gene regulation in neurons |
| Gene regulation | MIR2113 | microRNA — coordinated post-transcriptional dosage control |
| Social cognition | OXTR | Oxytocin receptor — empathy, social perception, emotional reactivity |

## Files

| Table | Rows | What it holds |
|---|---:|---|
| `variants.csv` | 96 | 32 SNPs x 3 genotypes, each with a biological conclusion and a normalized weight |
| `studies.csv` | 89 | GWAS Catalog citations + candidate-gene studies, with PMID |
| `pgs.csv` | 3 | Published polygenic scores from the PGS Catalog (PGS003724, PGS001919, PGS001232) |
| `resolution.csv` | 32 | rsID to GRCh38 coordinates, 51 VRS allele IDs |
| `literature.csv` | 32 | PMID existence checks |
| `sources.csv` | 5 | GWAS Catalog, dbSNP, gnomAD, PubMed, SNPedia |

## How this module was built

This module was authored using [just-module-creator](https://github.com/longevity-genie/just-module-creator),
an MCP-based AI coauthoring tool for the [just-dna](https://github.com/longevity-genie/just-dna-format)
annotation format.

### Pipeline

1. **Variant discovery.** 1613 GWAS Catalog hits for intelligence, educational attainment, cognitive
   function, reaction time, episodic memory, and mathematical ability were downloaded (p < 5e-8).
2. **Biological filter.** Each SNP's gene was checked for a known biological role in the brain. Only
   24 SNPs in genes with understood neuroscience — synaptic transmission, neurodevelopment,
   neurodegeneration, neurotransmitter metabolism — were kept. The other ~1589 statistically
   significant but biologically uncharacterized loci were discarded.
3. **Candidate-gene expansion.** 8 classic cognition variants from the neuroscience literature were
   added: COMT Val/Met, BDNF Val66Met, KIBRA, APOE-e2, DRD2/ANKK1 TaqIA, SNAP25, FKBP5, and OXTR.
   PMIDs for each were found via `literature_search`.
4. **Genotype authoring.** Three genotypes per SNP (hom-ref, het, hom-alt). Each `conclusion` was
   written to explain what the gene does in the brain and how the variant changes it.
5. **Resolution.** `enrich_module` resolved all 32 rsIDs to GRCh38 coordinates via the Ensembl
   variations cache, minting 51 VRS allele IDs. Zero ref mismatches, zero stale rsIDs.
6. **Literature verification.** `enrich_literature_pass` confirmed all 32 PMIDs exist and are
   retrievable from NCBI.
7. **Weight normalization.** See "Weight scale" below.
8. **PGS integration.** Three published polygenic scores for intelligence were added from the PGS
   Catalog.
9. **Validation and compilation.** `validate_module(strict=True)` and `compile_module(strict=True)`
   via the just-dna-compiler. All coordinates produced by resolution, never hand-authored.

### Tools used

| Step | Tool |
|---|---|
| Scaffold the spec directory | `scaffold_module` |
| Find studies and PMIDs | `literature_search`, `lookup_citation` |
| Check variant alleles | `lookup_variant` |
| Lint rows before writing | `lint_rows` |
| Resolve rsIDs to coordinates + VRS | `enrich_module` |
| Verify PMIDs | `enrich_literature_pass` |
| Validate and compile | `validate_module`, `compile_module` |
| Pre-flight publish | `registry_check` |
| Publish | `registry_publish` |

All tools are from the `just-module-creator` MCP server. The enricher used the local Ensembl
variations cache (~14 GB) for offline coordinate resolution.

## Where these SNPs came from

Two sources, combined:

1. **GWAS Catalog** (24 SNPs): genome-wide significant hits (p < 5e-8) for intelligence,
   educational attainment, cognitive function, reaction time, episodic memory, and mathematical
   ability. From an initial set of 1613 GWAS hits, we kept only SNPs in genes with understood
   biological roles in the brain — discarding the ~1589 statistically significant but biologically
   uncharacterized loci.

2. **Candidate-gene literature** (8 SNPs): well-characterized cognition variants from decades of
   neuroscience research — COMT Val/Met, BDNF Val66Met, KIBRA, APOE-e2, DRD2/ANKK1 TaqIA,
   SNAP25, FKBP5, and OXTR. Each has a known molecular mechanism and replicated cognitive
   associations.

## Polygenic scores

Three published PGS Catalog scores for intelligence, all EUR-trained on UK Biobank:

| PGS ID | Trait | Variants | Method | Publication |
|---|---|---:|---|---|
| PGS003724 | Intelligence quotient | 6,683,248 | SBLUP | Hatoum 2022, Biol Psychiatry |
| PGS001919 | Fluid intelligence | 26,145 | LDpred2 | Prive 2022, Am J Hum Genet |
| PGS001232 | Fluid intelligence | 10,055 | snpnet | Tanigawa 2022, PLoS Genet |

All marked `research_only`. Portability to non-European ancestries is limited (R2 drops 3-10x).

The variants in `variants.csv` and the PGS scores in `pgs.csv` serve different purposes. The 32
annotated variants give individually interpretable biology — "this gene does X in the brain, and
this allele changes it." The PGS scores give a quantitative aggregate across thousands of loci,
most of which have no individual biological interpretation. A consumer can use either or both.

## Weight scale

`weight` is a normalized wellness-style score: positive = protective for cognition, negative = risk.

- **GWAS-derived SNPs** (24): standardized GWAS betas, averaged across studies per SNP. Where a
  study reported IQ-point betas (|b| > 0.5), the value was divided by 15 to convert to an
  approximate SD scale. The 90th percentile of absolute standardized betas (~0.08) maps to
  weight ±1.0; values above are log-compressed, capped at ±1.5.
- **Candidate-gene SNPs** (8): editorial weights assigned from the literature, on the same
  approximate SD scale. COMT and OXTR get weight=0 (balanced or context-dependent effects).
- **Reaction-time betas** (GRIN2A, MAPT): sign was inverted, since lower reaction time = better
  cognitive performance = protective direction.
- **Heterozygotes** get 62.5% of the homozygous weight; reference genotypes get 0.

This is an interpretive score for individual variants, not a polygenic risk score. For quantitative
PRS, use the published scores in `pgs.csv`.

## Curation notes

- Every conclusion explains *what the gene does in the brain* and *how this variant changes it*,
  not just "associated with trait X at p < 5e-8."
- **APOE** is represented by both rs429358 (e4 risk allele) and rs7412 (e2 protective allele),
  giving the full three-isoform picture.
- **Direction** is set to protective/risk only where the biology is clear (e.g., APOE-e4 = risk for
  cognitive decline, BDNF Met = risk for memory impairment). Most GWAS-derived SNPs keep
  direction=unknown because the trait direction is genuinely ambiguous for cognition measures.
- **Effect sizes** in `studies.csv` are the original published betas (not normalized). The `weight`
  column in `variants.csv` is a derived, normalized score — see Weight scale above.
- **Authorship** is `ai-module-creator` (role: created, kind: [ai, agent]). No human reviewer has
  audited this module yet. The conclusions and weight assignments are the agent's interpretation of
  the published literature, not a geneticist's clinical judgement.
