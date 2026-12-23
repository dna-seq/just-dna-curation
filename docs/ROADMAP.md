# Roadmap

Open work only, in order. Each item is a `## RM<n> — <title>` heading with a `**State:**` line and an `**Owner:**` line below it
(the seats kit's plan grammar: `unattended`, `urgent`, `building`, `waits until YYYY-MM-DD`, `after <ID>`,
`blocked: desk #N`).

## RM36 — The gene a variant acts on, instead of the gene it sits next to
**State:** unattended
**Owner:** curator

Anton, 2026-12-23, asked whether eQTLGen phase 1 could become a module or improve the ones we have. Three seats
answered him; this is the one plan they converge on, so he gets a decision rather than three opinions.

**Not a module.** eQTLGen reports which variant changes which gene's activity in blood, across 31,684 people in 37
cohorts. "Your version of this spot goes with more of this transcript in blood" is not something a reader has or
feels, and a report full of it is the kind of text we have been told twice not to write.

**The fault it fixes is ours and it is countable.** 810 of our row files tell a reader a variant is "in or beside"
a gene: 697 in bones_joints_pain and 113 in heart_vessels, verified by reading the files rather than taken on
trust. That phrase is the nearest gene on the map, and for a regulatory variant the nearest gene is frequently not
the one it acts on. Where the evidence names a gene, the row can say which gene and why instead of gesturing at
the neighbourhood.

**The line this work does not cross.** A variant changing a gene's activity is not evidence that it changes a
trait. Seven rows were dropped from cognitive_intelligence on 2026-12-23 for exactly that confusion, mechanism
written up as evidence. So eQTL data improves what a row *says* about itself and never raises a row's tier, and a
row with no trait evidence does not acquire one by acquiring a gene.

**Check the cheap route first.** `colocalisations.csv`, `expression_effects.csv` and `locus_to_gene.csv` already
compile, and our colocalisation model is built around Open Targets' own output, down to its column names and
method labels. Open Targets already colocalises GWAS against eQTL studies, eQTLGen among them. So read theirs
before processing gigabytes ourselves, and only go to the raw files where they have not covered what we need. No
module of ours carries a single row in any of those three tables today.

**Two practical warnings from the curator's reading.** The files are gigabytes and live in the cache, never in the
repository. And eQTLGen's own changelog records a release in which every direction was reversed, so the current
file is taken and that changelog is read before any sign is trusted.

**Order:** bones_joints_pain first, where 697 of the 810 are, after the current cognitive_intelligence pass.

## RM35 — Cognitive intelligence, curated so the eight famous rows do not carry the module
**State:** unattended
**Owner:** curator

Anton, 2026-12-23, asked whether we have an intelligence module in production. We do not, and nobody had read the
one he published. Told that, and told why this is the trait where our evidence rules bite hardest, he answered:
"build on top of cognitive intelligence". So `antonkulaga/cognitive_intelligence` 2.0.4 is pulled and frozen
(`d367992f`), and this item is the curation.

**What the pull holds.** 32 variants over 31 genes as 96 genotype rows, and 89 study lines citing 32 distinct
PubMed ids: one paper per variant, so no row in the module carries independent replication. 81 of the 89 study
lines are GWAS, several on very large European cohorts, and that half is good material.

**The eight that are not.** COMT `rs4680`, BDNF `rs6265`, KIBRA `rs17070145`, ANKK1 `rs1800497`, SNAP25
`rs363050`, FKBP5 `rs1360780`, OXTR `rs53576` and APOE `rs7412` come from candidate-gene studies, and not one of
them states a p-value, an effect size or a study population anywhere in the module. These are the best-known
variants in behavioural genetics and the ones a reader will recognise and want to believe. They are also the
literature's standard example of findings that did not survive well-powered replication. A module that presents
them beside a three-million-person GWAS, in the same type, with the same confidence, is telling a reader something
false about what is known.

So each of the eight is read against its paper and then either carries its statistics and a tier that says how
weak it is, or it is dropped with the reason recorded. Deciding that per variant is the work; a blanket answer in
either direction is not.

**What else must change before anything ships.** The 60 hand-set per-variant weights go, as D9 removed them from
the four older modules and for the same reason. `conclusion_lay` is empty on all 96 rows while `conclusion` is
written for a specialist, so every reader-facing text is written from scratch. No corpus note exists for any of
the 32 papers, so no quote is checkable yet and `curate check quotes` cannot pass.

**And the thing this module must say out loud.** The evidence is almost entirely European-ancestry, and a score
fitted in one population does not transfer. That belongs in the reader's own words beside the result, not in a
methods appendix, because on this trait a reader will over-read a number more than anywhere else we curate.

## RM34 — Eye and skin colour as the published model, not only as rows
**State:** urgent
**Owner:** lead

Anton, 2026-12-14, on the colour prediction models: "I think we have to have it integrated for skin/eye but we have
to check if it is in line with our just-dna-lite format and if code of upstream libs/format needs changing". He asked
again on 2026-12-23, having seen nothing in the report.

**More was done in 2026-12-14 than this item first said.** The scout queued the three papers that day, and the
request went upstream the same day as https://github.com/dna-seq/just-dna-compiler/issues/55, which described
IrisPlex's two logistic equations and said why no class of format 0.11 could hold them. Upstream built it: the
`scoring` module, the `multinomial_logit` link and the two compiled tables below are that issue's answer. What
nobody did was notice it had landed, so our side was never started and this item was never filed. The issue is
still open, and 2026-12-23 told it what we verified.

