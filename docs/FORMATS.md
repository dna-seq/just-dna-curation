# Formats

The curator's files: a vocabulary per module, a row per variant, a note per article. Adapted from longevity-loci's
formats, with one change: what longevity-loci fixed for its one module (the axes, the tier ladder, the tokens, the
weight rules) each module declares in its own `vocab.yaml`, read from its `REQUIREMENTS.md`. The shared shape (the
verdict, the effect, the studies, the citations, the notes) is the same for every module, so one check (`curate
check`, below) and one export (`curate export`, below) serve them all, with nothing module-specific in the code.

The rows are the source the export writes the module's `spec/variants.csv` and `spec/studies.csv` from; everything
those tables need that the enricher does not resolve (positions, frequencies, ClinVar's live calls) is in a row or in
the vocabulary, never read back from the tables the export overwrites.

## A module's seed: `modules/<name>/seed/`

`variants.csv` and `studies.csv` exactly as the module's `spec/` held them before its first curated row, copied
byte for byte by `curate seed MODULE` (and by `curate pull`, right after the reverse). It is copied once (the
command refuses when `seed/` exists) and never edited after: the export writes `spec/` from the rows and the seed,
never from the tables it writes, so every export reads the same input. The four seeded modules' seeds are their
tables as pulled from polygon 2.0.1 (e6f7d0a), which RM5's re-enrichment left unchanged.

## A module's vocabulary: `modules/<name>/vocab.yaml`

The closed lists and rules a row of this module uses, written once from its `REQUIREMENTS.md` by the curator, before
the module's first row. A value a row uses that the vocabulary lacks is refused (`curate check rows`); a new one is added here first,
in the same commit as the row that needs it, with its reason in `REQUIREMENTS.md` when it changes what counts as
evidence. The shape:

- `trait_efo_id`: the module's trait, when it scores one; or `traits`, a map from each trait name the rows may carry
  to its EFO or MONDO id, when it scores several (lipidmetabolism's LDL-C, TG, Lp(a); vo2max's fitness and training
  response). Exactly one of the two.
- `tiers`: the ladder, best first, each with one line saying when it holds (copied from the requirements). A tier
  may name its `priority` (`high`, `medium`, `low`), which the export writes on its lines over the seed's convention.
- `seed_text_fixes` (optional): a list of `{field, from, to, reason}`, a literal replacement the export makes in the
  prose of the seed lines it keeps (no row), `field` one of `conclusion`, `phenotype`, `negatives` (variants.csv) or
  `statistical_test` (studies.csv), applied in order; `reason` says why the seed's text is wrong. `curate check rows`
  reads a kept seed study line's test text as the export writes it, after these fixes. For a template fault across many uncurated seed lines; a curated row's
  text is its own and never touched. An optional `rsids` (a non-empty list) scopes the fix to those variants' kept
  seed lines; each listed rsid it changed nothing for is reported, with why (curated, not in the seed, or its text
  lacks `from`).
- `seed_values` (optional): `{prefix, outcome, reason}`, and optionally both `higher` and `lower` (at most two words
  each, the direction a headline opens with for an OR above or below 1, in place of `prefix`), the finding in at most two words (`Coronary disease`), the
  outcome as the text names it, and why. The export heads each kept seed line with an odds ratio and its allele
  `<prefix>: k E (x× odds/copy)`, k the allele's copies in the genotype (`<prefix>: 0 E copies` for none, the estimate
  then only in the text), x to three decimals, and adds after its
  conclusion's first sentence `In the study, each copy of E went with x times the odds of <outcome>.` The study's P
  value stays in the study details. It runs after `seed_text_fixes`. A line without an odds ratio and its allele keeps its words and is
  counted as a gap. Curated rows are never touched: their headlines are their own.
  `neutral_tiers`: the tiers whose genotypes are all neutral and weigh 0, only where the requirements say so (empty
  otherwise).
- `groups`: the seed's groups (coronary's anchor leads, merged novel loci, rare functional, legacy), each with the
  `method` and `category` its rows export with.
- `phenotypes`, `clinical_contexts`, `recommendation_strengths`: only in a module with diplotype rows (below).
  `phenotypes` maps each phenotype a pair may be given to a `says` line, the most a row may claim it means, and
  optionally to the reader's own words for a line that names no drug: `headline` (at most six words, no acronym),
  `conclusion` and `cites`. `curate export` writes those into the `conclusion_lay` and `conclusion_concise` columns of
  every drug-less line of that phenotype and leaves `conclusion` as the panel wrote it — the detailed register and
  what another tool reads stays the panel's, the reader's register becomes ours. A module that writes them writes them
  for every phenotype its drug-less lines carry, or the export refuses: half a set is how a reader meets the bare
  technical word anyway. Without them nothing changes.
  `clinical_contexts` maps each context key to `exports` (the string the spec table carries) and `says` (the reader's
  words for why the drug is being considered); `recommendation_strengths` is the closed list a context entry may use,
  which includes `none` for a source that declines to advise.
- `release_drugs`: only in a panel module, optional. The drugs this release exports, lower-cased. Without it every
  seed line is written. With it, `curate export` writes the `diplotypes.csv` lines of those drugs, the drug-less
  (phenotype) lines and the `haplotypes.csv` and `allele_function.csv` lines of the genes they use, and counts each
  line it leaves out (`NOT_RELEASED`); a diplotype row for a drug the list lacks fails `curate check rows` and is
  refused by the export. The seed holds every panel, frozen once; a later gene is a line added here, never a re-seed.
- `waiting_drugs`: only beside `release_drugs`, optional. The drugs whose rows are written and wait for a later
  release, lower-cased: a medicine under review, or one a roadmap hold keeps back. `curate check rows` reads their
  rows as any row, and `curate export` leaves them out and counts each by drug (`WAITING`), so a row that waits is
  said aloud and never dropped quietly. A drug in both lists fails; a row of a drug in neither still fails and is
  refused, which is what catches a mistyped name.
- `directions`: the values a row's `direction` takes, and `orientation`, the allele a row's effect is written for
  (`risk-raising`, `fitness-raising`, `as anchor`), from the requirements.
- `weight_scales`: a map from each scale's name to how a genotype's weight follows from the row's effect:
  `formula` (`-ln(OR)`, `-beta`, `beta/6.9`, per copy of the effect allele), `model` (`additive` unless the
  requirements say otherwise), `cap` (a pair, or none), `sign` (`<= 0` where the requirements bound it); a `legacy`
  scale has no formula: its weights are written on the genotypes. Two scales are never mixed in one row.
  `compute` is the formula as the export reads it, since the `formula` is prose: `neg_log_or` (w = −ln of an OR or
  HR), `neg_beta` (w = −beta) or `beta_over: <K>` (w = beta / K), with `cap` [lo, hi] and `rounding` (decimal
  places; none when absent). A genotype weighs 0 with no copy of the effect allele, w with one, 2w with two, then
  capped, then rounded. A scale with a formula and no usable `compute` (or a malformed cap or rounding) is a rule failure of
  `curate check rows`, the scale named, so the export, which runs that check first, refuses it too;
  a legacy scale (formula null) has none. `compute: none` is a scale that weighs nothing (a formula
  beside it, as coronary keeps its old ones, is a record only): its
  rows' genotypes are written with an empty weight and need no `effect` (one written is kept for its details), and a
  genotype `weight`, a legacy row's hand weight too, is refused, saying the scale weighs nothing; the new-module default since the module seat's recommendation to the person
  (no per-variant weights, 2026-11-30).
