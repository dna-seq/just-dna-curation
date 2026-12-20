# TEST — TPMT pharmacogenomics, at ClawBio panel scope

A polygon rehearsal, one of thirteen built on 2026-09-20 to test whether the just-dna toolchain can
express each gene of ClawBio's `pharmgx-reporter` skill (`github.com/ClawBio/ClawBio`, commit
`a6078a8c`, `skills/pharmgx-reporter/pharmgx_reporter.py`) as a module. Nothing here is transcribed
from ClawBio: every haplotype, allele-function and diplotype row is drafted from the CPIC snapshot `cpic_snapshot_b0ffd4c6f010` through `draft_from_cpic`, and every `pharm_variants.csv` row from the ClinPGx snapshot `clinpgx_2026-08-05` through `draft_from_clinpgx`. ClawBio's panel only sets the **scope** — rs1800460 (`*3B`), rs1142345 (`*3C`), rs1800462 (`*2`), so `alleles=["*1","*2","*3A","*3B","*3C"]`: 15 of CPIC's 1,225 TPMT diplotypes.
A TPMT module meant for use rather than comparison would not narrow itself this way.

## What ClawBio's report says, and where it is here

ClawBio lists azathioprine, mercaptopurine and thioguanine. All three are two-gene keyed: CPIC keys its recommendation on TPMT *and* NUDT15 phenotype together (`gene_count = 2` in the snapshot). No table in this format holds a call over two genes, and the drafter reports the pair as having no row (filed upstream as S102). ClawBio keys it on TPMT alone, a lossy reading of the guideline rather than a shape to copy.

So `diplotypes.csv` carries the 15 phenotype rows and **no drug rows**. ClinPGx contributes one
level-3 annotation for mercaptopurine at rs1142345 (three genotype rows in `pharm_variants.csv`);
azathioprine and thioguanine have no rsID-keyed ClinPGx row at the panel variants. Read beside
`test_clawbio_pgx_nudt15`, which is the other half of the same guideline.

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