**The format check, made 2026-12-23: it fits, and nothing upstream needs changing.** `just_dna_format.scoring`
carries `ModelTermRow` and `ScoreReferenceRow`, and the compiler reads `model_terms.csv` and `score_references.csv`
as first-class spec tables. One row per variant per outcome class, the outcome in `phenotype`, the intercept as
`covariate: constant`, and the link vocabulary holds exactly two members, `identity` and `multinomial_logit`. The
second is the shape IrisPlex and HIrisPlex-S are.

**What is missing is on our side and in the evidence.** `curate` knows neither table: it cannot write one, cannot
check one against its citations, and `docs/FORMATS.md` does not describe either. That is this item. Beside it, the
coefficients have to come from the papers: Liu 2009 (PMID 19278628) is free at the publisher, while Walsh 2011
(PMID 20457092) and Chaitanya 2018 (PMID 29753263) are paywalled, the official manual publishes rules without
numbers, and the web tool computes on Erasmus MC's server. A later open-access paper reprinting the table is a
legitimate source and is being looked for; which paper a number came from is recorded, never blurred.

**What this must not become.** A score we compute ourselves from weights we chose is what D9 removed from the four
older modules. This is the opposite: a model published by its authors, carried with its own citation, its own
accuracy and its own reference distribution, and refused rather than approximated where a coefficient cannot be
read. A coefficient nobody could obtain stays unknown and the model is not shipped half-filled.

## RM29 — The statin panel's reference bases, so an ordinary genome stops reading as unknown
**State:** urgent
**Owner:** module

Anton, 2026-12-22, reading Livia's report: "it is full-genome sequencing and the stuf fis known", of a line saying
SLCO1B1's function is unknown because her file lists none of the 35 positions the result reads.

It is not a sequencing fault. A plain VCF carries only the places a person differs from the reference, so someone
ordinary at all 35 positions has none of them in the file. Our `modules/statin_response/spec/haplotypes.csv` has a
`ref` column for the reference base at each position and it is **empty on all 302 rows**, CYP2C9 and SLCO1B1 alike.
A caller with no reference base cannot tell "matches the reference" from "nothing is known", so it says unknown,
and it will say so for most whole genomes.

Fill `ref` for all 302 rows from the GRCh38 record. `curate check alleles` already checks a filled reference base
three ways, contradicted by the genome, confirmed by it, and no record at all, which stays unknown; the tests exist
in `tests/test_check_alleles_panel.py`. Nothing new has to be built.

What this does not fix, and the module's text must say so rather than imply otherwise: absence from a VCF is also
what a stretch that was never callable looks like. Coverage is the only thing that separates the two, and until a
report reads a file carrying it, a result resting on absence is resting on an assumption. Say which assumption, in
the reader's own words, beside the result.

## RM32 — The rows that hold a number but not the right to scale it
**State:** unattended
**Owner:** curator

Anton, 2026-12-23, of odds printed as text where he expected a bar: "I think the lead was fucking lazy for those
moduels". He is right for several of them. A bar needs a measured effect per copy; a row that does not state the
model gives the report nothing to scale, so it falls back to words.

Measured across all 6,839 curated rows: 4,950 can carry a bar, 1,889 cannot. By module, worst first: thrombophilia
1 %, coronary 36 %, gut_liver_teeth 48 %, skin_looks 63 %, sleep_rhythm_quirks 68 %, big_five 79 %.

Three causes, and only the first is work we have not done:

- **819 rows hold a size and state no per-copy model in `effect_unit`.** gut_liver_teeth 306, thrombophilia 214,
  skin_looks 129, sleep 121, lipidmetabolism 32. Where the paper does give an effect per copy, the row should say
  so and the bar appears. Where it does not, the row keeps saying so: **a bar whose length we invented is worse
  than text.** Thrombophilia is the extreme: 214 of its 223 rows are in this group, which is why it draws almost
  no bars.

  **The trigger is `effect_unit`, not `effect_model`.** just-dna-lite draws a bar where the unit states a per-copy
  model, which is the same field our own `_states_per_copy` reads; the first measurement of this item used the
  model and reached the same total by luck, 4,950 of 6,839, with a different split. Measure the field the renderer
  reads, not the one that sounds right.
- **1,070 rows carry no effect block at all**, mostly legacy rows taken from a seed list rather than read by
  hand. That is re-curation, not a bar.
- **The medicine modules are at 0 % and should be**: statin_response, drug_response and lactose_tolerance read a
  result from a pair of gene versions, which has no per-copy size. What those need is a tier or a phenotype with
  an icon, which is the same complaint he made about a bare "1A" the same night.

Order: thrombophilia and coronary first, both in production and both read on his and Livia's genomes; then
gut_liver_teeth, skin_looks, sleep. Report the before and after count per module rather than a claim of done.

## RM12 — Coronary curation resumes from the scout queue
**State:** unattended
**Owner:** curator

The rows the scout queued for coronary (`scout/queue.md`; the rs5742904 cohort papers first), then the queue's order of
work in `modules/coronary/PROGRESS.md`. The legacy rows' verdicts that say "weights kept" stay as history (08d9427).

## RM14 — Scout sweeps every module
**State:** unattended
**Owner:** scout

New papers for every module in `modules/QUEUE.md`, queued in `scout/queue.md` under each module they bear on.
