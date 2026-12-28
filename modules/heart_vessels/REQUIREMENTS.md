# Heart and vessels: requirements

Draft 1, 2026-12-13, by the curator, from the scout's module plan (`scout/MODULE_IDEAS.md`, v6 row 9) and the scout
queue's entry for this module (Keaton 2024, 2026-12-13). Anton reads and corrects it; he is not asked to write it.
What it lists under "Decisions" is the author's; each carries the default the work follows until he says otherwise.
It folds in the plan-review rules model-reviewer set for the other RM13 drafts (649633018, 2026-12-13).

## What the module reports

Where the reader's DNA sits on common heart and blood-vessel traits, each from the largest genome-wide study of that
trait the scout found. Coronary artery disease, coronary calcium and blood lipids stay in their own modules
(`coronary`, `lipidmetabolism`). Sections, one per group of traits:

| Section | Trait | Source GWAS (scout plan; each PMID taken from a search when the trait is curated) |
|---|---|---|
| pressure | systolic, diastolic and pulse pressure | Keaton 2024, PMID 38689001 (scout queue, PMC11096100) |
| rhythm | atrial fibrillation | Yuan 2025 (swapped for Miyazawa 2023, 2026-12-28; see below) |
| rhythm | resting heart rate | van de Vegte 2023 |
| rhythm | heart rate variability | Tegegne 2023 |
| rhythm | QT interval (long QT) | Lahrouchi 2020 |
| rhythm | fainting (syncope) | Aegisdottir 2023 |
| muscle and valves | heart failure | Rasooly 2023 |
| muscle and valves | left ventricular wall thickness | Ning 2023 |
| muscle and valves | aortic stenosis | Small 2023 |
| muscle and valves | hypertrophic cardiomyopathy | Harper 2021 (Decision 1) |
| vessels | varicose veins | Levin 2023 |
| vessels | fibromuscular dysplasia | Georges 2021 |
| vessels | homocysteine level | Liu 2021 (Decision 2) |

Every common effect is small and none is a diagnosis: a result says which version of a DNA spot went, on average, with
a slightly higher or lower value, or slightly higher or lower odds, in the study's participants. Blood pressure, heart
rhythm and heart failure are health matters; each row says that a measurement or a doctor, not a DNA file, tells the
reader where they stand, and that blood pressure in particular is cheap to measure and moved far more by weight, salt,
alcohol and exercise than by any variant here.

## Seed list

There is no published version and no seed (`seed/` holds only headers). The rows are written from the source studies,
each study's own genome-wide significant lead variants (P < 5e-8, the independent leads the paper reports), taken from
its tables or supplement, never from memory or the GWAS Catalog alone. Every row is verdict `added`.

- **One independent signal, one row.** Each lead the paper calls independent is a row; a variant reported only as
  correlated with a lead is not. Two studies of one trait reporting one signal give one row with both studies.
- **Blood pressure** (Keaton 2024): the first release takes the 113 novel loci of its main-text Tables 1-3 (40 with
  systolic, 42 with diastolic and 31 with pulse pressure as primary trait), each row under its primary trait; the 1,723
  known independent signals (Supplementary Table 4) wait for a later increment (Decision 3). The 113 come from one
  meta-analysis with no separate replication stage, so they are single-study findings (tier B).
- **A variant in two traits** is one row per release question: the displayed trait is the one its section asks about,
  never chosen by the smaller P across traits, and no tier passes from one trait to another (model-reviewer); the other
  trait is named in a `locus_overlap:` flag.
- **Coronary calcium** (Kavousi 2023) goes to `coronary`, not here.

## What counts as evidence

