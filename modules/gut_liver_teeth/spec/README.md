# Gut, liver and teeth (version 0.1.0)

This module reads places in your DNA linked to two common gut complaints, haemorrhoids and diverticular disease, and to two
liver measures, the amount of fat and the amount of iron in the liver as an MRI scan reads them. Gallstones, other gut and
liver conditions, and the teeth come in later versions.

Nothing here is a diagnosis. Every effect is small: diet, body weight, alcohol and age matter far more than any spot here.
A doctor finds these conditions by examination, a scan or a blood test.

## What is in it

| Trait | Variants | Tiers | Source |
|---|---|---|---|
| Diverticular disease | 133 | A 2, B 131 | Wu 2023 (PMID 37492107) |
| Haemorrhoids | 100 | B 100 | Zheng 2021 (PMID 33888516) |
| Liver fat (MRI) | 17 | B 17 | Chen 2023 (PMID 37709864) |
| Liver iron (MRI) | 3 | A 3 | Wilman 2019 (PMID 31226389) |

Every variant is a genome-wide significant lead of its study. A: confirmed in an independent sample, same version and
direction. B: not confirmed that way, and the text says so.

## The largest effects

- **HFE rs1800562 (C282Y), liver iron:** 0.41 standard deviations more liver iron per copy. Two copies are the commonest
  cause of hereditary iron overload (haemochromatosis); a blood test of iron and ferritin checks it.
- **PNPLA3 and TM6SF2, liver fat:** 0.20 and 0.28 standard deviations more liver fat per copy.
- **Haemorrhoids and diverticular disease:** each spot changes the odds by at most about 17 % per copy.

Nothing is summed into a score.

## How heritable is it

| Trait | Share of the differences explained by common DNA spots |
|---|---|
| Haemorrhoids | about 5 % |
| Liver iron | about 7 % |
| Diverticular disease | about 11 % (36 to 46 % from family studies) |
| Liver fat | no figure read yet |

These are low: most of the differences between people come from something other than these DNA spots.

## Limits

- The studies were done almost entirely in people of European ancestry.
- Ten spots have a letter pair that reads the same on both DNA strands, and are marked so.
- Liver fat here is the fat fraction on an MRI scan of people in UK Biobank, not a diagnosis of fatty liver disease.

Made with AI help; no human has reviewed the rows.
