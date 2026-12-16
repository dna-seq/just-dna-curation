# Bodybuilding genetics (lean mass and strength): requirements

Draft 1, 2026-12-16, by the module seat, on the lead's assignment (650656810) after Anton asked whether the fitness modules
were validated, extended and fixed. Anton reads and corrects it; the defaults under "Decisions" hold until he does.

## What the module reports

Places in the reader's DNA linked to lean mass of the arms and legs, to grip strength, and to being a power athlete, for a
curious reader. Every effect is small, and training, food, age and sex matter far more. Nothing is a diagnosis, a talent
test or a training plan.

## Seed list

- The 13 variants of antonkulaga/bodybuilding 1.0.4, each re-read against its source.
- Lean mass, added: the Tier 1 primary leads of Pei 2020 (PMID 33097823, Supplementary Data 2), those genome-wide significant
  in men and in women alike, which have an rs number and are single-letter changes.

## What counts as evidence

| Tier | Holds when |
|---|---|
| A | genome-wide significant, and the same allele and direction in a separate sample |
| B | genome-wide significant in one study (for lean mass, in both sexes of UK Biobank) |
| C | a candidate gene with a supporting meta-analysis that does not hold in every population |
| D | contradicted, conflicting or null |

Lean mass, absolute grip strength and grip strength relative to body weight are separate traits with separate units. Men and
women of one biobank are not independent samples: they set B, not A. Muscle-fibre studies of a few hundred people support no tier.

## Decisions

1. Weights: none (the new-module default). 2. Candidate genes: kept and flagged `weak_evidence`, as Anton decided for vo2max.
3. Leads significant in one sex only, secondary signals and insertions or deletions: left out of this version.