| Tier | Holds when |
|---|---|
| A | a lead of the source GWAS that replicated: in the paper's own independent replication sample, or genome-wide significant in a later GWAS of the same trait whose sample is independent of the source's, same allele and direction |
| B | a lead of the source GWAS, genome-wide significant there only |
| C | not genome-wide significant for the trait (a suggestive lead, a multi-trait locus not genome-wide for the trait alone, a small study's hit): kept in a research queue, not in the first release |
| D | contradicted convincingly: the opposite direction, or a well-powered null, in a larger study of the same trait; an inconclusive finding is recorded apart, not as D |

- **Replication** is read from the paper first (its replication cohort and table): P < 0.05 with the same allele and
  direction in a cohort independent of the discovery sample. A later GWAS counts only when its sample is not the
  source's (UK Biobank, MVP, FinnGen and 23andMe recur across these traits; the row says which). An upgrade to A waits
  while independence is unknown.
- **A multi-trait (MTAG) locus** counts for the trait only when a GWAS of that trait alone reaches P < 5e-8 for it.
- **Effect numbers** come from the paper's own table, the table and row named; the unit is the paper's (mmHg per
  allele for blood pressure, milliseconds for QT, beats per minute for heart rate, an odds ratio per allele for a
  case-control trait), confirmed from its Methods.
- **Significance labels**: `significant` at P < 5e-8, `suggestive` at P < 1e-5, else `not_significant`.
- **Ancestry is said.** Every row carries the ancestry of its data; a result from one ancestry says that the spot may
  act differently in others.
- **A row is dropped** when its effect allele cannot be resolved on GRCh38 (the source's pair is not the record's). An
  A/T or C/G pair at a frequency between 0.4 and 0.6 is kept with `strand_unconfirmed`, as in sleep_rhythm_quirks.
- **No rare disease variants.** Long QT and hypertrophic cardiomyopathy have rare variants of large effect in clinical
  gene panels; this module reports only common GWAS leads, and its text says a family history or symptoms go to a
  cardiologist, not to this report (Decision 1).
- **A predictor score is no evidence** for a row (docs/FORMATS.md).

## What each row carries (for the row format)

- `trait` (one of the section traits) and `tier` with its cites;
- `effect_allele`, `effect_size`, `effect_measure` (beta or OR), `effect_unit`, `direction`, from the source;
- no per-variant weights (`scale: none`, D9): every genotype state `neutral`; the report shows direction and tier,
  never a sum (Decision 4);
- `gene` as in sleep_rhythm_quirks (the paper's gene, else the VEP gene, else the nearest protein-coding gene; a label,
  never a causal claim);
- `ancestry`; `locus_overlap:`, and `also_in:<module>` where a variant is in another just-dna module (blood pressure
  and lipid spots recur in `coronary` and `lipidmetabolism`);
- a verbatim quote (the paper's table row) for every effect claim.

## Plan review (model-reviewer, 649707750, 2026-12-13)

- Unresolved palindromic (A/T, C/G) alleles carry no directional claim.
- Replication uses the paper's own criterion, multiplicity included. Before any downgrade on discordance, alleles,
  endpoint, ancestry and cohort overlap are aligned; an underpowered null stays unresolved.
- The 1,723 pruned known signals plus the 113 novel do not exhaust Keaton's 2,103 signals: a later increment says which
  set it takes.
- QT interval: Lahrouchi 2020 studied susceptibility to the long QT syndrome and QTc within cases, not QT in the
  population; the population QT source is Young 2022 (PMID 36050321, multi-ancestry, queued by the scout, 8fa51d9),
  Lahrouchi kept for the syndrome only.
- The traits table has 13 rows for 15 endpoints (blood pressure's three); each later source is checked against newer
  studies as its trait opens.

**Swap, 2026-12-28 (D28):** atrial fibrillation reads Yuan 2025 (PMID 40645996, 252,438 cases in all, 228,926 in the
European analysis) instead of Miyazawa 2023 (145,554 cases in the GWAS Catalog). Same trait, larger, and replicated:
its UK Biobank set is separate people from its discovery groups, because its AFGen data is Christophersen 2017's
discovery set alone (the scout, `scout/queue.md`, 2026-12-23). The model-reviewer approved the plan (655654622). The
cohort chart's need for conditions with odds per copy is why this section opened now (the lead, 655653286).

## Order of curation

1. The vocabulary (`vocab.yaml`): traits, tiers, flags.
2. First release (D13; narrowed by model-reviewer's plan review, 649707750, 2026-12-13): blood pressure alone, the
   35 of Keaton 2024's 113 novel leads that meet its stricter one-stage threshold P < 5e-9, still tier B; systolic,
   diastolic and pulse pressure kept apart; each row shows the study's effect and population, never a personal
   estimate or a count of adverse alleles. Then stop for the two reports (Anton's and Livia's genomes) before atrial
   fibrillation or heart failure.
3. Later increments: aortic stenosis, varicose veins, QT interval, LV wall thickness, heart rate variability, syncope,
   fibromuscular dysplasia, homocysteine, hypertrophic cardiomyopathy; then blood pressure's known signals; then
   replication (A against B), trait by trait.

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **Long QT and hypertrophic cardiomyopathy.** Both are best known as rare inherited conditions. Default: their
   common GWAS leads only, last in the order, each row saying that it is not a test for the inherited condition.
   Against it: a reader may still take a "hypertrophic cardiomyopathy" line as a screening result.
2. **Homocysteine (MTHFR).** MTHFR C677T is widely over-read. Default: report the homocysteine level only, with no
   heart-disease claim, and say that folate intake moves the level more. Against it: readers who look for MTHFR expect
   the popular claims, and the module does not make them.
3. **Blood pressure's size.** Default: the 113 novel leads first, the 1,723 known signals in a later increment.
   Against it: the known signals are the better replicated ones (reported before), so the first release shows the less
   certain half; taking all ~1,840 at once makes a very large module of tiny effects.
4. **No weights.** Default: `scale: none`, direction and tier only (D9). Against it: the app shows no number per trait.

## Settled while curating

- **Blood pressure's first rows are all 113 new leads of Keaton 2024**, not only the 35 that clear the stricter
  line. The 35 carry a `stricter_threshold` flag, so a release may still take the stricter set. Settled
  2026-12-22 with the lead, who asked for the 113.
- **No blood pressure row is tier A.** The source is a single-stage meta-analysis with no replication sample, so
  every lead is a single-study finding. An independent later study of the same trait can raise them.
- **Heritability comes from a twin study, not from the source.** Keaton 2024 reports only the share of
  common-variant heritability its signals explain. The figures are Kupper 2005's: 44 % to 57 % for the upper
  number and 46 % to 63 % for the lower. The gap between the two numbers carries no figure, with the reason in
  the vocabulary.
- **Genotypes keep a state.** Draft Decision 4 said every state should be `neutral`; Anton asked on 2026-12-13
  for a risk-to-protection picture in the report, which a state draws. No weight is computed either way.
