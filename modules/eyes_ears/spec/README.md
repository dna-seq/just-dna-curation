# Eyes and ears (version 0.1.1)

This module reads places in your DNA linked to three eye conditions and to the thickness of the cornea, the clear front of the
eye. The ear and balance traits come in a later version.

Nothing here is a diagnosis. An eye specialist finds each of these conditions by looking, and an eye pressure and optic nerve
check finds glaucoma early whatever your DNA says.

## What is in it

| Trait | Variants | Tiers | Source |
|---|---|---|---|
| Open-angle glaucoma | 121 | S 1, A 113, B 7 | Gharahkhani 2021 (PMID 33627673) |
| Corneal thickness | 70 | A 36, B 34 | Choquet 2020 (PMID 32528159) |
| Keratoconus | 34 | A 6, B 28 | Hardcastle 2021 (PMID 33649486) |
| Fuchs corneal dystrophy | 12 | S 1, A 6, B 5 | Gorman 2024 (PMID 38582945) |

Every variant is a genome-wide significant lead of its study. S: the odds at least double, and other samples confirm it. A:
confirmed in an independent sample. B: not confirmed that way, and the text says so.

## The two large effects

- **MYOC rs74315329, glaucoma:** 5.47 times the odds with the rare version.
- **TCF4 rs11659764, Fuchs dystrophy:** 7.15 times the odds with the less common version. This spot is a marker. It does not show the length of the
  DNA repeat thought to cause the disease.

All other effects are small. Nothing is summed into a score.

## How heritable is it

| Trait | Share of the differences explained by genes |
|---|---|
| Corneal thickness | 68 to 95 % in twin studies |
| Open-angle glaucoma | 17 to 81 % across family studies |
| Fuchs dystrophy | about 43 %, very uncertain |
| Keratoconus | no figure read yet |

## What changed in 0.1.1

- The two spots named by position (GTF2E2 and NPEPPS, both one-letter deletions) now carry their study's evidence; in 0.1.0
  their study lines had lost the spot's position.
- Four glaucoma rows say plainly that a separate group did not confirm the link; four more, where it fell just short, say it
  did not clearly show it.

## Limits

- Four glaucoma spots on the X chromosome are left out until the report can show a man's single copy.
- For Fuchs dystrophy and for MYOC the studies do not say how two copies differ from one, so no figure is given per copy.
- Eleven spots have a letter pair that reads the same on both DNA strands, and are marked so.

Made with AI help; no human has reviewed the rows.
