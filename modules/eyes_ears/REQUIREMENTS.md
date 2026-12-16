# Eyes and ears: requirements

Draft 1, 2026-12-13, by the curator, from the scout's module plan (`scout/MODULE_IDEAS.md`, v6 row 3, and the scout
queue's entries for this module, 2026-11-30). Anton reads and corrects it; he is not asked to write it. What it lists
under "Decisions" is the author's; each carries the default the work follows until he says otherwise.

**Amended 2026-12-16** by the model-reviewer's plan review (649633018, accepted); where the text below differs, this holds:

- First release: glaucoma and the cornea (Fuchs dystrophy, corneal thickness, keratoconus). Corneal biomechanics, ears and
  balance come later, each only if it stands on its own.
- A variant's displayed trait follows the release question, never the smaller P across traits, and no tier passes from one
  trait to another.
- Only direct genome-wide leads are released; tier C and multi-trait-only findings stay in a research queue. Tier D needs
  convincing contrary evidence. Tier A waits while a replication sample's independence is unknown.
- Rows are written for the less common allele, as skin_looks' melanoma ones are.
- The TCF4 spot is reported as a marker; no text infers the repeat's length.

## What the module reports

Where the reader's DNA sits on traits and common conditions of the eye and the ear, each from the largest genome-wide
study of that trait the scout found. Sections, one per trait:

| Section | Trait | Source GWAS (scout queue) |
|---|---|---|
| eye pressure | primary open-angle glaucoma | Gharahkhani 2021, PMID 33627673; Lo Faro 2024, PMID 38382466 |
| cornea | central corneal thickness | Choquet 2020, PMID 32528159 |
| cornea | corneal hysteresis, corneal resistance factor | Simcoe 2020, PMID 32716492 (Decision 2) |
| cornea | keratoconus | Hardcastle 2021, PMID 33649486 |
| cornea | Fuchs corneal dystrophy | Gorman 2024, PMID 38582945 |
| ear | otosclerosis | Rämö 2023, PMID 36653343 |
| ear | tinnitus | Bhatt 2022, PMID 36581688 |
| balance | vertigo | Skuladottir 2021, PMID 34620984 |

Almost every effect is small and none is a diagnosis: a result says which version of a DNA spot went, on average,
with more or less of a trait in the study's participants. Glaucoma, keratoconus, Fuchs dystrophy and otosclerosis are
health conditions: their rows say that an eye or ear specialist assesses them, and the glaucoma rows that an eye
pressure and optic nerve check finds it early whatever the DNA says. The Fuchs dystrophy spot at TCF4 is the one large
effect here and its rows say so plainly (Decision 1).

## Seed list

There is no published version and no seed (`seed/` holds only headers). The rows are written from the source
studies, each study's own genome-wide significant lead variants (P < 5e-8, the independent leads the paper reports),
taken from its tables or supplement, never from memory or the GWAS Catalog alone. Every row is verdict `added`.

- **One independent signal, one row.** Each lead the paper calls independent is a row; a variant reported only as
  correlated with a lead is not a row. Two studies of one trait reporting one signal (the two glaucoma studies) give
  one row with both studies.
- **A variant in two traits** (a corneal thickness spot that is also a keratoconus or glaucoma spot) is one row with
  both studies and a `locus_overlap:` flag, the row's trait the one with the smaller P, the other trait's studies
  kept.
- **Corneal hysteresis and resistance factor** take the leads from the paper itself; the two DNA Complete reports'
  copies returned no text.

## What counts as evidence

| Tier | Holds when |
|---|---|
| S | an effect large enough to read on its own (OR ≥ 2 per allele for a condition), robustly replicated: the TCF4 Fuchs spot if its source and a later study bear it out |
| A | a lead of the source GWAS that replicated: in the paper's own independent replication sample, or genome-wide significant in a later GWAS of the same trait with a sample independent of the source's, same allele and direction |
| B | a lead of the source GWAS, genome-wide significant there only |
| C | not genome-wide significant for the trait (a suggestive lead the paper lists, a candidate variant) |
| D | contradicted: the opposite direction, or null, in a larger study of the same trait |

- **Replication** is read from the paper first (its replication cohort and table): P < 0.05 with the same allele and
  direction in a cohort independent of the discovery sample. A later GWAS counts only when its sample is not the
  source's (UK Biobank, FinnGen and 23andMe recur across these traits; the row says which).
- **Effect numbers** come from the paper's own table, the table and row named; the unit is the paper's (an odds ratio
  per allele for a condition, a beta on the paper's scale for corneal measures), confirmed from its Methods.
- **Significance labels**: `significant` at P < 5e-8, `suggestive` at P < 1e-5, else `not_significant`.
- **Ancestry is said**: Lo Faro 2024's ancestry-specific glaucoma loci carry the ancestry they were found in, and
  their text says they may not apply to other ancestries.
- **A row is dropped** when its effect allele cannot be resolved on GRCh38 (the source's pair is not the record's).
  An A/T or C/G pair at a frequency between 0.4 and 0.6 is kept with `strand_unconfirmed`, as in sleep_rhythm_quirks.
- **Small single-cohort studies** (under 3,000 cases) stay at B at most until an independent study replicates them,
  and their text says the study was small.
- **A predictor score is no evidence** for a row (docs/FORMATS.md).

## What each row carries (for the row format)

- `trait` (one of the section traits) and `tier` with its cites;
- `effect_allele`, `effect_size`, `effect_measure` (OR or beta), `effect_unit`, `direction`, from the source;
- no per-variant weights (`scale: none`, D9): every genotype state `neutral` but for a tier S row, whose risk genotypes
  say so; the report shows direction and tier, never a sum (Decision 3);
- `gene` as in sleep_rhythm_quirks (the paper's gene, else the VEP gene, else the nearest protein-coding gene; a label,
  never a causal claim);
- `ancestry`; `locus_overlap:` and `also_in:<module>` where they apply;
- a verbatim quote (the paper's table row) for every effect claim.

## Order of curation

1. The vocabulary (`vocab.yaml`): traits, tiers, flags.
2. Fuchs dystrophy first (the one large effect), then the rest, largest study first: glaucoma, corneal thickness,
   corneal biomechanics, keratoconus, otosclerosis, tinnitus, vertigo. Each source's lead table read once into its
   note, the rows generated from it and checked by `curate check`, a sample reviewed by a second model.
3. Replication (A against B), trait by trait, from each paper's replication table, then from later GWAS.

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **The TCF4 Fuchs spot.** The risk at TCF4 is reported to come from an expanded repeat (CTG18.1, to be confirmed from the source) that a
   SNP only tags; a genotyping file cannot read the repeat itself. Default: the tagging SNP is reported as the study
   gives it, at tier S only if replicated, and its text says it tags the repeat and that an eye specialist diagnoses
   the condition. Against it: a tag can mislead a reader whose haplotype breaks the link.
2. **Corneal hysteresis and corneal resistance factor.** Two measures few readers know, with over 200 loci. Default:
   included, as one cornea section, with a line on what each measure means. Against it: they make the module long,
   and the person warned that a module of obscure spots may confuse its reader.
3. **No weights.** Default: `scale: none`, direction and tier only (D9). Against it: the app shows no number per
   trait.
