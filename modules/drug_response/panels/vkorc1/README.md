# TEST — VKORC1 pharmacogenomics, at ClawBio panel scope

A polygon rehearsal, one of thirteen built on 2026-09-20 to test whether the just-dna toolchain can
express each gene of ClawBio's `pharmgx-reporter` skill (`github.com/ClawBio/ClawBio`, commit
`a6078a8c`, `skills/pharmgx-reporter/pharmgx_reporter.py`) as a module. Nothing here is transcribed
from ClawBio: every `pharm_variants.csv` row is drafted from the ClinPGx snapshot `clinpgx_2026-08-05` through `draft_from_clinpgx`. ClawBio's panel only sets the **scope** — rs9923231 (-1639G>A) only; the 60 ClinPGx rows at other VKORC1 variants were removed and the removal logged.
A VKORC1 module meant for use rather than comparison would not narrow itself this way.

## What ClawBio's report says, and where it is here

ClawBio's only VKORC1 use is warfarin, and warfarin is the one drug this run excludes by design: CPIC's
guideline is a dosing algorithm over CYP2C9 and VKORC1 together, and no table here holds a call over
two genes (RM28 upstream). What *is* expressible is VKORC1's own genotype → warfarin-sensitivity
annotation, and that is what this module carries: 15 ClinPGx rows (levels 1A, 1B, 2A) for rs9923231
across its three genotypes and warfarin, the same shape as `reference_examples/cyp2c9_warfarin_grch37/`.
ClawBio's three sensitivity phenotypes map onto those genotypes; the joint CYP2C9 × VKORC1 dose call
does not exist in either project as data.

## What was checked

`enrich_module` resolved the rsIDs against Ensembl. `just-dna-enricher clinpgx check` compared
`pharm_variants.csv` against the ClinPGx snapshot it was drafted from, so that leg is a copy against
itself and is honest only as a citation-pairing check.

## Licence

CPIC and ClinPGx data are CC BY-SA 4.0 with a no-sale clause; `licensing.csv` records
`declared_use = non_commercial` per source. This module may not be sold. The redistribution axis is
recorded and not gated by the compile step.
