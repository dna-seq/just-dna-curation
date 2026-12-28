# Mood, mind and habits: requirements

Draft 1, 2026-12-13, by the curator, from the scout's module plan (`scout/MODULE_IDEAS.md`, v6 row 6, and its overlap
note: "anxiety, depression, PTSD, ADHD, autism, addiction, cognition; partial: public ADHD, personality, cognition").
The scout queue holds no entry for it yet. Anton reads and corrects it; he is not asked to write it. What it lists
under "Decisions" is the author's; each carries the default the work follows until he says otherwise. It follows the
plan-review rules model-reviewer set for the other RM13 drafts (649633018, 649707750, 649707940, 2026-12-13).

## What the module reports

Where the reader's DNA sits on common mental-health conditions, on habits and on a few life-course traits, each from
the largest genome-wide study of that trait the scout found. Personality and the older mood-trait results (worry,
loneliness, wellbeing, mood instability) stay in `big_five_personality_snps`. Sections:

| Section | Trait | Source GWAS (scout plan; each PMID taken from a search when the trait is curated) |
|---|---|---|
| mood | depression | Meng 2024 |
| mood | bipolar disorder | Mullins 2021 |
| mood | anxiety | Meier 2019; Li 2023 |
| mood | post-traumatic stress disorder | Maihofer 2021; Stein 2021 |
| neurodevelopment | autism | Matoba 2020 |
| neurodevelopment | dyslexia | Doust 2022 |
| neurodevelopment | Tourette's syndrome | Yu 2019 |
| habits | problematic alcohol use | Zhou 2023 |
| habits | addiction (shared liability) | Hatoum 2023 |
| habits | nicotine dependence | Quach 2020 |
| habits | cannabis use disorder | Johnson 2020 |
| habits | gambling | Lind 2012 (Decision 3) |
| habits | binge eating | Burstein 2023 |
| habits | sensation seeking | Sanchez-Roige 2023 |
| habits | physical activity | Klimentidis 2018 |
| life course | age at first birth; childlessness | Mills 2021; Mathieson 2023 (Decision 2) |

Every common effect is small and none is a diagnosis or a forecast: a result says which version of a DNA spot went, on
average, with slightly higher or lower odds, or slightly more or less of a behaviour, in the study's participants.
Each condition's rows say that upbringing, circumstances and chance matter far more, that no variant here says a
person has or will have the condition, and that anyone struggling should talk to a doctor; habit rows say
what was measured and make no inference about drinking, willpower, diagnosis or safe intake; an empty result gives no
reassurance (model-reviewer, 649709684).

## Seed list

There is no published version and no seed (`seed/` holds only headers). The rows are written from the source studies,
each study's own genome-wide significant lead variants (P < 5e-8, the independent leads the paper reports), taken from
its tables or supplement, never from memory or the GWAS Catalog alone. Every row is verdict `added`.

- **One independent signal, one row**; a variant reported only as correlated with a lead is not a row; two studies of
  one trait reporting one signal give one row with both studies.
- **Diagnosed cases.** A clinical claim (a disorder) needs genome-wide significance in diagnosed cases against
  controls; a self-report, symptom-count or proxy result is recorded apart and its row says what was measured.
- **A variant in two traits** is one row per release question: the displayed trait is the one its section asks about,
  never chosen by the smaller P across traits; no tier passes between traits; the other trait is a `locus_overlap:`
  flag. A variant already in Big Five's mood section is flagged `also_in:big_five_personality_snps`, not dropped.
- **Aggression and cognition rows** of the older published modules, retired one by one (the existing-modules review,
  2026-12-13), come here only where a current source scopes them to a trait above (Decision 5).
- **ADHD** is named in the scout's overlap note and published elsewhere; it has no source in the plan and is not here.

## What counts as evidence

