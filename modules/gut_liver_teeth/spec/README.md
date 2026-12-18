# Gut, liver and teeth (version 0.2.0)

This module reads places in your DNA linked to thirteen traits of the gut, the gullet, the liver and the teeth: common
complaints such as haemorrhoids and gallstones, measures such as liver fat, and a few conditions a doctor treats.

Nothing here is a diagnosis. Almost every effect is small: diet, body weight, alcohol, smoking, age and dental care matter far
more than any spot here. A doctor or a dentist finds these conditions by examination, a scan or a test.

## What is in it

| Section | Trait | Variants | Tiers | Source |
|---|---|---|---|---|
| Gut | Diverticular disease | 133 | A 2, B 131 | Wu 2023 (PMID 37492107) |
| Gut | Haemorrhoids | 100 | B 100 | Zheng 2021 (PMID 33888516) |
| Gut | Inguinal hernia | 71 | A 29, B 42 | Fadista 2022 (PMID 35680855) |
| Gut | Stool frequency | 12 | A 1, B 11 | Bonfiglio 2021 (PMID 34957435) |
| Gut | Irritable bowel syndrome | 5 | A 5 | Eijsbouts 2021 (PMID 34741163) |
| Gullet | Barrett's oesophagus | 17 | B 17 | Schröder 2023 (PMID 35882562) |
| Gullet | Eosinophilic oesophagitis | 10 | B 10 | Chang 2022 (PMID 34506852) |
| Liver | Gallstones | 56 | S 1, A 28, B 27 | Fairfield 2022 (PMID 34651315) |
| Liver | Primary biliary cholangitis | 38 | A 8, B 30 | Cordell 2021 (PMID 34033851) |
| Liver | Liver fat (MRI) | 17 | B 17 | Chen 2023 (PMID 37709864) |
| Liver | Alcohol-related cirrhosis | 4 | B 4 | Schwantes-An 2021 (PMID 32853455) |
| Liver | Liver iron (MRI) | 3 | A 3 | Wilman 2019 (PMID 31226389) |
| Teeth | Tooth decay | 2 | B 2 | Shungin 2019 (PMID 31235808) |

Every variant is a genome-wide significant lead of its study. S: the odds at least double, and another group confirms it.
A: confirmed in an independent sample, same version and direction. B: not confirmed that way, and the text says so.

## The largest effects

- **ABCG8 rs11887534 (D19H), gallstones:** 2.01 times the odds per copy in UK Biobank, 2.29 in FinnGen.
- **PNPLA3 rs2294915, alcohol-related cirrhosis:** 2.07 times the odds per copy, in heavy drinkers.
- **RHOG rs147702004, eosinophilic oesophagitis:** 1.95 times the odds per copy, in one study not yet confirmed elsewhere.
- **HFE rs1800562 (C282Y), liver iron:** 0.41 standard deviations more liver iron per copy. Two copies are the commonest
  cause of hereditary iron overload; a blood test of iron and ferritin checks it.
- **TM6SF2 and PNPLA3, liver fat:** 0.28 and 0.20 standard deviations more liver fat per copy.
- **The rest:** each spot changes the odds by less than about 1.6 times per copy, most by under 1.2 times.

Nothing is summed into a score.

## How heritable is it

| Trait | Share of the differences explained by common DNA spots |
|---|---|
| Haemorrhoids | about 5 % |
| Liver iron | about 7 % |
| Diverticular disease | about 11 % (36 to 46 % from family studies) |
| The other ten traits | no figure read yet |

Where a figure is known it is low: most of the differences between people come from something other than these DNA spots.

## What changed in 0.2.0

- Nine traits added: gallstones, irritable bowel syndrome, inguinal hernia, primary biliary cholangitis, Barrett's
  oesophagus, eosinophilic oesophagitis, stool frequency, alcohol-related cirrhosis and tooth decay (215 variants).
- Five spots that are leads for two of the module's traits carry both studies and say so.
- Tooth decay shows only the two spots found where a dentist counted the decay; 45 found only through self-reported
  dentures wait for later.

## Limits

- The studies were done almost entirely in people of European ancestry.
- Liver fat here is the fat fraction on an MRI scan of people in UK Biobank, not a diagnosis of fatty liver disease.
- Fifteen spots have a letter pair that reads the same on both DNA strands, and are marked so.
- Dental maturation in children, the bilirubin spot behind Gilbert's syndrome and other planned traits come later.

Made with AI help; no human has reviewed the rows.
