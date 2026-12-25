# Metabolism and kidneys, version 0.1.0

A module about urate in the blood. Urate is a waste product the body makes as it recycles old cells and digests some
foods, and the kidneys clear most of it. When the level stays high for years, crystals can form in a joint, which is
gout. Each row says which version of a DNA spot went, on average, with a slightly higher or lower urate level among the
participants of one very large study. **Most effects here are tiny.** Half of the spots move the level by 0.02 mg/dl or
less, where a usual level is about 5 mg/dl; twelve move it by 0.1 mg/dl or more, and the largest by about 0.4 mg/dl.
Nothing in this module tells a person what their urate level is, or whether they will have gout. Not a diagnosis. A
blood test measures the level itself, and kidney function, body weight, alcohol and some medicines move it too.

This module reports the urate level only for now. Its plan also covers gout as a diagnosis, kidney stones, kidney
function, type 2 diabetes, weight and waist, and fatty liver; those sections wait for their studies to be read, and
will arrive in later versions.

Curated in just-dna-curation from `modules/metabolism_kidneys/`: what the module reports and what counts as evidence
are in its `REQUIREMENTS.md`, each variant's reading in `rows/`, the order of work in `PROGRESS.md`.

## What each trait is

- **Urate in the blood: the waste product that causes gout when it stays high:** the amount of urate in a blood
  sample, in milligrams per decilitre (mg/dl). The rows come from a study that pooled 1,029,323 people of several
  ancestries, most of them European or East Asian, and found 351 places in the DNA; 348 are listed here. The study
  gives each figure for one version of a spot against the other, and does not say how two copies compare with one, so
  no figure here is "per copy". The study did not check its findings again in a separate group of people, so every
  row rests on that one study.

## How heritable is it

One row per report section. **Genes overall** (twin or family studies) says how much of the differences between people
comes from genes at all. **Share explained by common DNA spots** says how much of it spots like the ones in this
module can see. Both figures describe differences across a population: neither says how much one spot, or this
module, tells about one person.

| Report section | Genes overall (twin or family studies) | Share explained by common DNA spots | What it means |
|---|---|---|---|
| Urate in the blood: the waste product that causes gout when it stays high | 30 to 70 % (as the study's introduction gives it from an earlier source, which this module has not read itself) | about 9 % in Europeans and about 12 % in East Asians (8.74 % and 11.87 %, in the study these rows come from) | Moderate: genes matter for the level, and the common spots found so far explain a small part of that |

## What changed in 0.1.0

The first release: 348 places in the DNA, in one section, from one study. No polygenic score yet.

## How the rows were chosen, for anyone checking the module's work

- **Source.** Cho 2024 (PMID 38658550), Supplementary Data 2: the 351 leads of its cross-ancestry meta-analysis of UK
  Biobank, the CKDGen consortium's earlier results and the Korean Genome and Epidemiology Study. Each effect allele's
  frequency comes from the summary statistics the authors deposited (GWAS Catalog GCST90319904), because the table
  prints none.
- **Three leads are left out.** rs62257806, whose rs number and position disagree, and rs587601104 and rs10910845,
  where the strand differs between GRCh37 and GRCh38.
- **Tiers.** All 348 rows are tier B: a lead of the source study, genome-wide significant there only. The 22,607
  further Koreans in the paper served a score, not a replication. The study contains UK Biobank and CKDGen, so a later
  study that reuses either cannot confirm a lead.
- **Units and model.** The paper states mg/dl for its own UK Biobank and Korean analyses and does not state the unit of
  the consortium results it pools with them. It states no dosage model, so `effect_model` is unknown.
- **Effect alleles are not re-oriented.** The effect allele is exactly the one the table prints.
- **Strand.** Twelve A/T or C/G spots carry `strand_unconfirmed`: for them, a reader with two copies of one letter is
  told the study's letters cannot be lined up with theirs, and is given no result.
- **No weights.** Every result is marked neutral, whichever way it points, and nothing here is added up.
- **A level, not a diagnosis.** Gout as a diagnosis waits for a study of diagnosed people.
