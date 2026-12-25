# Muscle and strength (bodybuilding, version 2.0.5)

This module reads places in your DNA linked to lean mass in the arms and legs, to grip strength, and to being a power athlete.

Read it out of curiosity. The main study found 1,059 spots for lean mass, and all of them together explain about 15 % of the
differences between people. A single spot changes lean mass by a few hundredths of a standard deviation. Training, food, age
and sex matter far more. Nothing here is a talent test, a training plan or a diagnosis.

## What each section is

The report lists one section per entry below.

- **Lean mass:** the mass of the arms and legs that is not fat, mostly muscle, measured by electrical
  impedance in 450,243 UK Biobank participants (Pei 2020). Each spot moves it by a few hundredths of a standard
  deviation.
- **Grip strength:** how hard a person can squeeze a hand dynamometer, in UK Biobank; two spots for grip relative to body
  weight (Tikkanen 2018) and two for grip itself (Schoeler 2025).
- **Power athletes (weak evidence):** ACTN3, PPARGC1A and ADRB2, genes once proposed for sprint and power sport. Their
  studies compare athletes with non-athletes in small groups and disagree; none is a test of talent.

## How heritable is it

One row per report section. **Genes overall** (twin or family studies) says how much of the differences between people
comes from genes at all. **Common DNA spots** says how much of it spots like the ones in this module can see. When that
share is low, most of what genes do for that trait lies outside spots like these. Both figures describe differences across a
population: neither says how much one spot, or this module, tells about one person. "Not yet found" means no published
figure has been read yet for that exact measure; a figure for a related measure is labelled "related:" and never stands in for it. Each figure is for the section's own trait. A few spots in a section also carry a study of another trait,
because they lead two traits at once; that other trait's figure is in its own section or module, never this one. Where a
section holds rows of more than one trait, its row names each.

| Report section | Genes overall (twin or family studies) | Common DNA spots | What it means |
|---|---|---|---|
| Lean mass | not yet found | about 49 % (women; 0.476 in men) | Moderate |
| Grip strength | grip strength: about 56 % (family studies, meta-analysis of studies of relatives, isometric grip subgroup, 95% CI 0.46-0.67; lower at older ages; the figure the grip GWAS cites) | grip strength relative to body weight: about 13 % | Low to moderate |
| Power athletes (weak evidence) | about 66 % (British women twins; competed at county or national level in any sport, not power sports alone) | not yet found | High (genes overall; common spots not yet found) |

## What changed in 2.0.5

- **The nine polygenic scores are gone.** A polygenic score adds up many spots into one number and ranks a person within
  a reference group. Our own score catalogue grades eight of the nine Low. The ninth, PGS005315 for lean mass, was only
  ever tested on heart failure and on people stopping a blood pressure drug, so no published figure says how well it
  ranks anyone's muscle. A score comes back when one has been shown to work for the trait it names.
- **Study details in plain words.** How each study was done is now said without the shorthand its authors use.
- Seven spots that another of our modules also reports now name it. The 244 spots, what they show and how strong the
  evidence is are as in 2.0.2. The versions between were the registry's own recompiles and carried no change of ours.

## What changed in 2.0.2

- **Headlines say which way, not by how much.** A headline that read `Higher lean mass: 1 C (+0.02 SD)` now reads
  `Higher lean mass: 1 C`. Two hundredths of a standard deviation is not a quantity anyone can picture, and the
  abbreviation was one a reader had to decode; the measured value and its units stay in the study details under each
  row, unchanged. 478 headlines are affected, and no variant, value or tier moves.
- Rebuilt, so the artifact's digest differs from 2.0.1's for that reason too, with no change to the evidence. This
  was first described here as a rebuild on just-dna-format and just-dna-compiler 0.12.0; that was wrong. The build's
  own attestation reads `just-dna-enricher 0.11.0`, because the tool that enriches, validates and compiles a module
  carries its own libraries and is capped below 0.12.

## What changed in 2.0.1

- **Odds in words.** Texts that gave an odds ratio as "OR 1.30" now say "1.30 times the odds". Same variants, values and
  tiers as 2.0.0.
- Rows also found in another module name it (`also_in:`), so a reader adding up modules sees where one spot is counted
  twice.

## What changed in 2.0.0

The module was re-curated from antonkulaga/bodybuilding 1.0.4. Each claim rests on a verbatim quote of its paper.

- **231 lean-mass spots added.** Every spot of the main study that is genome-wide significant in men and in women alike, has an
  rs number and is a single-letter change.
- **Real values with P values.** The old module gave hand weights and one-phrase texts.
- **One wrong allele fixed.** PAPPA2 rs1044299 listed C and G; the two versions are C and T, so most people got no result.
- **Two wrong citations fixed.** SLC39A8 rs13107325 and FTO rs11642015 cited a paper that does not print them.
- **ACTN3, PPARGC1A and ADRB2** carry `weak_evidence`. ACTN3's T version is no longer called a risk. The studies of the other two
  disagree, so no effect is shown.
- **No per-variant weights.** Nothing is summed into a score.

## What is in it

| Trait | Tier | Variants | Source |
|---|---|---|---|
| Lean mass of arms and legs | B | 237 | Pei 2020 (PMID 33097823), 450,243 people |
| Grip relative to body weight | A 1, B 1 | 2 | Tikkanen 2018 (PMID 29691431), 334,925 people |
| Grip strength | B | 2 | Schoeler 2025 (PMID 40374629), 404,112 people |
| Power athlete status | C 1, D 2 | 3 | meta-analyses, PMIDs 38609671, 40845214 and 41574190; review, PMID 42931598 |
| **total** | | **244** | |

All the main studies cover UK Biobank participants of European ancestry. The lean-mass study adjusted for fat mass and not for
height, so some of its spots are about being taller. Spots that are insertions or deletions, or that stand out in one sex only,
are left for a later version.

## Authors

Created by an AI module creator (2026-08-19); re-curated from its sources by claude-opus-5-5 (2026-12-16).
