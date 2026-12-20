# TEST — DPYD pharmacogenomics, at ClawBio panel scope

A polygon rehearsal, one of thirteen built on 2026-09-20 to test whether the just-dna toolchain can
express each gene of ClawBio's `pharmgx-reporter` skill (`github.com/ClawBio/ClawBio`, commit
`a6078a8c`, `skills/pharmgx-reporter/pharmgx_reporter.py`) as a module. Nothing here is transcribed
from ClawBio: every `pharm_variants.csv` row is drafted from the ClinPGx snapshot `clinpgx_2026-08-05` through `draft_from_clinpgx`. ClawBio's panel only sets the **scope** — rs3918290 (`*2A`), rs55886062 (`*13`), rs67376798 (c.2846A>T); the 203 ClinPGx rows at other DPYD variants were removed and the removal logged.
A DPYD module meant for use rather than comparison would not narrow itself this way.

## What ClawBio's report says, and where it is here

ClawBio lists fluorouracil and capecitabine, and both land — but not the way the other modules do.
`draft_from_cpic` on DPYD writes **zero rows**: CPIC names DPYD alleles as HGVS strings
(`c.1905+1G>A (*2A)`) rather than star strings, and the drafter skips every one of them with a
warning (a known upstream gap, `module-draft` GUIDE § *What the PGx drafters drop*). The format
itself holds HGVS-named haplotypes — the drug-label pass joins on exactly these spellings — so this
is the drafter declining, not the schema. So there is no
`haplotypes.csv`, `allele_function.csv` or `diplotypes.csv`, and CPIC's activity-score phenotypes are
not here. What is here is ClinPGx: 30 `pharm_variants.csv` rows at the three panel variants — level 1A
for fluorouracil and capecitabine at all three, plus lower-level rows — one per genotype.

This is the module where ClawBio and the toolchain are closest to even: ClawBio's DPYD phenotype table
is three hand-written diplotype strings; this module has per-variant annotations and no diplotype
phenotype at all.

## What was checked

`enrich_module` resolved the rsIDs against Ensembl. `just-dna-enricher clinpgx check` compared
`pharm_variants.csv` against the ClinPGx snapshot it was drafted from, so that leg is a copy against
itself and is honest only as a citation-pairing check.

## Licence

CPIC and ClinPGx data are CC BY-SA 4.0 with a no-sale clause; `licensing.csv` records
`declared_use = non_commercial` per source. This module may not be sold. The redistribution axis is
recorded and not gated by the compile step.
