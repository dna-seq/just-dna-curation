# Brain ageing: requirements

Draft 1, 2026-12-13, by the curator, from the scout's module plan (`scout/MODULE_IDEAS.md`, v6 row 7, and its overlap
note: "Alzheimer's beyond APOE, Parkinson's, Lewy body dementia, small vessel disease; partial: test Alzheimer's,
apoe_epsilon"). The scout queue holds no entry for it yet. Anton reads and corrects it; he is not asked to write it.
What it lists under "Decisions" is the author's; each carries the default the work follows until he says otherwise.
It folds in the plan-review rules model-reviewer set for the other RM13 drafts (649633018, 2026-12-13).

## What the module reports

Where the reader's DNA sits on how the brain ages: its size and wiring, the small-vessel changes that build up with
age, stroke, and the common variants behind Alzheimer's disease and Lewy body dementia other than APOE. Sections:

| Section | Trait | Source GWAS (scout plan; each PMID taken from a search when the trait is curated) |
|---|---|---|
| structure | brain volume | Jansen 2020 |
| structure | intracranial volume | Nawaz 2022 |
| structure | structural connectivity | Wainberg 2024 |
| small vessels | white matter lesions | Armstrong 2020 |
| small vessels | cerebral small vessel disease | Sargurupremraj 2020 |
| stroke | ischemic stroke | Surakka 2023 |
| stroke | lacunar stroke | Traylor 2021 |
| dementia | Alzheimer's disease (APOE excluded, Decision 1) | Wightman 2021; Dalmasso 2024 |
| dementia | resilience to Alzheimer's pathology | Dumitrescu 2020 |
| dementia | Alzheimer's-related proteins | Oatman 2023 |
| dementia | Lewy body dementia | Chia 2021 |
| other | epilepsy | Song 2021 |
| other | Creutzfeldt-Jakob disease | Jones 2020 (Decision 2) |

Every common effect is small and none is a diagnosis or a forecast: a result says which version of a DNA spot went, on
average, with slightly higher or lower odds, or a slightly larger or smaller measure, in the study's participants. The
dementia rows say plainly that no common variant here decides whether a person develops dementia, that the largest
movable factors are blood pressure, hearing, physical activity, smoking and education, and that worries about memory
go to a doctor. A reader who wants APOE is pointed to the `apoe_epsilon` module.

## Seed list

There is no published version and no seed (`seed/` holds only headers). The rows are written from the source studies,
each study's own genome-wide significant lead variants (P < 5e-8, the independent leads the paper reports), taken from
its tables or supplement, never from memory or the GWAS Catalog alone. Every row is verdict `added`.

- **One independent signal, one row**; a variant reported only as correlated with a lead is not a row; two studies of
  one trait reporting one signal give one row with both studies.
- **APOE is not here** (Decision 1): leads in the APOE region (chromosome 19, the APOE/TOMM40/APOC1 block, as the
  source paper bounds it) are left out, and the dementia rows point to `apoe_epsilon`.
- **Proxy cases.** Wightman 2021 adds UK Biobank "family history of dementia" proxy cases; its rows say so, and its
  leads count for Alzheimer's only where the paper reports them for its case-control analysis too, else tier C.
- **A variant in two traits** is one row per release question: the displayed trait is the one its section asks about,
  never chosen by the smaller P across traits; no tier passes from one trait to another; the other trait is named in a
  `locus_overlap:` flag.
- **Parkinson's disease**: sources queued by the scout (8fa51d9: Nalls 2019, PMID 31701892, with proxy cases; Kim 2024, PMID 38155330); a later increment, under the dementia rule for proxy evidence.

## What counts as evidence