| Tier | Holds when |
|---|---|
| A | a lead of the source GWAS that replicated: in the paper's own independent replication sample (its own criterion, multiplicity included), or genome-wide significant in a later GWAS of the same trait whose sample is independent of the source's, same allele and direction |
| B | a lead of the source GWAS, genome-wide significant there only |
| C | not genome-wide significant for the trait (a suggestive lead, a multi-trait or proxy signal, a small study's hit): kept in a research queue, not in a release |
| D | contradicted convincingly: the opposite direction, or a well-powered null, in a larger study of the same trait, after alleles, endpoint, ancestry and cohort overlap are aligned; an underpowered or inconclusive finding is recorded apart, not as D |

- **Replication** is read from the paper first. PGC, UK Biobank, MVP, FinnGen and 23andMe recur across these traits; a
  later GWAS counts only when its sample is not the source's, and an upgrade to A waits while independence is unknown.
- **A multi-trait (MTAG or genomic SEM) locus** counts for a single trait only when a GWAS of that trait alone reaches
  P < 5e-8; Hatoum 2023's shared addiction factor is its own trait, said as such.
- **Effect numbers** come from the paper's own table, the table and row named, in the paper's unit, confirmed from its
  Methods.
- **Significance labels**: `significant` at P < 5e-8, `suggestive` at P < 1e-5, else `not_significant`.
- **Ancestry is said** on every row. Strand-ambiguous (A/T, C/G) pairs carry no directional claim until resolved.
- **A row is dropped** when its effect allele cannot be resolved on GRCh38.
- **Small studies** (under 3,000 cases) stay at C at most until an independent study replicates them.
- **A predictor score is no evidence** for a row (docs/FORMATS.md).

## What each row carries (for the row format)

- `trait` and `tier` with its cites; `effect_allele`, `effect_size`, `effect_measure`, `effect_unit`, `direction`;
- no per-variant weights (`scale: none`, D9): every genotype state `neutral`; direction and tier only, never a sum or
  a count of risk alleles (Decision 6);
- `gene` as in sleep_rhythm_quirks (a label, never a causal claim); `ancestry`; `locus_overlap:`; `also_in:<module>`;
- a verbatim quote (the paper's table row) for every effect claim.

## Order of curation

1. The vocabulary (`vocab.yaml`).
2. First release (D13; revised by model-reviewer's plan review, 649709684, 2026-12-13): one endpoint, a pilot labelled
   "Alcohol use disorder associations in research"; then stop for Anton's and Livia's reports. Zhou 2023 combines
   alcohol use disorder with AUDIT-P, so the pilot takes only a diagnosed-case analysis with its own genome-wide P and
   effect; combined-only hits stay outside the clinical set. The candidate source PMID 40322774 (PMC12048032) is checked
   first: its cohort definitions, controls and Supplementary Table 2 against its effect tables; of its 105 significant
   variants in 37 loci, independent leads only, allele, unit and ancestry-specific direction verified; shared cohorts
   never count as replication; an apparent reversal is resolved before a direction is shown. If no eligible lead
   survives, the endpoint is held.
   **Amended 2026-12-27, on the model-reviewer's approval (655591457):** the check of PMID 40322774 found that it gives
   no direction for any lead, so no eligible lead survived there. Rather than hold the endpoint, the first release
   reads Zhou 2023 (PMID 38062264): problematic alcohol use, diagnosis and the drinking-problems questionnaire
   combined, labelled as that and not as a diagnosis. Rows say what the study found, never a claim about the reader;
   replication that counted diagnosis alone is named as such and does not lift the combined measure above tier B.
3. Later increments: physical activity and sensation seeking, then depression, anxiety, bipolar disorder and PTSD,
   then the neurodevelopmental traits; replication (A against B) trait by trait.

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **Psychiatric conditions in a consumer report.** Default: included, after the habits pilot, with the care text above
   and no forecast. Against it: a reader with a condition, or worried about one, may read a list of "risk" spots as
   more than it is.
2. **Age at first birth and childlessness.** Socially loaded, and their signals run largely through education and
   circumstance. Default: left out until Anton asks for them. Against it: they are curiosities some readers want.
3. **Gambling (Lind 2012).** A small, older study. Default: tier C at most, so out of a release unless a larger study
   replicates it. Against it: the habits section loses a trait readers ask about.
4. **Where the Big Five mood traits go.** Default: worry, loneliness, wellbeing and mood instability stay in
   `big_five_personality_snps` (D14); this module does not repeat them. Against it: a reader looking for "mood" finds
   part of it in another module.
5. **The older modules' aggression and cognition rows.** Default: each comes here only if a current source supports it
   for a trait above, else it stays retired. Against it: readers of the older modules lose results they saw.
6. **No weights.** Default: `scale: none`, direction and tier only (D9). Against it: the app shows no number per trait.
