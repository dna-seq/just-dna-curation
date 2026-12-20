# TEST — CYP1A2 pharmacogenomics, at ClawBio panel scope

A polygon rehearsal, one of thirteen built on 2026-09-20 to test whether the just-dna toolchain can
express each gene of ClawBio's `pharmgx-reporter` skill (`github.com/ClawBio/ClawBio`, commit
`a6078a8c`, `skills/pharmgx-reporter/pharmgx_reporter.py`) as a module. Nothing here is transcribed
from ClawBio: every `pharm_variants.csv` row is drafted from the ClinPGx snapshot `clinpgx_2026-08-05` through `draft_from_clinpgx`. ClawBio's panel only sets the **scope** — rs762551 (`*1F`) and rs2069514 (`*1C`); the five ClinPGx rows at rs72547516 were removed and the removal logged.
A CYP1A2 module meant for use rather than comparison would not narrow itself this way.

## What ClawBio's report says, and where it is here

ClawBio lists clozapine. CPIC publishes no CYP1A2 guideline, so there is nothing to draft into the
diplotype tables and this module has no `haplotypes.csv`. ClinPGx holds level-3 clinical annotations
for clozapine at rs762551: six genotype rows in `pharm_variants.csv`. rs2069514 has no rsID-keyed
clozapine annotation, so ClawBio's `*1C` half of the panel is not represented. ClawBio's four
metabolizer phenotypes for CYP1A2 are its own construction and are not in any source this module reads.

## What was checked

`enrich_module` resolved the rsIDs against Ensembl. `just-dna-enricher clinpgx check` compared
`pharm_variants.csv` against the ClinPGx snapshot it was drafted from, so that leg is a copy against
itself and is honest only as a citation-pairing check.

## Licence

CPIC and ClinPGx data are CC BY-SA 4.0 with a no-sale clause; `licensing.csv` records
`declared_use = non_commercial` per source. This module may not be sold. The redistribution axis is
recorded and not gated by the compile step.
