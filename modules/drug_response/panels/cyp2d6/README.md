# TEST — CYP2D6 pharmacogenomics, at ClawBio panel scope

A polygon rehearsal, one of thirteen built on 2026-09-20 to test whether the just-dna toolchain can
express each gene of ClawBio's `pharmgx-reporter` skill (`github.com/ClawBio/ClawBio`, commit
`a6078a8c`, `skills/pharmgx-reporter/pharmgx_reporter.py`) as a module. Nothing here is transcribed
from ClawBio: every haplotype, allele-function and diplotype row is drafted from the CPIC snapshot `cpic_snapshot_b0ffd4c6f010` through `draft_from_cpic`. ClawBio's panel only sets the **scope** — five SNPs, rs3892097 (`*4`), rs5030655 (`*6`), rs16947 (`*2`), rs1065852 (`*10`), rs28371725 (`*41`), so `alleles=["*1","*2","*4","*6","*10","*41"]`: 21 of CPIC's 16,290 CYP2D6 diplotypes, and none of the copy-number or hybrid alleles.
A CYP2D6 module meant for use rather than comparison would not narrow itself this way.

## What ClawBio's report says, and where it is here

ClawBio lists 23 CYP2D6 drugs. Ten carry a CPIC phenotype-keyed recommendation and are drafted as
drug rows in `diplotypes.csv`: codeine, tramadol, hydrocodone, tamoxifen, nortriptyline, desipramine,
paroxetine, venlafaxine, metoprolol, atomoxetine (adults and pediatrics kept apart by `clinical_context`).

Thirteen are absent, for three reasons:

- **amitriptyline, imipramine, doxepin, trimipramine, clomipramine** — CPIC keys its recommendation on CYP2D6 *and* CYP2C19 phenotype together (`gene_count = 2` in the snapshot). No table in this format holds a call over two genes, and the drafter reports the pair as having no row (filed upstream as S102). ClawBio keys it on CYP2D6 alone, a lossy reading of the guideline rather than a shape to copy.
- **oxycodone, fluoxetine, ondansetron, risperidone, aripiprazole, haloperidol, propafenone** — CPIC
  publishes no CYP2D6 recommendation for them on this snapshot (ondansetron's and aripiprazole's CPIC
  guidelines exist but are not in the recommendation table). ClinPGx holds clinical annotations for
  each, all keyed on star-allele subjects with no rsID (769 such rows skipped), so `draft_from_clinpgx`
  cannot key them either.
- **dextromethorphan** — ClinPGx's 15 rsID-keyed rows are all at rare variants outside ClawBio's five
  SNPs; at panel scope nothing lands. The drafted rows were removed and the removal logged.

ClawBio's own phenotype table is a lossy copy of CPIC's (three phenotypes where CPIC has five plus
activity scores); this module carries CPIC's, so `*1/*10` is what CPIC says it is.

`*6` is used in `diplotypes.csv` and `allele_function.csv` but defined by nothing in `haplotypes.csv`:
CPIC records its defining variant (rs5030655, a single-base deletion) as `DEL`, and `draft_from_cpic`
skips it rather than writing the format's own symbolic spelling `<DEL:1>` — a drafter gap, not a schema
one — so validate warns that a caller can never emit it. ClawBio calls `*6` from the same rsID with a
nucleotide it chose itself.

Five CPIC defining-variant positions disagree with Ensembl by one to six bases (rs765776661,
rs72549346, rs72549354, rs763609904, rs72549356, all on `*2`/`*4`/`*41`-family definitions rather than
ClawBio's five SNPs). `verification.json` records them under `rsid_coordinate_agreement`; the CPIC
positions were kept as drafted, because nothing here establishes which side is right — a decision
for a pilot, left open rather than conformed to either archive.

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
