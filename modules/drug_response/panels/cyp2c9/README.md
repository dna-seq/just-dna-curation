# TEST — CYP2C9 pharmacogenomics, at ClawBio panel scope

A polygon rehearsal, one of thirteen built on 2026-09-20 to test whether the just-dna toolchain can
express each gene of ClawBio's `pharmgx-reporter` skill (`github.com/ClawBio/ClawBio`, commit
`a6078a8c`, `skills/pharmgx-reporter/pharmgx_reporter.py`) as a module. Nothing here is transcribed
from ClawBio: every haplotype, allele-function and diplotype row is drafted from the CPIC snapshot `cpic_snapshot_b0ffd4c6f010` through `draft_from_cpic`, and every `pharm_variants.csv` row from the ClinPGx snapshot `clinpgx_2026-08-05` through `draft_from_clinpgx`. ClawBio's panel only sets the **scope** — rs1799853 (`*2`) and rs1057910 (`*3`), so `alleles=["*1","*2","*3"]`: 6 of CPIC's 2,850 CYP2C9 diplotypes.
A CYP2C9 module meant for use rather than comparison would not narrow itself this way.

## What ClawBio's report says, and where it is here

ClawBio lists eight CYP2C9 drugs. Six carry a CPIC phenotype-keyed recommendation and are drafted as
drug rows in `diplotypes.csv`: phenytoin (two contexts), celecoxib, flurbiprofen, piroxicam, meloxicam,
ibuprofen. **Diclofenac** has no CPIC row; ClinPGx's level-3 annotation at rs1057910 lands in
`pharm_variants.csv` (three genotype rows). **Naproxen** is absent: its ClinPGx annotations are keyed
on star-allele subjects or on rs780801862, outside the panel.

ClawBio does not carry warfarin here; CPIC's warfarin guideline is a dosing algorithm over CYP2C9 and
VKORC1 and has no phenotype-keyed row anywhere in the snapshot.

## What was checked

`enrich_module` resolved the defining loci and `verification.json` carries the
`rsid_coordinate_agreement` check over them; but because `draft_from_cpic` writes rsID and coordinate
together, the sidecar restates the authored coordinate as `source=authored` with no `ref`, `alts` or
VRS id beside it, so `compile` warns that no VRS id covers them (filed upstream as S104). `just-dna-enricher pgx --use non-commercial`
compared `allele_function.csv` against PharmVar and CPIC; the CPIC leg is a copy of the drafter's own
values and says so in `verification.json`.

`enrich_module` resolved the rsIDs against Ensembl. `just-dna-enricher clinpgx check` compared
`pharm_variants.csv` against the ClinPGx snapshot it was drafted from, so that leg is a copy against
itself and is honest only as a citation-pairing check.

## Licence

CPIC and ClinPGx data are CC BY-SA 4.0 with a no-sale clause; `licensing.csv` records
`declared_use = non_commercial` per source. This module may not be sold. The redistribution axis is
recorded and not gated by the compile step.
