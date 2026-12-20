# TEST — MTHFR pharmacogenomics, at ClawBio panel scope

A polygon rehearsal, one of thirteen built on 2026-09-20 to test whether the just-dna toolchain can
express each gene of ClawBio's `pharmgx-reporter` skill (`github.com/ClawBio/ClawBio`, commit
`a6078a8c`, `skills/pharmgx-reporter/pharmgx_reporter.py`) as a module. Nothing here is transcribed
from ClawBio: every `pharm_variants.csv` row is drafted from the ClinPGx snapshot `clinpgx_2026-08-05` through `draft_from_clinpgx`. ClawBio's panel only sets the **scope** — rs1801133 (677C>T) and rs1801131 (1298A>C); the nine ClinPGx rows at other MTHFR variants were removed and the removal logged.
A MTHFR module meant for use rather than comparison would not narrow itself this way.

## What ClawBio's report says, and where it is here

ClawBio lists methotrexate, with no phenotype table (its MTHFR entry carries genotype labels only).
CPIC publishes no MTHFR guideline. ClinPGx holds methotrexate annotations at both panel variants —
33 genotype rows in `pharm_variants.csv`, levels 2A, 3 and 4 — so this is a variant-grain module by
construction, which is the shape ClawBio's entry has too.

## What was checked

`enrich_module` resolved the rsIDs against Ensembl. `just-dna-enricher clinpgx check` compared
`pharm_variants.csv` against the ClinPGx snapshot it was drafted from, so that leg is a copy against
itself and is honest only as a citation-pairing check.

## Licence

CPIC and ClinPGx data are CC BY-SA 4.0 with a no-sale clause; `licensing.csv` records
`declared_use = non_commercial` per source. This module may not be sold. The redistribution axis is
recorded and not gated by the compile step.