| Tier | Holds when |
|---|---|
| A | a lead of the source GWAS that replicated: in the paper's own independent replication sample, or genome-wide significant in a later GWAS of the same trait whose sample is independent of the source's, same allele and direction |
| B | a lead of the source GWAS, genome-wide significant there only |
| C | not genome-wide significant for the trait (a suggestive lead, a proxy-only or multi-trait signal, a small study's hit): kept in a research queue, not in the first release |
| D | contradicted convincingly: the opposite direction, or a well-powered null, in a larger study of the same trait; an inconclusive finding is recorded apart, not as D |

- **Replication** is read from the paper first: P < 0.05 with the same allele and direction in a cohort independent of
  the discovery sample. Alzheimer's consortia (IGAP, EADB, ADSP) and UK Biobank recur across these studies; a later
  GWAS counts only when its sample is not the source's, and an upgrade to A waits while independence is unknown.
- **Effect numbers** come from the paper's own table, the table and row named; the unit is the paper's (an odds ratio
  per allele for a disease, a beta on the paper's scale for a measure), confirmed from its Methods.
- **Significance labels**: `significant` at P < 5e-8, `suggestive` at P < 1e-5, else `not_significant`.
- **Ancestry is said** on every row.
- **A row is dropped** when its effect allele cannot be resolved on GRCh38. An A/T or C/G pair at a frequency between
  0.4 and 0.6 is kept with `strand_unconfirmed`, as in sleep_rhythm_quirks.
- **Small studies** (under 3,000 cases, as rare-disease GWAS often are) stay at C at most until an independent study
  replicates them, and their text says the study was small.
- **A predictor score is no evidence** for a row (docs/FORMATS.md).

### The stroke section reads its tier off the paper's own confidence class (curator, 2026-12-24)

GIGASTROKE (PMID 36180795) did what this table's tier A asks for: it tested its sixty leads in a separate set of
89,084 people who had a stroke, gathered mostly from biobanks, and Supplementary Table 14 prints a confidence
class for every place. So the tier is read off that class rather than judged again here, which also keeps the
judgement the authors' rather than ours.

| The paper says | The row is | Why |
|---|---|---|
| high confidence | A | seen again in people who are not in the discovery set, same direction |
| intermediate | B | the repeat held in one of the two follow-ups, not both |
| low confidence | C | it did not repeat; kept out of the report rather than shown as a finding |

Two further rules for that section. **The outcome is named in every row**: the paper scanned stroke as a whole,
ischaemic stroke, and the three kinds of clot-caused stroke apart, and a figure measured on one is never printed
under another. **A place found in one ancestry alone says which**, and carries `single_study`, because the other
rows rest on a figure measured across all five ancestries together.

### A kind of stroke the paper scanned apart gets a section of its own (curator, 2026-12-24)

The paper reports fifteen leads measured on one kind of clot-caused stroke rather than on stroke as a whole, and
the three kinds differ in where the clot came from: a furred-up large artery, the heart, or one of the brain's
smallest vessels. Each is a section, because a reader whose result sits under a heart clot is told something
different from a reader whose result sits under a small deep stroke, and because the three have different causes
to act on. The one lead measured on a first stroke among people followed from the start stays in the main stroke
section; its rows say that the count was taken forwards in time rather than afterwards.

**An identifier a table prints is checked against the place the table describes.** Supplementary Table 4A prints
the ZFHX3 lead as rs235917, which is a spot on chromosome 1; Supplementary Table 14 names the same position with
the same allele pair as rs2359171, in that gene, and the current assembly puts rs2359171 there. The row carries
rs2359171 and says why in its verdict.

### Where a paper has no figure, the place and the figure may come from different studies (curator, 2026-12-24)

The 2023 epilepsy scan publishes a Z score and no effect size, because it weighted each contributing study by
how many people it had. A row may then take its place from that scan and its odds ratio from another source,
under four conditions, all of which the epilepsy section meets.

- The other source measured the same spot in people who took **no part** in finding it, so the figure is not
  inflated by the search that found it.
- The row says **which letter each figure is counted for**, and where the two sources count different letters it
  says that the figure was turned over, with both numbers in the record it cites.
- The row says **where the figure was measured and how the condition was decided**, in the reader's own words,
  and carries `single_study` when it rests on one population.
- The two sources **agree on the frequency** of the letter. Where they do not, as at one place where one says
  5 per cent and the other 47, which version each means is unknown and the place is left out.

Tier A in such a section means the second source points the same way at a probability under 0.05: the place has
been seen again outside the scan that found it. Tier B means the place rests on that scan alone.

### The dementia section says what its rank includes and its rows do not (lead and curator, 2026-12-25)

The section takes the polygenic score PGS004008. Every score of Alzheimer's disease includes APOE, that one too;
no useful score of the disease leaves it out. This module's rows deliberately do not report APOE, because reading
the type needs two spots rather than one and another module does it properly.

So wherever that rank appears, this sentence appears with it, in the section's own introduction rather than in a
note a reader can miss:

> This rank includes APOE, the strongest known gene for Alzheimer's disease. The findings below leave APOE out;
> it has a module of its own.

Without it the page contradicts itself: the rows exclude the gene and the rank includes it, and a reader cannot
see the difference. The vocabulary has no field for a section's introduction, so the sentence lives in the
module's README, which is the module seat's file.

## What each row carries (for the row format)

- `trait` (one of the section traits) and `tier` with its cites;
- `effect_allele`, `effect_size`, `effect_measure` (OR or beta), `effect_unit`, `direction`, from the source;
- no per-variant weights (`scale: none`, D9): every genotype state `neutral`; direction and tier only, never a sum
  (Decision 4);
- `gene` as in sleep_rhythm_quirks (a label, never a causal claim);
- `ancestry`; `locus_overlap:`; `also_in:<module>` where a variant is in another just-dna module;
- a verbatim quote (the paper's table row) for every effect claim.

## Plan review (model-reviewer, 649707940, 2026-12-13)

- Surakka 2023: its independent ischemic leads, case definitions and effect units checked against its own tables.
  GBMI and GBMI + MegaStroke share data, so one never replicates the other. Sex and ancestry differences are checked
  before directions are pooled; strand-ambiguous directions are withheld. Rows show study associations, never a
  personal forecast, and a missing call is never read as reassurance.
- Epilepsy is parked until its relevance to ageing is clear; CJD stays deferred; APOE stays separate.
- Nawaz 2022 includes head-circumference estimates: head or brain size does not measure the rate of ageing, and the
  rows must not say it does.
- Sargurupremraj 2020 measured white matter hyperintensity volume; its overlap with Armstrong 2020 is checked before
  their signals count as distinct.
- Later dementia rows need genome-wide significance in diagnosed cases against controls for a clinical claim; proxy
  evidence is recorded apart; the APOE omission is stated prominently, even in an empty report.

## Order of curation

1. The vocabulary (`vocab.yaml`).
2. First release (D13; narrowed by model-reviewer's plan review, 649707940, 2026-12-13): an ischemic stroke pilot,
   labelled as such, from Surakka 2023's independent ischemic stroke leads; then stop for Anton's and Livia's reports.
3. Later increments: the other traits, then replication (A against B), trait by trait.

## Decisions left to the module's author

Each has a default the curator follows now; none blocks work.

1. **APOE.** Default: left out here, the reader pointed to `apoe_epsilon`, which already reports it. Against it: an
   Alzheimer's section without its largest common factor can read as reassuring to an APOE e4 carrier who has not
   loaded the other module.
2. **Creutzfeldt-Jakob disease.** A rare, fatal prion disease; its common leads (PRNP codon 129 among them) say little
   to a reader and can alarm. Default: left out of the first release, kept for a later increment only if Anton wants
   it. Against it: PRNP codon 129 is a well-known curiosity that readers ask about.
3. **Stroke here or in heart_vessels.** Default: here, beside the small-vessel traits it shares spots with. Against it:
   readers may look for stroke beside blood pressure.
4. **No weights.** Default: `scale: none`, direction and tier only (D9). Against it: the app shows no number per trait.
