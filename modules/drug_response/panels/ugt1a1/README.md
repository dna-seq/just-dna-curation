# TEST — UGT1A1 pharmacogenomics, at ClawBio panel scope

A polygon rehearsal, one of thirteen built on 2026-09-20 to test whether the just-dna toolchain can
express each gene of ClawBio's `pharmgx-reporter` skill (`github.com/ClawBio/ClawBio`, commit
`a6078a8c`, `skills/pharmgx-reporter/pharmgx_reporter.py`) as a module. Nothing here is transcribed
from ClawBio: every haplotype, allele-function and diplotype row is drafted from the CPIC snapshot `cpic_snapshot_b0ffd4c6f010` through `draft_from_cpic`. ClawBio's panel only sets the **scope** — rs8175347 (`*28`, the TA-repeat) and rs4148323 (`*6`), so `alleles=["*1","*28","*6"]`: 6 of CPIC's 45 UGT1A1 diplotypes.
A UGT1A1 module meant for use rather than comparison would not narrow itself this way.

## What ClawBio's report says, and where it is here

ClawBio lists irinotecan and atazanavir. **Atazanavir** carries a CPIC phenotype-keyed recommendation
and is drafted as drug rows in `diplotypes.csv`. **Irinotecan** is absent: CPIC publishes no
recommendation for it, and ClinPGx's rsID-keyed rows are at rs4124874 and rs10929302, outside the
panel; its `*28`-keyed annotations are star-allele subjects with no rsID.

`*28` itself is a TA-repeat count: CPIC records it as `TA(8)` against `*1` = `TA(7)`. The format holds
repeat counts in `repeat_alleles.csv` (a binning table, count → phenotype) and star alleles in
`haplotypes.csv`, and nothing joins the two — a repeat bin cannot name a haplotype and
`allele_function.csv` has no repeat-count column — so "`*28` means TA(8)" has nowhere to be stated
(filed upstream as S106). `haplotypes.csv` therefore defines `*28` by nothing and the compiler warns.
ClawBio proxies the repeat with rs8175347 and says so in a `note`; neither project can call `*28`
from a SNP genotype honestly.

## What was checked

`enrich_module` resolved the defining loci and `verification.json` carries the
`rsid_coordinate_agreement` check over them; but because `draft_from_cpic` writes rsID and coordinate
together, the sidecar restates the authored coordinate as `source=authored` with no `ref`, `alts` or
VRS id beside it, so `compile` warns that no VRS id covers them (filed upstream as S104). `just-dna-enricher pgx --use non-commercial`
compared `allele_function.csv` against PharmVar and CPIC; the CPIC leg is a copy of the drafter's own
values and says so in `verification.json`.

## Licence

CPIC and ClinPGx data are CC BY-SA 4.0 with a no-sale clause; `licensing.csv` records
`declared_use = non_commercial` per source. This module may not be sold. The redistribution axis is
recorded and not gated by the compile step.
