# Gut, liver and teeth: requirements

Draft 1, 2026-12-13, by the curator, from the scout's module plan (`scout/MODULE_IDEAS.md`, v6 row 4, and the scout
queue's entries for this module, 2026-12-01). Anton reads and corrects it; he is not asked to write it. What it lists
under "Decisions" is the author's; each carries the default the work follows until he says otherwise.

## What the module reports

Where the reader's DNA sits on everyday complaints and common conditions of the gut, the liver and the teeth, each
from the largest genome-wide study of that trait the scout found. Sections, one per trait:

| Section | Trait | Source GWAS (scout queue) |
|---|---|---|
| gut | haemorrhoidal disease | Zheng 2021, PMID 33888516 |
| gut | diverticular disease | Wu 2023, PMID 37492107 |
| gut | irritable bowel syndrome | Eijsbouts 2021, PMID 34741163; Alemany 2023, PMID 37085903 |
| gut | stool frequency | Bonfiglio 2021, PMID 34957435 |
| gut | hernias | Fadista 2022, PMID 35680855 |
| gullet | Barrett's oesophagus | Schröder 2023, PMID 35882562 |
| gullet | eosinophilic oesophagitis | Chang 2022, PMID 34506852 |
| liver | gallstones | Fairfield 2022, PMID 34651315 |
| liver | fatty liver (NAFLD) | Chen 2023, PMID 37709864 (Decision 6); Miao 2022, PMID 35047847, research queue |
| liver | alcohol-related cirrhosis | Schwantes-An 2021, PMID 32853455 |
| liver | primary biliary cholangitis | Cordell 2021, PMID 34033851 (with its corrigendum, PMID 34895949) |
| liver | bilirubin (Gilbert's) | Coltell 2019, PMID 30621171 (Decision 3) |
| liver | liver iron | Wilman 2019, PMID 31226389 |
| teeth | dental caries | Shungin 2019, PMID 31235808 |
| teeth | dental maturation in children | Grgic 2023, PMID 36437532 (Decision 4) |

Almost every effect is small and none is a diagnosis: a result says which version of a DNA spot went, on average,
with more or less of a trait in the study's participants. Diet, alcohol, weight and dental care matter far more. The
liver conditions, Barrett's oesophagus and hernias are health matters: their rows say that a doctor assesses them.
Two spots here are larger effects and their rows say so plainly: HFE C282Y (rs1800562) for liver iron, and the UGT1A1
promoter spot for bilirubin (Gilbert's syndrome, harmless).

## Seed list

There is no published version and no seed (`seed/` holds only headers). The rows are written from the source
studies, each study's own genome-wide significant lead variants (P < 5e-8, the independent leads the paper reports),
taken from its tables or supplement, never from memory or the GWAS Catalog alone. Every row is verdict `added`.

- **One independent signal, one row.** Each lead the paper calls independent is a row; a variant reported only as
  correlated with a lead is not a row. Two studies of one trait reporting one signal (the two IBS studies) give one
  row with both studies.
- **A variant in two traits** (a gallstone spot that is also a bilirubin spot) is one row with both studies and a
  `locus_overlap:` flag, the row's trait the one with the smaller P, the other trait's studies kept.
- **A variant already a row in another module of this repository** (rs855791, TMPRSS6, a lipidmetabolism row; the
  joint index finds others) is a row here too for this module's trait, flagged `also_in:<module>`.

## What counts as evidence

| Tier | Holds when |
|---|---|
| S | an effect large enough to read on its own (OR ≥ 2 per allele for a condition, or ≥ 0.5 SD for a measure), robustly replicated: HFE C282Y for liver iron and UGT1A1 for bilirubin, if their sources and a later study bear them out |
| A | a lead of the source GWAS that replicated: in the paper's own independent replication sample, or genome-wide significant in a later GWAS of the same trait with a sample independent of the source's, same allele and direction |
| B | a lead of the source GWAS, genome-wide significant there only |
| C | not genome-wide significant for the trait (a suggestive lead, a multi-trait locus not genome-wide for the trait alone, a small study's hit) |
| D | contradicted: the opposite direction, or null, in a larger study of the same trait |

- **Replication** is read from the paper first (its replication cohort and table): P < 0.05 with the same allele and
  direction in a cohort independent of the discovery sample. A later GWAS counts only when its sample is not the
  source's (UK Biobank, FinnGen and 23andMe recur across these traits; the row says which). The scout names two to
  check: Díaz-Muñoz 2026 (PMID 41558814) for stool frequency, Whitfield 2022 (PMID 34656649) for cirrhosis.
- **A multi-trait (MTAG) locus** (Alemany 2023's IBS analysis with mental conditions) counts for the trait only when a
  GWAS of that trait alone reaches P < 5e-8 for it; otherwise it is tier C and its text says the signal was borrowed
  from correlated traits.
- **Effect numbers** come from the paper's own table, the table and row named; the unit is the paper's (an odds ratio
  per allele for a condition, a beta on the paper's scale for a measure), confirmed from its Methods.
- **Significance labels**: `significant` at P < 5e-8, `suggestive` at P < 1e-5, else `not_significant`.
- **A row is dropped** when its effect allele cannot be resolved on GRCh38 (the source's pair is not the record's).
  An A/T or C/G pair at a frequency between 0.4 and 0.6 is kept with `strand_unconfirmed`, as in sleep_rhythm_quirks.
- **Small single-cohort studies** (under 3,000 people) stay at C at most until an independent study replicates them,
  and their text says the study was small.
- **A predictor score is no evidence** for a row (docs/FORMATS.md).

## What each row carries (for the row format)

- `trait` (one of the section traits) and `tier` with its cites;
- `effect_allele`, `effect_size`, `effect_measure` (OR or beta), `effect_unit`, `direction`, from the source;
- no per-variant weights (`scale: none`, D9): every genotype state `neutral` but for a tier S row, whose genotypes say
  what they mean; the report shows direction and tier, never a sum (Decision 2);
- `gene` as in sleep_rhythm_quirks (the paper's gene, else the VEP gene, else the nearest protein-coding gene; a label,
  never a causal claim);
- `ancestry`; `locus_overlap:` and `also_in:<module>` where they apply;
- a verbatim quote (the paper's table row) for every effect claim.

## Order of curation

1. The vocabulary (`vocab.yaml`): traits, tiers, flags.
2. The large effects first (liver iron, bilirubin), then the rest, largest study first: haemorrhoids, diverticular
   disease, gallstones, fatty liver, IBS, hernias, PBC, Barrett's, caries, stool frequency, EoE, cirrhosis, dental
   maturation. Each source's lead table read once into its note, the rows generated from it and checked by `curate
   check`, a sample reviewed by a second model.
3. Replication (A against B), trait by trait, from each paper's replication table, then from later GWAS.

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **One module or two.** Fifteen traits and about 680 stated variants make this the largest of the new modules.
   Default: one module, three sections (gut and gullet, liver, teeth). Against it: a long report; split into gut and
   liver plus teeth, each would be easier to read but two modules to keep.
2. **No weights.** Default: `scale: none`, direction and tier only (D9). Against it: the app shows no number per
   trait.
3. **Bilirubin.** Its source studied 430 people, so only the UGT1A1 locus is solid there. Default: the UGT1A1 leads
   are rows, their tier set by a larger bilirubin GWAS the scout finds; the source's other SNPs are left out. Against
   it: the DNA Complete report's other 55 spots are missing.
4. **Dental maturation in children.** A child's trait in a module adults read. Default: included, its text saying it
   was measured in children. Against it: an adult reader learns little they can use.
5. **HFE C282Y.** It is also the main haemochromatosis variant, a treatable condition. Default: reported here for liver
   iron at its tier, its two-copy text saying that a doctor can test iron levels. Against it: a reader may take a
   curiosity module's line for a screening result.
6. **Fatty liver's source.** Miao 2022's 28,396 cases were imputed from blood tests and body measures (liver enzymes,
   lipids, BMI), so its leads mix fatty liver with those traits. Default: rows from Chen 2023, 17 leads in imaged or
   diagnosed fatty liver; Miao's leads wait in the research queue. Against it: about 75 of Miao's leads are missing.
7. **Tooth decay's evidence.** Shungin 2019's 47 loci come from combining dentist-counted decay (DMFS, 26,792 people) with
   UK Biobank's self-reported dentures, a proxy that also reflects gum disease. Default: rows only where DMFS alone is
   genome-wide (2 loci, tier B), the other 45 tier C in the research queue, as "a multi-trait locus not genome-wide for the
   trait alone" (tier C above). Against it: the teeth section holds two rows, and 45 published loci, WNT10A among them, are
   left out.
   Amended 2026-12-19 by Anton (D21 in docs/DECISIONS.md): the 45 are shown, 41 as tier C rows in their own group, "Tooth decay or
   dentures (self-reported), lower confidence" (3 insertions or deletions and an X variant held); Miao 2022's fatty liver leads follow
   the same way.
