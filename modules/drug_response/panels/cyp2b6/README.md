# TEST — CYP2B6 pharmacogenomics, at ClawBio panel scope

A polygon rehearsal, one of thirteen built on 2026-09-20 to test whether the just-dna toolchain can
express each gene of ClawBio's `pharmgx-reporter` skill (`github.com/ClawBio/ClawBio`, commit
`a6078a8c`, `skills/pharmgx-reporter/pharmgx_reporter.py`) as a module. Nothing here is transcribed
from ClawBio: every haplotype, allele-function and diplotype row is drafted from the CPIC snapshot `cpic_snapshot_b0ffd4c6f010` through `draft_from_cpic`, and every `pharm_variants.csv` row from the ClinPGx snapshot `clinpgx_2026-08-05` through `draft_from_clinpgx`. ClawBio's panel only sets the **scope** — rs3745274 (`*9`) and rs28399499 (`*18`), so `alleles=["*1","*9","*18"]`: 6 of CPIC's 1,176 CYP2B6 diplotypes.
A CYP2B6 module meant for use rather than comparison would not narrow itself this way.

## What ClawBio's report says, and where it is here

ClawBio lists efavirenz, methadone and bupropion. **Efavirenz** carries a CPIC phenotype-keyed
recommendation and is drafted as drug rows in `diplotypes.csv`. **Methadone** has no CPIC row;
ClinPGx's level-3 annotations at rs3745274 land in `pharm_variants.csv` (nine genotype rows).
**Bupropion** is absent: its ClinPGx rows are star-allele subjects or at variants outside the panel.
(CPIC's sertraline recommendation names CYP2B6 as a second gene; ClawBio lists sertraline under
CYP2C19 only, and it is absent from both modules for the two-gene reason in S102.)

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