- `significance`: the p-value bounds the module labels with just-dna-format's `significant` and `suggestive`
  (`significant: 5e-8`, `suggestive: 0.05` where the requirements count a nominal replication as suggestive), so the
  check compares each study's label with its `p_value_num` by the module's own rule.
- `flags`: the tokens a row may carry; a name ending in `:` takes a value (`also_in:`, `locus_overlap:`,
  `ancestry_specific:`).

## A row: `modules/<name>/rows/<rsid>.yaml`

One per variant of the module's seed list, named by its rsid (`rs4977574.yaml`). A variant with no rsid is named
`<chrom>-<start>-<ref>-<alt>.yaml`, GRCh38, `start` the 1-based VCF position (a module of another species names
the chromosome as its own assembly does, `E3` for a cat, on the build its `vocab.yaml` states as `rows_genome_build`). Fields:

- `rsid`; `gene` as the module's gene rule states it; `group` from the vocabulary; `trait`, when the vocabulary has
  `traits`: the trait the weight is scored on.
- `verdict`: `kept` (tier and effect stand), `re-tiered` (the effect stands, the tier moved), `dropped` (the row
  leaves the module), `added` (a variant the seed never held, checked against the seed: a rule failure where the
  seed holds the rsid, unverified where the module has no seed); `verdict_reason`, required on `re-tiered` and
  `dropped`. A dropped row stays in `rows/` with its reason, so it
  is not curated again.
- `tier`: `value` from the vocabulary and `cites`, the quotes it rests on; `previous_tier`, the seed's, on a
  `re-tiered` row: `none` where the seed's lines for the rsid carry no `tier:` flag (a seed that tiers nothing, as
  Big Five's), checked against the seed (a rule failure where the seed gives a tier; unverified where there is no
  seed or the seed lacks the rsid).
- `effect`, required unless the row's scale is `legacy` or its tier is neutral:
  - `effect_allele` (one allele as VCF writes it), oriented as the vocabulary's `orientation` says;
  - `effect_size`, `effect_measure` (`OR`, `HR`, `beta`), `effect_unit` (what one unit of a beta is; for an OR or HR,
    "odds ratio per copy of the effect allele", "hazard ratio per copy …" or the carrier form, as the paper states the model),
    `effect_model` (`per_allele`, `carrier` for an OR of carriers against non-carriers, or `unknown` where the paper
    states no dosage model; a text then never says per copy);
  - `oriented_from`, only where the anchor study printed the other allele: that allele, the size then inverted
    (an OR becomes 1/OR, a beta changes sign), the study's own entry keeping what it printed;
  - `direction` from the vocabulary, `weight_scale` from the vocabulary, `cites`.
