# TEST — CYP2C19 star alleles and CPIC drug recommendations, at ClawBio panel scope

A polygon rehearsal, one of thirteen built on 2026-09-20 to test whether the just-dna toolchain can
express each gene of ClawBio's `pharmgx-reporter` skill (`github.com/ClawBio/ClawBio`, commit
`a6078a8c`, `skills/pharmgx-reporter/pharmgx_reporter.py`) as a module. Nothing here is transcribed
from ClawBio: every row is drafted from the CPIC snapshot `cpic_snapshot_b0ffd4c6f010` through
`draft_from_cpic`, and ClawBio's panel only sets the **scope**.

## Scope, and why it is narrower than CPIC

ClawBio's CYP2C19 panel is four SNPs — rs4244285 (`*2`), rs4986893 (`*3`), rs28399504 (`*4`),
rs12248560 (`*17`). So this module is drafted with `alleles=["*1","*2","*3","*4","*17"]`: 15 of
CPIC's 666 CYP2C19 diplotypes. A CYP2C19 module meant for use rather than comparison would not
filter the allele set this way; `reference_examples/cyp2c19_star_alleles/` in `just-dna-format` is
that module.

## What ClawBio's report says, and where it is here

ClawBio lists ten CYP2C19 drugs. Eight carry a CPIC phenotype-keyed recommendation and are drafted
as drug rows in `diplotypes.csv`, every clinical context kept apart by `clinical_context`:
clopidogrel (three contexts), omeprazole, pantoprazole, lansoprazole, dexlansoprazole, citalopram,
escitalopram, voriconazole (adults and pediatrics).

Two are absent, for two different reasons:

- **sertraline** — CPIC's recommendation is keyed on CYP2C19 *and* CYP2B6 phenotype together
  (`gene_count = 2` in the snapshot). No table in this format holds a call over two genes, and the
  drafter reports the pair as having no row (filed upstream as S102). ClawBio keys it on CYP2C19
  alone, which is a lossy reading of the guideline rather than a shape to copy.
- **esomeprazole** — CPIC publishes no esomeprazole recommendation. ClinPGx holds six clinical
  annotations for it, all keyed on star-allele subjects with no rsID, so `draft_from_clinpgx`
  cannot key them either.

## What was checked

`enrich_module` resolved all five defining loci against Ensembl (authored coordinates agreed).
`just-dna-enricher pgx` compared `allele_function.csv` against PharmVar and CPIC. The five IUPAC
ambiguity codes CPIC records for `*2` were skipped rather than expanded, as the drafter reports.

## Licence

CPIC data is CC BY-SA 4.0 with a no-sale clause; `licensing.csv` records `declared_use =
non_commercial`. This module may not be sold.
