# Skin and looks: requirements

Draft 1, 2026-12-13, by the curator, from the scout's module plan (`scout/MODULE_IDEAS.md`, v6 row 2, and the scout
queue's entries for this module, 2026-11-30). Anton reads and corrects it; he is not asked to write it. What it lists
under "Decisions" is the author's; each carries the default the work follows until he says otherwise.

## What the module reports

A curiosity module with a few skin complaints: where the reader's DNA sits on how they look (eye and skin colour,
wrinkles) and on common skin conditions, each from the largest genome-wide study of that trait the scout found.
Sections, one per trait:

| Section | Trait | Source GWAS (scout queue) |
|---|---|---|
| colour | eye colour | Simcoe 2021, PMID 33692100 |
| colour | skin colour (East Asian) | Kim B 2024, PMID 38849341 |
| ageing | facial wrinkles | Hamer 2018, PMID 29555444; Oh Kim J 2021, PMID 35349426 |
| conditions | acne | Teder-Laving 2024, PMID 36922633 (with its correction, PMID 37076744) |
| conditions | atopic dermatitis (eczema) | Budu-Aggrey 2023, PMID 37794016 |
| conditions | hand eczema | Rosenberg 2024, PMID 38924601 |
| conditions | cutaneous melanoma | Liyanage 2022, PMID 34813871 (Decision 1) |

Every common effect is small and none is a diagnosis: a result says which version of a DNA spot went, on average,
with more or less of a trait in the study's participants. Eye colour is the exception in size: a few spots (HERC2,
OCA2) predict it well, and their rows say so plainly. Eczema, acne and melanoma are health matters; their rows say
that a doctor, not a DNA file, assesses them, and that sun protection and skin checks matter far more than any
variant here.

## Seed list

There is no published version and no seed (`seed/` holds only headers). The rows are written from the source
studies, each study's own genome-wide significant lead variants (P < 5e-8, the independent leads the paper reports),
taken from its tables or supplement, never from memory or the GWAS Catalog alone. Every row is verdict `added`.

- **One independent signal, one row.** Each lead the paper calls independent is a row, so a locus can hold two rows
  when the paper reports two independent leads in it (Simcoe 2021 reports 124 associations in 61 regions); a variant
  reported only as correlated with a lead is not a row. Two studies of one trait reporting one signal give one row
  with both studies.
- **A variant in two traits** (a pigmentation spot in eye colour and melanoma) is one row with both studies and a
  `locus_overlap:` flag, the row's trait the one with the smaller P, the other trait's studies kept.
- **Hand eczema** takes the paper's own result (the 20q13.33 locus and FLG rs61816761), not the eleven variants the
  DNA Complete report lists.
- **Not here:** the chronic wound microbiome (Tipton 2020, PMID 32555671), a small two-cohort patient study
  (Decision 2).

## What counts as evidence