- `genotypes`: each `genotype` (two alleles, sorted as just-dna-format requires; an indel's in its VCF alleles),
  `state` (`risk`, `protective`, `neutral`), `phenotype` (the reader's headline, at most six words),
  `conclusion` (plain words, every claim about the effect resting on a cite of the row), and `weight` only on a
  `legacy` row: the seed's hand-set weight, as the requirements keep it.
  `actionability`, optional, says whether a reader can act on this genotype's result: one of the words the
  installed just-dna-format lists for it (`actionable`, `preventable`, `pharmacogenomic`, `incurable`, `reproductive`,
  `descriptive`, `modifiable` as this line is written; the check reads the library's list, not this one).
  just-dna-lite's report lists a genotype marked `actionable` among the results to confirm with a doctor and prints
  its `conclusion_concise` as the step, so that field is required beside `actionable` and is worded as what to do.
  Mark the genotypes the step applies to and no other: a genotype with no copy of the studied version is not marked.
  `effect_size` is written on a genotype only where a study gives that genotype a figure of its own, as two copies of
  factor V Leiden have (11.45, where one copy has 4.22). The export then writes it on that line in place of the row's. A
  study of the row must state the same figure, allele and measure with its `effect_unit`, and the row's scale must weigh nothing.
  `flags`, optional on a genotype, holds tokens of the vocabulary that are true of this genotype and not of the others,
  in the same shape as the row's `flags`. The export adds them to the row's own on that line alone. One copy at SLC3A1 is a
  warning for male dogs only (`males_only`) while two copies are one for every dog, and the report writes its badge from the
  mark. A result that harms one sex only always carries `males_only` or `females_only`, on the row where every genotype
  is meant: the report shows it red for that sex and as a carrier for the other (D51). A token the row carries already is refused here, and so are `strand_unconfirmed` and `dosage_model_poor`, which
  are read on the row.
  The headline and the conclusion give the study's real value where it reports one: the effect per copy of the named
  allele (a beta with its unit, or an OR), its comparator allele, the p-value and the number of people studied. Where
  the source gives a direction only, the text says so once, plainly. A Z statistic or a p-value is never presented as
  an effect's size, and a genotype is never paraphrased as "in between", "same" or "different" in place of the value
  (Anton, 2026-12-13, of Big Five 3.1.0's report: "Can we just give real values?"). The headline names the trait in
  plain words before the count, with a value a reader can picture ("Coronary disease: 2 T (1.08× odds/copy)", "LDL: 1 T
  (+2.1 mg/dL each)"); a beta in standard deviations, in no unit or "as reported" gives the direction only ("Lighter
  hair: 2 A"), its value in the study details and the report's bar (Anton, 2026-12-18: "beta -0.064 as reported ... is
  read like jibberish for non expert"; https://github.com/longevity-genie/desk/issues/227, option 1 by default), and a conclusion uses no statistician's terms the reader cannot follow (Anton, 2026-12-14, of skin_looks
  0.1.0's report: "the report is disgrace"). The named allele is the row's
  effect allele (its effect's, else its anchor study's), the one the report bolds: a headline counts its copies
  ("G copies: 1 (-0.0169 each)"), never the other allele's (the model-reviewer, 2026-12-13: Big Five 3.2.0's reports
  counted "two A" beside a bold G). `curate check rows` fails a headline counting another allele's copies, and holds every
  `P = …`, signed per-copy beta (`+0.015 per C copy`, or a bare signed value as one or two copies' worth) and `OR …` a
  headline or conclusion prints against the row's own studies and effect, at the precision printed; a number no field
  carries fails the row. Frequencies, counts and sample sizes are not checked. A study's `p_value` and `p_value_num` agree within 1 %, as the strict compile requires. A text saying "per copy", "/copy" or "each copy" rests on a per-copy model the row states (its effect's or anchor's `effect_unit` naming per copy, per allele or additive); a failure since 2026-12-14, when every module stood at zero.
- `flags`: one entry per token, `token` from the vocabulary and `cites` where the token is a claim about the
  evidence (`locus_overlap:`, `selection_on_same_data`). `also_in:` and `eur_only_evidence` are not written: the
  check computes both, the first from the other modules' rows, the second from the studies' `ancestry`.
- `clinvar`, only where the requirements score a variant from ClinVar: `accession`, `classification`, `stars`,
  `snapshot` (the ClinVar release read), and its `cites` to that release's `db-` note.
  A variant effect predictor's score (CADD, REVEL, MetaRNN, AlphaMissense and the like) is no evidence for a row:
  no field takes one, and a conclusion never rests on one. Predictors trained on clinical labels or tuned on
  population variants score variants of under-represented ancestries as damaging far more often than European ones
  (Pathak et al. 2026, https://doi.org/10.1038/s41588-026-02873-8: 55 missense predictors, 14 ancestry groups). A
  module whose requirements ever admit one names a population-free predictor and records the reason there.
- `negatives`, optional: what the effect allele does against the reader's interest elsewhere, each entry a
  `text` (the reader's words, which the export writes) with its `cites`.
- `studies`: one per study and trait that the row rests on or that tested it, the null ones kept. Each:
  - `note`, the corpus key; `quote` (a quote id of that note), or `quote_absent`: `not_found` (read, nothing
    supports the row), `unchecked` (only the abstract could be read), `other_claim` (the article does not make the
    claim it was cited for), `licence_unclear`;
  - `role`: `anchor` (the study the effect is taken from; at most one per trait), `replication`, `null`, `other`;
    `trait`, when the vocabulary has `traits`;
  - `population` (never empty), `ancestry` (a list of `AFR`, `AMR`, `EAS`, `EUR`, `SAS`),
    `independent_of_anchor` (`true`, `false` or `unknown`, on a replication: whether its sample is not a subset of
    the anchor's);
  - as the study prints them, each optional where it prints none: `p_value` (as written), `p_value_num`,
    `stat_significance` (just-dna-format's `significant`, `suggestive`, `not_significant`, `unknown`),
    `effect_allele`, `effect_size`, `effect_measure`, `effect_unit` (for every measure, an OR or HR too: the report says
    "per copy" only where it does, model-reviewer 649806322), `ci` (the interval as printed),
    `study_design`, `statistical_test`, `proxy_rsid` (the variant the study reported, where the row's rsid is its
    proxy), `sample_size`, `sample_unit` (just-dna-format's `individuals` or `lives`, and nothing else),
    `n_cases`;
  - `analysis_note`, optional: the curator's own record of the analysis, with its table, standard error, Z and cites.
    It is exported nowhere, so `statistical_test` can be written for a reader without losing a figure `curate
    validate` reads (a Z is written `Z 7.222 for C`);
  - `curator`, who located the quote: a name or a model id.

A cite is `<note key>#<quote id>`: `pmid-36474045#q3`.

## A diplotype row: `modules/<name>/rows/<gene>_<a>_<b>_<drug>.yaml`

A pharmacogenetic claim is keyed on a **pair** of gene versions and on **why the drug is being
considered**, never on one site: CYP2C19 `*2/*17` is not the sum of two single-site readings, and the
same pair gets different advice before a stent than after a stroke. A module whose evidence is shaped
that way writes diplotype rows instead of variant rows; the two kinds may sit in one `rows/` folder,
and every field below that a variant row also has means the same thing there.

The file name is the gene, the two alleles without their star, and the drug, lower-cased:
`cyp2c19_17_2_clopidogrel.yaml`. The two alleles are written in the order the module's spec
`diplotypes.csv` writes them, which the module's `vocab.yaml` states under `orientation`.

Instead of `rsid`:

- `diplotype`: `gene`, `haplotype_a`, `haplotype_b` — the pair, exported straight to those three
  columns. `gene` is repeated at the top level, as a variant row carries it.
- `drug`: the medicine this row is about, lower-cased as the source names it. A diplotype row always
  has one; a pair with no named drug is not a claim and gets no row.

`group`, `trait`, `verdict`, `verdict_reason`, `tier` and `flags` are exactly a variant row's.
`verdict_reason` carries the comparison against any production module that could answer the same
question, per drug, clinical context and claim — a shared gene alone is not a repeated answer.

Instead of `effect`, which a guideline does not give:

- `phenotype_call`: `phenotype`, one of the module vocabulary's `phenotypes`, and `cites`. The
  vocabulary's `says` line for that phenotype is the most a row may claim it means. There is no
  effect size, no `effect_model` and no weight: a recommendation is not a measured effect, and a row
  that has a measured one states it in `studies` as any row does.

Instead of `genotypes`, one entry per clinical context — the reader meets exactly one of them, as
they meet exactly one genotype of a variant row:

- `contexts`: each with `clinical_context` (a key of the vocabulary's `clinical_contexts`),
  `recommendation_strength` (from the vocabulary; `none` where the source declines to advise),
  `state`, `phenotype` (the reader's headline, at most six words) and `conclusion`.
  `response` is optional: the source's own sentence for what the body does, exported unaltered.

**`none` is a finding, not a missing value.** Where a guideline publishes no recommendation for a
pair in a context, the row says that the guideline declined and why, in the reader's words, and
never carries another context's advice across. A context the module has not yet read gets no entry
at all; the two are different answers and are never written the same way.

**A limited panel never proves an unchanged gene.** Where the module's spec calls fewer versions than
the gene has, every row carries the vocabulary's flag for it and every conclusion says that no tested
change was found rather than that the gene is normal.

`studies` is a variant row's, with two differences: `study_design` may be `clinical_guideline`, and
a guideline entry usually carries no `p_value`, `effect_size` or `sample_size`, since it publishes
none. A second entry with `role: other` is how a row cites the source declining to advise, or ruling
something out.

`curate export` writes one `diplotypes.csv` line per `contexts` entry: `gene`, `haplotype_a` and
`haplotype_b` from `diplotype`; `phenotype` from `phenotype_call`; `drug` from the row; `conclusion` from the
entry's `conclusion`, `conclusion_concise` from its `phenotype` (the headline), `direction` from its `state`,
`response` as written, `recommendation_strength` as written but `none` as just-dna-format's `no_recommendation`,
and `clinical_context` through its vocabulary `exports` string. `category` comes from the row's group and
`trait_efo_id` from the vocabulary, as a variant row's do. The row stands for its pair and drug whole: every seed
line for that gene, pair and drug is replaced, whatever its context, so a context the row has not read is not
exported from the seed's text; a seed line naming no drug (the pair's phenotype) is kept. `verdict: added` fails
when the seed's `diplotypes.csv` already holds the pair and drug.

`curate check rows` enforces: the pair sorted as text (`*17` before `*2`, as just-dna-format keys it), each name a
haplotype name the format accepts, the file named by `diplotype_file_stem`, `drug` lower-cased, `phenotype_call`
from the vocabulary with its cites, each context from the vocabulary and written once, its strength from the
vocabulary, `state`, a headline of at most six words naming no OR or HR, and a `conclusion`. It does not read the
conclusions for the `none` and limited-panel wording above: that is the reviewer's.

`curate check rows` also reads a panel against itself, from the module's files and with no build: every allele a
`diplotypes.csv` pair names must be defined by a line of `haplotypes.csv`, or a reader carrying that pair can never
be matched (a failure, with the number of lines naming it). It reports as information how many of each gene's alleles
can be placed at all and how many pairs that reaches, and warns where a site a haplotype needs carries no reference
base in `resolution.csv` — unknown rather than broken, since the base may be filled by a later enrichment, but the
placeable count says what it costs if it is not: one unresolved site makes every allele that does not name that site
unplaceable.

**A definition the pulled panel never carried** goes in `modules/<name>/panel_additions/<table>.csv`, with that
table's own header, and `curate export` appends those lines after the seed's. A line whose key the panel already
holds is refused, so an addition adds what is missing and never restates or overrides what the panel said; the keys
are (haplotype_name, gene, site) for `haplotypes.csv`, (gene, allele) for `allele_function.csv`, and (gene, pair,
drug, clinical_context) for `diplotypes.csv`. **A cell the panel left empty** is filled from `modules/<name>/panel_additions/fills/<table>.csv`, which carries
that table's key columns and the columns it fills. `curate export` writes those cells into the lines they name,
**only where the panel wrote nothing**: a non-empty target is refused rather than overwritten, a fill matching no
line is refused, and a file naming only key columns is refused as filling nothing. **A fill of a gene the release
leaves out** (no drug of `release_drugs` uses it) is the exception to the second refusal: its line is not in the
exported table, so the fill is skipped and counted, and stays in the file for the release that brings the gene back. A pulled panel can state a value
somewhere our tools do not read — CYP2C9 writes each site's reference base as a reference-allele line and never into
`haplotypes.csv`'s `ref` column — and this is where our copy of it lives, rather than typed onto a line the panel
wrote and lost at the next export. `curate check alleles` checks every filled reference base against that site's GRCh38 record **before any build**: a
disagreement fails, a record that cannot be read is unknown, and silence is never a pass. The value comes from
CPIC's reference-allele line and the genome checks it, which are two sources — and the check is per site, every
time, because **agreement among the panel's own lines is not a safety property**: at rs3758581 all four haplotype
lines carry `G` while GRCh38 carries `A`, so a rule reading only the panel would write the wrong base with every
line agreeing.

`panel_additions/SOURCES.md` names every allele added and where its
definition comes from, and `curate check rows` fails one it does not name: an authored definition is a claim like
any other. The seed stays the panel as pulled, byte for byte, and everything we added is one directory of ours.

**An allele no definition can ever reach** goes in `panel_additions/UNDEFINABLE.csv`, the mirror of the file above:
`SOURCES.md` says where a definition we added came from, and this says why one can never be added. Its columns are
`gene`, `allele`, `reason`, `detail`, `source` and `checked`, and `reason` is one of three words:

| reason | what it means | does it clear the failure |
|---|---|---|
| `structural_variant` | a copy-number change, so there is no base to list at any site | yes, permanently |
| `source_defines_none` | the authoritative panel publishes no defining sites, for a reason it states | yes, while that source stands |
| `source_unreachable` | we could not get the definition | **no** |

The third is the point of the vocabulary. A definition we could not reach is unknown, and unknown is not a pass, so
the module still fails; the row exists to record what was tried and when, and the check reports it as `unverified`.
The first two stop the failure and are reported as `computed`, with the reason named, so a cleared gap is visible
rather than silent. A declaration states `detail` and `source` or it is refused: it is a claim about a source, so it
says which source and what that source says.
A declaration of an allele that a haplotype line defines, the panel's or one of ours, fails: the two files then say
opposite things of one allele. The file serves a name its source retired as well as a deletion: NUDT15 `*2`, which
CPIC made a sub-allele of `*3` and no longer defines, is `source_defines_none`.

**A published multi-SNP prediction model** is carried by the format since 0.12 and checked here since RM34.
`meta.csv` declares the model, in `members` as `model_terms[model=NAME]`, and its `link` (`identity` or `multinomial_logit`, and `versus` names the reference
class of a multinomial equation); `model_terms.csv` holds one coefficient per variant per outcome class, with the
intercept in the same table as `covariate: constant`.

`curate check rows` refuses two things. A model named in `model_terms.csv` that no `meta.csv` row declares, because
nothing then says how its linear predictors become outcomes. And **an outcome class that carries coefficients and
no intercept**, under any link but `identity`: without the constant the model yields relative contributions rather
than a probability, so a consumer evaluating it has to invent one. That is the state the skin-colour model is
actually in — its development paper (Walsh 2017, open access) prints 36 betas, says an intercept was derived from
1,423 people, and prints none, in the paper or in either supplement. A model is shipped whole or not at all.

SLCO1B1 `*48` and `*49` are the worked example. PharmVar states that they are a full and a partial gene deletion, and
a copy-number event has no base to list, so no site table could define them and no later curator should go looking.
A pair naming one of them is never matched, which means the reader is told their result is undetermined for that
pair rather than left to read silence as a usual result.

**A phenotype label two genes share** (`Indeterminate`) takes each gene's own words from
`phenotypes.<label>.genes.<GENE>`, a map of `headline`, `conclusion` and `cites` under the phenotype's own, which
it replaces on that gene's drug-less lines. The export refuses reader's words that name another gene of the same
table: CYP2C9's sentence once rode on 368 SLCO1B1 lines.

A module seeded before it had panel tables grows its seed with `curate seed MODULE --add`, which copies in the spec
tables the seed lacks and rewrites none of the tables it already holds; `curate seed` itself still refuses a seed that
exists.

A panel module's seed is its spec's `diplotypes.csv`, `haplotypes.csv` and `allele_function.csv` (with
`variants.csv` and `studies.csv` when it has those too); `curate export` writes `diplotypes.csv` and carries the
other two byte for byte, and writes no variant table for a module that has none. A diplotype row's `studies` stay
in the row and in `quote_sources.csv`: the format's diplotype table has no study columns.

## A pharm-variant row: `modules/<name>/rows/<gene>_<rsid>_<drug>.yaml`

Some medicines are advised on from **one place of a gene**, read genotype by genotype, and not from a pair of gene
versions: DPYD for fluorouracil and capecitabine is the first here. just-dna-format has a table for that,
`pharm_variants.csv`, one line per place, genotype, medicine and kind of effect. A pharm-variant row is the curated
claim for one place and one medicine, whole. It may sit in one `rows/` folder with the other two kinds.

The file name is the gene, the rs number and the drug, lower-cased: `dpyd_rs3918290_fluorouracil.yaml`.

Instead of `rsid`:

- `pharm_variant`: `gene` and `rsid`, the place. `gene` is repeated at the top level, as every row carries it.
- `drug`: the medicine this row is about, lower-cased.

`group`, `trait`, `verdict`, `verdict_reason`, `tier`, `flags` and `studies` are a diplotype row's. There is no
`effect` and no weight: the table has no column for a direction or a figure, so the claim is in the words.

Instead of `genotypes`:

- `calls`: one entry per genotype and kind of effect, each with
  - `genotype`: one or two alleles, sorted and joined by a slash (`C/T`), as just-dna-format keys it;
  - `phenotype_category`: what kind of effect, from the format's own closed list (read from the library);
  - `phenotype`: the reader's headline, at most six words, naming no OR or HR;
  - `conclusion`: the reader's text;
  - optional `annotation_id` (the source's accession, quoted as a string), `evidence_level` (the source's grade,
    from the format's list), `response` (the source's own sentence, exported unaltered) and `requires_callable`
    (true where a reader's file must prove the place was read before this genotype is concluded, which is the case
    of two reference copies; left out, the cell stays empty, which says nothing either way).
  A genotype and kind of effect is written once, or once per `annotation_id` where the source holds several.

**A line reads one place, and the words must say so.** A person with a change at two places of one gene has less
activity than either line says alone, and the table has no line for the combination. Every conclusion of such a
gene says that its result is for this place alone and that a change at another place of the gene lowers activity
further. `curate check rows` does not read for that sentence: it is the model-reviewer's, before a row is released.

`curate export` writes one `pharm_variants.csv` line per `calls` entry: `rsid` and `gene` from `pharm_variant`,
`drug` from the row, `conclusion_concise` from the entry's `phenotype`, the other cells as the entry writes them,
`trait_efo_id` from the vocabulary, and `pmid` and `doi` from the note of the row's anchor study (its first study
where none is the anchor), since a line of this table cites one work. The row stands for its place and drug whole:
every seed line for that rs number and drug is replaced, whatever its genotype, kind of effect or annotation, and
takes the seed's place in the table; a place and drug the seed lacks goes after the seed. `verdict: added` fails
when the seed's table already holds the place and drug, and a dropped row removes its lines. `release_drugs` and
`waiting_drugs` act as they do for a diplotype row: seed lines of a drug outside the release are left out and
counted, a row of a waiting drug is checked and left out aloud, and a row of a drug in neither list fails. Every
line is parsed by the installed just-dna-format, and a refusal writes nothing. Where no line is left, because every
medicine of the table waits, no file is written and one an earlier export left is removed, since the compiler
refuses the table present with no line.

The seed's `pharm_variants.csv` comes from the spec as the other tables do: `curate seed` takes it where the spec
has it, alone or beside the others, and `curate seed MODULE --add` grows a seed that lacks it. A pharm-variant row
with no such seed table is refused. `curate check alleles` holds the genotypes of a row's `calls` against the
record of its rs number, as it holds a variant row's.

## The report every module shares: columns and words

Every module's report reads the same way, coronary 2.4.0's being the prototype (Anton, 2026-12-14: "after we came to some
standards it is obvious you should review existing reports in modules to see that our common lexicon and columns are
everywhere, with exception with modules that are very specific and do not fit the schema"). A module that cannot fit
says which column it leaves out and why, in its `REQUIREMENTS.md`; no other may leave one out.

The collapsed row, in this order (what the row's fields give; just-dna-lite renders it):

| Column | Says | From |
|---|---|---|
| Gene | the gene the spot sits in or near | `gene` |
| Your genotype | the two alleles, and how they were read: read directly / inferred / no call / not covered | the genome |
| Phenotype | the trait the result is about, in plain words ("Restless legs", "Coronary disease", "Eye colour") | the row's `trait`, else the module's single trait |
| Finding | the headline: copies of the effect allele and the study's value per copy ("2 T (1.08× odds/copy)") | `genotypes[].phenotype` |
| Bar | green (protective) through grey (no effect) to red (risk), length from copies × the study's per-copy effect; none without a measured size | the effect |
| Evidence | population; number of papers; one of: single source / same direction / independently replicated / inconclusive / conflicting / unknown | `studies` |

**Headlines the export writes.** `vocab.yaml` `headline` maps each trait to `{name, unit, higher, lower}` (unit only for
a beta). For a genotype whose row gives no `phenotype`, the export writes it from the effect: `<higher|lower>: k E (±b
unit/copy)` for a beta (`<higher|lower>: k E` where the unit is SD, none or "as reported"), `<higher|lower>: k E (x× odds/copy)` for an OR, `(x× risk/copy)` for an HR; never the acronym OR or HR, which fails `curate check rows` (Anton, 2026-12-20: "do you fucking really think that users understand what OR acronym is"), `<name>: 0 E copies` for none, "/copy" only
where the row states a per-copy model; a carrier model, no effect or an unmapped trait writes nothing, so the row keeps its
own. A written `phenotype` overrides.

**A headline on a carried effect allele prints the measured value** (Anton, 2026-12-13, reading coronary 2.3.8: "in
short description we want some real signal", of a headline that said only "Slightly higher coronary risk"). So
`curate check rows` fails a genotype that carries a copy of the effect allele, on a row with a measured effect, whose
headline prints no number beyond the copy count. What counts as a value was settled on desk
https://github.com/longevity-genie/desk/issues/227: odds and hazards as a multiple, and a beta only where the
vocabulary's `unit` is one a reader can picture; a coefficient in standard deviations gives the direction in words, and
the check never asks the number back. Three answers are not failures, because no value is being withheld: a headline
saying the effect is unknown for that genotype, a row whose `flags` carry `strand_unconfirmed` or `dosage_model_poor`
(the number cannot be attached to a count of copies of a named allele), and a beta whose unit the vocabulary does not
give, which the check cannot judge.

`curate headlines MODULE [-v]` compares each written headline with the generated one
(same, different, none generated), so the same ones can be dropped.

The words, everywhere: **effect allele** (the allele the study counted), **comparator** (the allele or group it was
compared with), **per copy** / **carriers vs non-carriers** for the model, **reference** only for the genome sequence.
A headline never uses "normal", "safe", "baseline risk", "slightly" or "moderately". Several populations are never "universal": a text names them and says whether the direction agreed ("same direction in European and East Asian studies"), each with its own value where the papers give one, since the size, the tagging of the causal variant and the allele frequencies differ between ancestries (Anton, 2026-12-14). The report marks whether the evidence includes the reader's inferred ancestry, from each study's `ancestry`. The expanded row opens with the
conclusion in plain words; database fields (method, priority, ontology term, ref and alt alleles) sit under "technical details".

## A note: `corpus/<key>.md`

One per article, shared by every module; the key is `pmid-<PMID>`, or `doi-<DOI>` with `/` written as `_` for an
article with no PMID. Before writing one, look for it: another module's curator may have read it already. Front
matter: `key`, `pmid` (or `doi`), `title`, `year`, `title_checked` (the date the title was matched against PubMed),
`depth` (the deepest of its readings: `abstract`, `full_text`, `supplement`). Then the readings, each under
`## Reading <YYYY-MM-DD>, <depth>, <module>`, oldest first; a later reading is added below, the earlier never
rewritten. A quote is one line, `> [q<n>] <the text, verbatim>`, never empty, its id unique in the note; prose
around it says what the article shows for which variant. A quote is copied from the cached text, never retyped, and
is a whole sentence or table row: a quote cut short can drop a "not".

A fact read from a database release (ClinVar, gnomAD, the GWAS Catalog) has a note of its own,
`corpus/db-<database>-<release>.md` (`db-clinvar-2026-11-22`), cited from a tier, a flag or a `clinvar` entry like
any note, never as a study's `note`: a study is an article's analysis. Its front matter: `key`, `database`,
`release`, `url`, `accessed`, `depth: record`.

## The article cache: `$CURATION_CACHE/<key>.txt`

The text of each article read, outside git, keyed as its note, the variable set on the machine and never written as a
path here. Plain UTF-8: a PDF is converted before it is cached; a supplement goes beside it as
`<key>.supp-<file name>.txt`. `curate fetch PMID ...` fills it from Europe PMC (below); a supplement still comes
from the plugin's `fetch_supplementary`. A full text never enters a commit, a message or an issue.

## The checks: `curate check rows`, `curate check quotes`, `curate fetch`

Each prints its findings sorted by module, file and kind, one line per failure and per input missing; the unknowns
by file with a count; warnings counted by kind (`-v` lists them); the passes only counted. Exit codes, the same for
both checks: **0** all passed; **1** a failure; **2** an input missing (a module named that has no folder, a module
with rows and no `vocab.yaml`, no corpus, `CURATION_CACHE` unset or not a directory), which wins over 1, since that
module was not checked at all; **4** nothing failed but something could not be checked, or nothing was there to
check, which is not a pass.

`curate check rows [MODULE ...]` (every module with a vocabulary or a row when none is named) reads each
`modules/<m>/rows/*.yaml` against this page and the module's `vocab.yaml`, and each cite against the corpus. What it
refuses, by kind:

- `malformed`: a row, vocabulary or cited note that does not parse or is not the shape above. `misnamed`: a file not
  named by its rsid (or, with no rsid, by `<chrom>-<start>-<ref>-<alt>`). `missing`: a required field absent or empty.
- `vocab`: a tier, `previous_tier`, group, trait, direction, weight scale or flag token the vocabulary does not
  hold; a weight scale whose `groups` does not list the row's group.
- `rule`, from the format rather than from the module: a value outside a vocabulary just-dna-format closes, on any
  field a row authors. The allowed values are read from the library's own field markers at run time, never copied
  here, so a field the library adds is checked the day it arrives. This exists because `sample_unit: people` passed
  the check on all 496 rows of a module and refused every line at export, where it was found; a value this check
  holds its own list for (`ancestry`, `stat_significance`, a direction, an effect measure) keeps its own message,
  and `tests/test_format_vocabularies.py` holds each of those lists against the library's so ours stays the
  narrower one. A value the export translates on the way out is left alone here, because the authored word is
  ours and never reaches the format: `recommendation_strength: none` is written as `no_recommendation`.
- `rule`: verdict not `kept`, `re-tiered`, `dropped`, `added`; `added` for an rsid the seed holds; `verdict_reason` absent on a re-tiered or dropped row; `previous_tier` absent on
  a re-tiered row, equal to the tier, `none` where the seed tiers the rsid, or present on any other (read beside `tier` or inside it); `trait` on a row or
  study of a one-trait module; `effect` absent unless the row's scale is one whose `formula` is null (the scale is
  `effect.weight_scale`, else the one scale whose `groups` lists the row's group) or its tier is in `neutral_tiers`;
  `effect_measure` not `OR`, `HR`, `beta` (a beta needs `effect_unit`), `effect_model` not `per_allele`, `carrier`,
  an `oriented_from` equal to the effect allele; a genotype not one allele or two sorted as just-dna-format sorts
  them, written twice, a state not `risk`, `protective`, `neutral`, a phenotype over six words, a `weight` on a row
  that is not legacy (and none on one that is), a state not neutral under a neutral tier; a value-taking flag
  without its value, and `also_in:` or `eur_only_evidence` written at all; a `clinvar` cite that is not a `db-` note;
  a study with both or neither of `quote` and `quote_absent`, a `quote_absent`, role, ancestry code or
  `stat_significance` outside its list, a second anchor for one trait, an empty `population`, a `db-` note,
  `independent_of_anchor` on a study that is not a replication, a `p_value_num` outside 0 to 1, and a
  `stat_significance` that disagrees with `p_value_num` by the vocabulary's `significance`: `significant` below its
  bound, `suggestive` below its bound, else `not_significant` (a p-value at a bound is not below it).
- `rule`, on a human row at a place on the X chromosome outside the two ends it shares with Y (GRCh38, below 2,781,479 and from
  155,701,383): most men have one X, and a file may write its letter twice. So for a genotype of two equal letters a conclusion that says
  "two copies" says too what the letters mean with one X ("Your file shows C and C. This spot is on the X chromosome: with two X chromosomes
  that is two copies of C; with one X, as most men have, it is one copy"), and its headline counts no two copies. A row named by rs number is
  placed by `spec/resolution.csv`; one with no place there is `unverified`.
- `no_note`, `no_quote`: a cite (`tier`, `effect`, `flags`, `clinvar`, `negatives`, and each study's `note#quote`)
  that the corpus does not resolve. A dropped row needs no tier cites, effect or genotypes; what it has is checked.

Warnings, which fail nothing: `unknown_field` (a field this page does not name, perhaps a typo) and `unverified` (a
`stat_significance` with no `p_value_num` to compare, a study whose `quote_absent` is `unchecked`). Computed and
reported per row, never written: `eur_only_evidence` (`true` when every supporting study, an anchor or a
replication, has ancestry `[EUR]`; `unknown` when one lacks its ancestry or none supports; else `false`) and
`also_in` (the other modules with a row for the same rsid); counted, and listed with `-v`.

`curate check claims [MODULE ...] [--csv FILE]` holds each row against its own sources, by six rules. Two fail; four are
warnings, listed with `-v` and written with the failures by `--csv`:

| Rule | What is compared | A disagreement |
|---|---|---|
| `figure` | `effect.effect_size` with the numbers of the quotes the effect cites: as written, as a logarithm or exponent, scaled by 100, or for the other letter (inverted, or its sign turned), which stands only where `oriented_from` or a study's `effect_allele` says the study counted another letter | warning |
| `frequency` | "on about N % of chromosomes" in a text with the letter's share in `spec/frequencies.csv`, in the anchor study's group, and for Europeans in the 1000 Genomes records already kept under `$CURATION_CACHE` (never fetched) | failure, only where the share fits the other letter (off by more than 15 points, within 5 of the remainder) |
| `letter` | `effect.effect_allele` with the letters the cited quotes name, or its pair on the other strand | warning |
| `counts` | a row that says per copy with a quote that compares how common the letter is | warning; often sound |
| `seed` | the direction with the seed's line for the same variant, paper, trait and figure | warning; the seed is as often the wrong one |
| `headline` | a headline's direction with the text's first statement about a named letter; a figure over two copies with a text that says only one was studied | failure |

A row a rule cannot read (an insertion's letters, a study of a mixture of groups, a text with no direction) is
`claim_unread`, counted by module, rule and reason: unknown. **A figure found somewhere in a table line is weak evidence**, since the line
holds many numbers: of 1,955 rows whose figure was read against another row's quotes, 13 % still "agreed" (2026-12-30).

`curate check quotes [--module M]` finds each note's quotes verbatim in `$CURATION_CACHE/<key>.txt` (normalised
for typographic quotes and dashes, ligatures, soft hyphens, a hyphen at a line break and whitespace; a quote may not
start or end inside a word). A quote read at `supplement` or `record` depth is looked for in `<key>.supp-*.txt`
and the article; found in neither while no supplement is cached, it is unknown. No cached text is `no_text`,
unknown, never a pass; a quote read in the full text and missing from a text whose `curate fetch` sidecar says it is
only the abstract is `shallow_text`, unknown too. `--module` limits the run to the notes that module's rows cite; a cited key with no note
fails. A note that breaks the grammar above (front matter, the key its file names, a `## Reading <YYYY-MM-DD>,
<depth>, <module>` heading whose module part may be left out, readings oldest first, one-line quotes with unique
ids, `depth` the deepest reading) is `malformed`.

`curate fetch PMID ...` (or a preprint's Europe PMC id, `PPR...`, cached under its `doi-` key) writes Europe PMC's
open full text, else the abstract, to `$CURATION_CACHE/<key>.txt` with a `<key>.source.json` sidecar (what was
fetched, from where, when in UTC, the text's sha256). A full text Europe PMC does not serve (an article it holds
as not open access) is asked of PMC's own copy at NCBI (efetch, the article's JATS; `via: ncbi-pmc` in the
sidecar, else `europepmc`); one neither serves (NCBI's copy has no body where the publisher forbids it) falls back to
the abstract. A busy or failing service does not, so a cached full text is never replaced by an abstract. Exit 0 all
fetched; 1 one has no record (`not_found`), no text (`no_text`), was refused (`refused`, a 4xx) or answered
something that is not Europe PMC's (`malformed`); 3 the service did not answer (`unreachable`): retry.

## People's own answers: `modules/<name>/phenotypes.yaml`

Read by `curate check phenotypes MODULE`, which holds the module's exported rows against openSNP's final dump. **It is
written and committed before any genotype of those people is read**, so that no class can be chosen for the answer it
gives; a change after a count is a dated line in `docs/SELF_REPORT_CHECKS.md` with its reason.

- `written`: the date.
- `traits.<name>`: one check. `category` is a report section of `spec/variants.csv`, exactly as written there.
  - `test: call` where the module tells each person yes or no: any genotype given the `state` named is its yes, and
    `says` holds the two words (`"yes"` and `"no"`, quoted). `test: lean` where many rows each move the odds a little.
  - `has` and `lacks`: the class that reports the trait and the one that does not. Any other class is shown and counted
    on neither side.
  - `questions`: each a `column` of the dump, its `classes` (class to a list of answers) and `dropped` (answers that do
    not answer the question). Answers are written in lower case, with hyphens as spaces. One listed twice is refused; one
    listed nowhere is left out and printed; one that cites genetics is always dropped.

What the command prints for `lean`: the rows together on a scale where +1 is what right rows give, 0 is rows that say
nothing and -1 is rows that are all backwards, with the 95 % range. A range wholly below 0 contradicts the module (exit 1),
as does a single row whose people go the other way beyond chance after counting how many rows were tried. A range that
holds both 0 and -1 is "cannot tell" (exit 4). A/T and C/G variants are left out, because a file's strand cannot be read
off them.

A polygenic score that just-prs grades Low is refused by `curate check scores`, unless `modules/<name>/low_scores.csv`
(`pgs_id,reason`) declares it on the person's own word and `spec/pgs.csv` marks it `research_only` (D46). The declaration
covers the grade and nothing else: an excluded score, one of 100,000 variants or more and one tested on another trait fail.

## The export: `curate export MODULE [--out DIR]`

Writes the module's `variants.csv` and `studies.csv` (into its `spec/` unless `--out` names another directory)
from its `seed/`, `rows/`, `vocab.yaml` and the corpus, never from the tables it writes. Exit **0** written; **1**
refused, nothing written: the module's `curate check rows` fails (run first, in the same process), a line
the installed just-dna-format refuses, or an effect measure its scale's `compute` does not read; **2** an input missing:
no module folder, no `seed/` (`curate seed` first), rows and no vocabulary.

- **The seed's shape is kept**: its header and column order, its line order and its dialect (minimal quoting,
  CRLF). A seed rsid with no row keeps its lines unchanged; a `kept` or `re-tiered` row's genotypes replace the
  rsid's lines where they stood, sorted by genotype; a `dropped` row's rsid loses its lines and its studies; a row
  whose rsid the seed lacks is added after the seed's lines, sorted by rsid number. So an export with no rows is
  the seed byte for byte, and two runs give the same bytes. A curated rsid's studies stand where its first seed
  study stood (after the seed's studies when it had none), sorted by pmid, then every cell.
- **variants.csv**, from the row: `genotype`, `state`, `conclusion` (whitespace folded), `phenotype`, `gene`,
  `negatives` (the entries' `text`); `direction` the genotype's state, as every seed writes it (the effect's own
  direction is carried by `effect_allele` and the weight's sign); `effect_allele`, `effect_size`,
  `effect_measure` from `effect`; `stat_significance` the anchor study's (the row's trait's anchor), `unknown`
  with none; `method` and `category` from the row's group in the vocabulary; `trait_efo_id` the vocabulary's (or
  the row's trait's id; empty where the vocabulary writes the id null, a trait the ontology has no term for); `flags` `tier:<X>`, the row's tokens, then `also_in:<module>`, then the genotype's own tokens, `|`-joined as the seed
  writes them; `priority` the tier's own in the vocabulary, else the one priority the seed's lines of that tier carry, read from the seed at run time
  (a tier the seed gives none or several is left empty and reported); `curator` `just-dna-curation curator seat`;
  `chrom`, `start`, `ref`, `alts` the seed's for that rsid (blank where blank; a row with no rsid takes them from
  its file name). `also_in` names this repository's other modules that hold the rsid now (in their seed and not
  dropped by a row, or in a row not dropped), plus the seed's `also_in` for modules outside this repository, kept
  as the seed has them and reported.
- **weight**: by the row's scale's `compute` (above), 0 under a neutral tier; a legacy scale's genotypes keep
  their written `weight`. When every scale of the vocabulary is `compute: none`, a seed line with no row writes an empty
  `weight` too (no scale is left to keep its hand weight on), counted on the output; the rest of the line is the
  seed's.
- **studies.csv**, one line per row study: `pmid` from the note's front matter (or `NONE` and its `doi`),
  `population`, `p_value`, `p_value_num`, `stat_significance`, `effect_allele`, `effect_size`, `effect_measure`,
  `effect_unit`, `statistical_test`, `study_design`, `sample_size`, `sample_unit`, `n_cases`, `ancestry`
  (`;`-joined), `proxy_rsid`, `curator`, `trait_efo_id` as on the variant (the study's trait's id), and
  `provenance_quote` the quote's verbatim text from the note (empty under `quote_absent`).
- **Seed text fixes**: the vocabulary's `seed_text_fixes` rewrite the kept seed lines' prose (counted on the
  output); a fix that matches no kept seed line is reported, and so is each listed rsid a scoped fix left unchanged.
- **Every genotype allele is checked against the variant's record**, the ref and alts in the module's last
  `spec/resolution.csv` (the enricher's): a curated row's allele that is neither refuses the export (exit 1, the
  rsid and the record named); a seed line's is reported (a shifted indel notation carried from an older build,
  which no genome file matches). An rsid the resolution lacks, or a module with none, is reported unchecked.
- **Every line is parsed** by the compiler's own CSV loader (`load_csv_rows`) into the installed format's
  `VariantRow` and `StudyRow` before anything is written; a refusal is printed verbatim. Every message a person
  reads names the version actually installed, never a literal: the refusal said 0.11 while the environment ran
  0.12.1, and a seat chasing a toolchain question lost minutes to it (2026-12-22).
- **Reported by reason, with a count, never dropped silently**: what the format has no column for (a study's `ci`,
  `role`, `independent_of_anchor`; the effect's `effect_unit` on a variant, `effect_model`, `oriented_from`,
  `direction`; a `clinvar` entry), a `quote_absent`, a negative without text, a tier with no priority, an effect
  allele in no genotype. And per genotype, each curated row whose weight differs from the seed's (seed against
  export), so the curator sees what curation changed.
- **`quote_sources.csv`**, beside `spec/` in the module folder (into `--out` when given; the compiler never reads
  it): one line per exported row's cited quote, `rsid`, `pmid`, `note`, `quote` (its id), `depth` (the reading's),
  `result` and `file`, sorted by rsid number, then note and quote. `result` is what `curate check quotes` finds in
  `$CURATION_CACHE`: `located` (`file` the cached file it is in: `<key>.txt`, or a supplement's
  `<key>.supp-<name>.txt`), `not_found`, `no_text` or `shallow_text` (unknown: what it was read in is not cached,
  or only its abstract is), `no_cache` (the export ran without `$CURATION_CACHE`, said on its output: unknown), or
  `quote_absent` (the study cites no quote). It lets a module's README say why the enricher's literature pass,
  which searches only an abstract or a body text, finds fewer quotes than were authored (dna-seq/just-dna-compiler#53).

- **`heritability.csv`**, beside `spec/` in the module folder (into `--out` when given; the compiler never reads
  it, because the published format has no column for any of this): one line per report section and estimate,
  `category`, `kind`, `low`, `high`, `bound`, `status`, `short`, `groups`, `pmid`, `note`, sorted by those columns. `category` is the
  section as the report names it, from each group's `category` in `vocab.yaml`; a module whose groups carry no
  category reports one section and the entry's own trait stands in its place. `groups` and `pmid` are lists
  separated by `|`. `kind` is `twin_or_family`, everything inherited, `common_variants`, the share of the
  differences between people these spots explain, `share_of_heritable`, the share of what is inherited that
  they explain, whose denominator is the twin figure rather than the population, or `one_region`, the share of the
  differences between people that one named stretch of the genome explains: the four measure different things, and
  a chart that puts them on one axis says something none of the estimates says. In `vocab.yaml` the four are
  written `twin` or `family`, `snp`, `of_heritable`, and `region`. `short` is the few words a reader meets beside the bar, written for a reader rather than cut down from `note`, which stays the curator's record of where the figure came from; it is optional, and a `short` that prints a share the entry's `value` does not state is refused, because a figure nobody checked is worse in the reader's cell than in the curator's. **Two figures shown under one report section may not carry the same `short`**, and that is refused too: the section draws a bar for each, one under the other, and the cell is the only text telling them apart (lipidmetabolism printed two bars both reading "Chinese adult twins", one of them HDL and one triglycerides). Where a section carries several figures, write the trait into the cell — "HDL, Chinese adult twins" — which no check can enforce, because only the curator knows which bar is which. `low` and `high` are the vocabulary's own unit, a share of variance from 0 to 1, and they are
  **equal where the vocabulary states a point**: a single figure is a point, never an interval with invented ends.
  `bound` is empty for an estimate, and `at_most` or `at_least` where the study states a limit rather than a
  measurement — written `bound` in `vocab.yaml`, beside the value. A paper saying a trait is **under 20 %
  heritable** has given neither 20 % nor the range 0 to 20 %: the figure alone, drawn as a bar, claims a
  measurement the paper did not make, and the range invents a lower end that appears in no quote
  (bones_joints_pain, 2026-12-24). **A bound states one figure, so a range may not carry one** and that is
  refused: a study reporting an interval has reported an estimate. A reader-facing renderer draws a bounded
  figure as a ceiling or a floor, never as a point; until one does, the cell says it in words ("Breaking a bone,
  twins, at most 20 %").
  `status` is `found`, or which absence it is where no figure exists: `not_yet_found` (nobody has published one),
  `not_applicable` (the section reads one person's pair of gene versions, where how much a trait varies across a
  population is a question that does not apply), or `unknown` where the vocabulary's reason says neither, which is
  counted as a gap rather than guessed. A section with no figure keeps its line, so no figure stays distinguishable
  from a figure of zero. The prose note stays exactly where it is and is carried in `note`: it says what a number
  cannot, and it is the thing a bar chart is most likely to flatten.

`vocab.yaml` may state, per paper, the unit its effects are in: `study_units`, a list of `{pmid, measure, unit, cites}`, `measure` the
OR, HR or beta the unit is for, the unit naming what it is per ("odds ratio per copy of the effect allele") and `cites` the quotes of that paper that state the
model (`curate check rows` resolves them). The export writes it on every study line of that paper and that measure, seed or row, that
has no `effect_unit` (a line of another measure or of none keeps none; a paper mixing models states its units on the rows), each counted (`study line without effect_unit: its paper's unit`). A paper not listed keeps its lines as they
are: an unknown model stays unknown.

`vocab.yaml` may also state a paper's population codes: `study_ancestry`, a list of `{pmid, population, ancestry,
cites}`, `population` the study line's population text whole or its part before the first ';' or ':', `ancestry` the
codes (AFR, AMR, EAS, EUR, SAS) and `cites` the quotes of that paper that state them (`curate check rows` resolves them).
The export writes the codes on each line of that paper and population with no `ancestry`, counted (`study line without
ancestry`); a population no entry names keeps none, so an unknown ancestry stays unknown.

`vocab.yaml` states how heritable each trait the module reports is (Anton, 2026-12-16: "when the user opens the report
she should know"; "If it is low heritable the user must know"): `heritability`, a list of `{trait, kind, value, cites,
groups, note}`, `kind` `twin` or `family` (how much of the variation between people is genetic at all) or `snp` (how much common
variants explain), `value` a share from 0 to 1 or a range (`0.30–0.50`), `cites` the quotes stating it (resolved by
`curate check rows`, which also fails a value printed in none of its quotes, as a share or a percentage), `note` optional plain words (the population, or what the value leaves out). A trait may have one
entry of each kind. The module seat writes them into the module's description in plain words; a trait with no entry says
its heritability is not known.

**Every report section carries its heritability** (Anton, 2026-12-20: "users see somehting like 5x times higher odds but
they do not know if it is 1% or 70% heritable"; "the tempalte MUST HAVE IT"). `groups` lists the groups (report
sections) an entry's value is shown under; every group in `groups` is named by at least one entry, or by
`heritability_unknown`, a map from the group to why no figure is given, in plain words ("no twin or SNP estimate
found"). `curate check rows` fails a group named by neither, a name that is no group, and a group given both a value and
a reason. The report shows the span across an entry's kinds (twins, families, common variants) at each section's table,
just-dna-lite's https://github.com/dna-seq/just-dna-lite/issues/44.

An anchor study whose effect allele and effect size are the row's effect, and which states no `effect_unit` of its own,
is written with the row's `effect_unit`, so `studies.csv` says the unit and the per-copy model; each such line is counted
(`anchor study without effect_unit`). A study with another estimate keeps its own unit or none.

A row may name the quotes its unit rests on inside its `effect_unit` ("… per copy of the effect allele (pmid-X#q3)"). The
report prints the unit to the reader, so the export writes it without them: a parenthesis holding only cites goes whole,
a cite among other words goes alone, and each line is counted (`effect_unit naming its cites`). The row keeps them.

## The joint index: `index/variants.csv`, `index/studies.csv`

Every module's variants and every article cited, so a curator or the scout sees what another module already holds,
curated or cites before taking it up. Generated by `uv run curate index` from the seeds, the rows and the corpus,
never edited by hand; `uv run curate index --check` exits 1 when the committed copy is stale, so it is rerun and
committed with any row or note that changes it.

- `variants.csv`, one line per (rsid, module): `in_seed`, `seed_tier` (the seed's `tier:` flag), `curated`,
  `verdict` and `tier` (the row's). An rsid on several lines is held by several modules.
- `studies.csv`, one line per article: `key` (the note's, or `pmid-<PMID>` for one only a seed cites), `pmid`,
  `doi`, `title` and `depth` (from the note, empty with none), `curated_in` (modules whose rows cite its note),
  `seed_cites_in` (modules whose seed cites the PMID), `rsids`.


## Evidence that is a tally of ours, not a study

openSNP's recovered archive lets a row say "of the contributors with your two copies, this share said that". Such
a row cites **a count we computed over a public dataset**, not a paper, and that is a different kind of claim from
every other row this repository ships.

**It may only appear in its own marked place.** Its own module, or its own section or tier inside an existing one,
headed in the reader's words — what volunteers reported about themselves, rather than what a study measured. It is
never a row sitting unmarked beside rows that cite papers: side by side a reader cannot tell them apart, and the
weaker borrows the authority of the stronger. That is the fault D9 removed from four modules, and it is harder to
see here than it was there.

**No such row states a risk, an odds ratio or a recommendation.** It describes those people. The moment it says
what the share means for the reader, it has become a claim the data cannot carry and it comes out.

**Every such row carries the number of people behind it, and nothing is shown below a floor set in advance.** The
contributors are real and their files are public; a share computed over three of them is meaningless and is nearer
to pointing at individuals than this repository should ever be.

**A trait is tested with this data or described from it, never both.** `curate` checking a shipped module against
these people and a row of that same module quoting them are the same data on both sides of the check, which agrees
perfectly and means nothing (§2, "Never fill a value from the same source that checks it").
