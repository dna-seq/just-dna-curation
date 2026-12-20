# TEST — NUDT15 pharmacogenomics, at ClawBio panel scope

A polygon rehearsal, one of thirteen built on 2026-09-20 to test whether the just-dna toolchain can
express each gene of ClawBio's `pharmgx-reporter` skill (`github.com/ClawBio/ClawBio`, commit
`a6078a8c`, `skills/pharmgx-reporter/pharmgx_reporter.py`) as a module. Nothing here is transcribed
from ClawBio: every haplotype, allele-function and diplotype row is drafted from the CPIC snapshot `cpic_snapshot_b0ffd4c6f010` through `draft_from_cpic`, and every `pharm_variants.csv` row from the ClinPGx snapshot `clinpgx_2026-08-05` through `draft_from_clinpgx`. ClawBio's panel only sets the **scope** — rs116855232 (`*3`) and rs147390019 (`*2`), so `alleles=["*1","*2","*3"]`: 6 of CPIC's 276 NUDT15 diplotypes.
A NUDT15 module meant for use rather than comparison would not narrow itself this way.

## What ClawBio's report says, and where it is here

ClawBio defines NUDT15 (two variants, three phenotypes) and lists **no drug** for it — its thiopurine
recommendations are keyed on TPMT alone. CPIC keys thiopurines on TPMT *and* NUDT15 together, so the
same two-gene gap (S102) leaves `diplotypes.csv` with the six phenotype rows and no drug rows here
too. ClinPGx contributes rsID-keyed annotations at rs116855232 for azathioprine (level 1A) and
mercaptopurine (levels 1A and 3): nine genotype rows in `pharm_variants.csv`, which is more than
ClawBio says about NUDT15 at all.

`*2` is used but defined by nothing in `haplotypes.csv`: CPIC records its defining change (rs147390019,
an insertion) as `INS`, and `draft_from_cpic` skips it rather than writing the format's `<INS:n>` spelling —
a drafter gap, not a schema one — so validate warns that a caller can never emit it.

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