| Tier | Holds when |
|---|---|
| S | an effect large enough to read on its own: the eye colour spots the source reports as predicting colour (an OR ≥ 3 per allele, or the paper's own statement), robustly replicated |
| A | a lead of the source GWAS that replicated: in the paper's own independent replication sample, or genome-wide significant in a later GWAS of the same trait with a sample independent of the source's, same allele and direction |
| B | a lead of the source GWAS, genome-wide significant there only |
| C | not genome-wide significant for the trait (a suggestive lead, a multi-trait locus not genome-wide for the trait alone, or a small study's hit) |
| D | contradicted: the opposite direction, or null, in a larger study of the same trait |

- **Replication** is read from the paper first (its replication cohort and table): P < 0.05 with the same allele and
  direction in a cohort independent of the discovery sample. A later GWAS counts only when its sample is not the
  source's (UK Biobank, 23andMe and FinnGen recur across these traits; the row says which).
- **A multi-trait (MTAG) locus** counts for the trait only when a GWAS of that trait alone reaches P < 5e-8 for it;
  otherwise it is tier C and its text says the signal was borrowed from correlated traits.
- **Effect numbers** come from the paper's own table, the table and row named; the unit is the paper's (an odds ratio
  per allele for a case-control trait, a beta on the paper's scale otherwise), confirmed from its Methods.
- **Significance labels**: `significant` at P < 5e-8, `suggestive` at P < 1e-5, else `not_significant`.
- **Ancestry is said.** Skin colour comes from East Asians: its rows say so, and that the same spots may act
  differently, or not at all, in other ancestries. Every row carries the ancestry of its data.
- **A row is dropped** when its effect allele cannot be resolved on GRCh38 (the source's pair is not the record's).
  An A/T or C/G pair at a frequency between 0.4 and 0.6 is kept with `strand_unconfirmed`, as in sleep_rhythm_quirks.
- **Small single-cohort studies** (under 3,000 people, as Oh Kim J 2021) stay at C at most until an independent study
  replicates them, and their text says the study was small.
- **A predictor score is no evidence** for a row (docs/FORMATS.md).

### The sun-patch section, and what its tier reads (curator, 2026-12-24)

Actinic keratosis is reported as its own section, because rough scaly patches that can turn into a skin cancer
are something a reader can act on, and that is a different thing to tell someone than how easily their skin
burns. Its source is Eecen 2026 (PMID 43218619), 166,553 people with the diagnosis against 1,179,021 without it,
all of European ancestry.

**Tier A needs the lead spot itself.** The paper tested its places again in the All of Us cohort, which took no
part in finding them, and counted a place as replicated when the lead spot, a close neighbour or another
independent spot in the same place reached at least nominal significance in the same direction. This module is
stricter: tier A only where the lead spot itself was tested, held at a probability under 0.05 and pointed the
same way. Where All of Us tested a neighbour instead, where the link did not hold, or where the spot could not
be tested at all, the row is tier B and says which of the three it was, because those are three different
things to know.

**A place the module already reads is not read twice.** Twelve of the paper's eighty-nine leads already have a
row here under pigmentation or skin cancer, among them the strongest one, in IRF4. They stay where they are and
this section leaves them out, so that no reader meets the same spot twice under two names. The section's own
text says that the paper finds the risk running largely through skin colour and skin cancer, which is why so
many of its places are the ones this module already reads.

## What each row carries (for the row format)

- `trait` (one of the section traits) and `tier` with its cites;
- `effect_allele`, `effect_size`, `effect_measure` (OR or beta), `effect_unit`, `direction`, from the source;
- no per-variant weights (`scale: none`, D9): every genotype state `neutral` but for the tier S eye colour rows,
  whose text names the likely colour; the report shows direction and tier, never a sum (Decision 4);
- `gene` as in sleep_rhythm_quirks (the paper's gene, else the VEP gene, else the nearest protein-coding gene; a label,
  never a causal claim);
- `ancestry`; `locus_overlap:`, and `also_in:<module>` where a variant is in another just-dna module (the published
  `skin_quality` shares wrinkle and acne variants, Decision 3);
- a verbatim quote (the paper's table row) for every effect claim.

## Order of curation

1. The vocabulary (`vocab.yaml`): traits, tiers, flags.
2. One trait at a time, largest study first: eye colour, atopic dermatitis, acne, skin colour, wrinkles, hand eczema,
   melanoma. Each source's lead table read once into its note, the rows generated from it and checked by `curate
   check`, a sample reviewed by a second model.
3. Replication (A against B), trait by trait, from each paper's replication table, then from later GWAS.

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **Melanoma here or in cancer_risk.** Its source is a multi-trait analysis, and its pigmentation spots overlap eye
   and skin colour. Default: here, with the MTAG rule above and a text that points to skin checks. Against it: a
   cancer sits in a curiosity module, and cancer_risk (the "low action" module) would be its natural home.
2. **The chronic wound microbiome (Tipton 2020).** A small study of wound patients. Default: left out unless its
   follow-up (Gabrilska 2025, PMID 41068182, in the scout queue) replicates a variant genome-wide. Against it: the
   module loses its one microbiome curiosity.
3. **Overlap with the published `skin_quality` module.** Default: rows here, flagged `also_in:skin_quality`; neither
   module drops them. Against it: a reader with both modules sees one variant twice.
4. **No weights.** Default: `scale: none`, direction and tier only (D9). Against it: the app shows no number per
   trait.
