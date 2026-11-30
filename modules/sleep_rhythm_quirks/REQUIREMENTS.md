# Sleep, rhythm and quirks: requirements

Draft 1, 2026-11-30, by the curator, from the scout's module plan (`scout/MODULE_IDEAS.md`, v6 row 1, and the
scout queue's entries for this module). Anton reads and corrects it; he is not asked to write it. What it lists
under "Decisions" is the author's; each carries the default the work follows until he says otherwise.

## What the module reports

A curiosity module: where the reader's DNA sits on everyday traits of sleep, timing and small oddities, each from
the largest genome-wide study of that trait that the scout found. Sections, one per trait:

| Section | Trait | Source GWAS (scout queue) |
|---|---|---|
| sleep | daytime napping | Dashti 2021, PMID 33568662 |
| sleep | insomnia symptoms | Lane 2019, PMID 30804566 |
| sleep | restless legs | Didriksen 2020, PMID 33239738 |
| movement | walking pace | Timmins 2020, PMID 33128006 (with its author correction, PMID 33173067) |
| rhythm | musical beat synchronization | Niarchou 2022, PMID 35710621 |
| quirks | left-handedness, ambidexterity | Cuellar-Partida 2021, PMID 32989287 |
| quirks | reaction time variability | Wootton 2023, PMID 37864076 |

Every effect is small and none is a diagnosis: a result says which version of a DNA spot went, on average, with
more or less of a trait in the study's participants. Habits, health and chance matter far more. Insomnia and
restless legs are health complaints; their rows say that a doctor, not a DNA file, assesses them.

## Seed list

There is no published version and no seed (`seed/` holds only headers). The rows are written from the source
studies, each study's own genome-wide significant lead variants (P < 5e-8, the independent leads the paper
reports), taken from its tables or supplement, never from memory or the GWAS Catalog alone. Every row is
verdict `added`.

- **One independent signal, one row.** Each lead the paper calls independent is a row, so a locus can hold two
  rows when the paper reports two independent leads in it; a variant the paper reports only as correlated with a lead
  is not a row. Two studies of one trait reporting one signal give one row with both studies.
- **A variant in two traits** (a lead for both napping and insomnia) is one row with both studies and a
  `locus_overlap:` flag, the trait of the row the one with the smaller P.
- **Not here:** Khoury 2020 (sleep quality) and Warrier 2019 (systemizing), which the scout could not find in
  PubMed (searched twice, `scout/SEARCHES.md`); bitter taste (Gervis 2023), which is a taste score over earlier
  GWAS and belongs to the taste module (Decision 2); REM sleep behaviour disorder (Krohn 2022) (Decision 1); the Ebbinghaus illusion (Zhu 2021, PMID 32939015),
  whose article is paywalled and whose free supplement names neither the independent leads nor the effect allele
  (Decision 4).

## What counts as evidence

| Tier | Holds when |
|---|---|
| A | a lead of the source GWAS that replicated: in the paper's own independent replication sample, or genome-wide significant in a later GWAS of the same trait with a sample independent of the source's, same allele and direction |
| B | a lead of the source GWAS, genome-wide significant there only |
| C | not genome-wide significant for the trait (a suggestive lead the paper lists, or a candidate variant from an earlier study) |
| D | contradicted: the opposite direction, or null, in a larger study of the same trait |

No tier S: no common variant here matters on its own.

- **Replication** is read from the paper first (its replication cohort and table): there it means P < 0.05 with the
  same allele and direction in a cohort independent of the discovery sample; a later GWAS counts only when
  its sample is not the source's (UK Biobank and 23andMe recur across these traits; the row says which).
- **Effect numbers** come from the paper's own table, the table and row named; the unit is the paper's (an odds
  ratio per allele for a case-control trait, a beta on the paper's scale otherwise), confirmed from its Methods.
- **Significance labels**: `significant` at P < 5e-8, `suggestive` at P < 1e-5, else `not_significant`.
- **A row is dropped** when its effect allele cannot be resolved on GRCh38 (the source's pair is not the record's).
  An A/T or C/G pair at a frequency between 0.4 and 0.6 is kept with `strand_unconfirmed`, the effect allele as the
  source prints it, and its homozygote headlines say "possibly"; its heterozygote text says that one of each reads
  the same from either strand. A variant on the X chromosome says that a man carries one copy.
- **Small single-cohort traits** (under 3,000 people) stay at B at most until an
  independent study replicates them, and their text says the study was small.

## What each row carries (for the row format)

- `trait` (one of the section traits) and `tier` with its cites;
- `effect_allele`, `effect_size`, `effect_measure` (OR or beta), `effect_unit`, `direction`, from the source;
- no per-variant weights (`scale: none`), as in the Big Five module: every genotype state `neutral`; the report
  shows direction and tier, never a sum (Decision 3);
- `gene`: the paper's gene where it names one, else the VEP 116 gene (containing, or within 5 kb), else the nearest
  protein-coding gene up to 2.5 Mb; a label for the spot, never a causal claim. Where the paper's label is not a
  protein-coding gene a reader can use (a clone or LOC id, a pseudogene, two names in one cell), the nearest
  protein-coding gene replaces it, and the verdict names the paper's label (the module seat's review of 1.0.0);
- `ancestry` of the supporting data; `locus_overlap:` and `also_in:<module>` where they apply;
- a verbatim quote (the paper's table row) for every effect claim.

## Order of curation

1. The vocabulary (`vocab.yaml`): traits, tiers, flags.
2. One trait at a time, largest study first: insomnia, napping, walking pace, handedness, beat synchronization,
   restless legs, reaction time variability. Each source's lead table read once into its
   note, the rows generated from it and checked by `curate check`, a sample reviewed by a second model.
3. Replication (A against B), trait by trait, from each paper's replication table, then from later GWAS.

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **REM sleep behaviour disorder (Krohn 2022).** It is a strong early sign of Parkinson's disease and related
   conditions, which a curiosity module would report beside handedness. Default: left out here, offered to
   brain_ageing. Against it: a reader looking for sleep traits does not find it.
2. **Bitter taste (Gervis 2023).** A taste score over nine bitter-taste SNPs from earlier GWAS, overlapping the
   taste module. Default: not here; the curator extends the taste module with it when that module is curated.
   Against it: this module loses its one senses item.
3. **No weights.** Default: `scale: none`, direction and tier only, as for Big Five. Against it: the app shows no
   number per trait.
4. **The Ebbinghaus illusion (Zhu 2021).** Its one study (2,825 Chinese adults) is paywalled, and the free supplement
   cannot give the leads or alleles. Default (desk #117): left out, reopened if the article is supplied. Against it:
   the module loses its one perception curiosity.
