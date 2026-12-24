# Roadmap

Open work only, in order. Each item is a `## RM<n> — <title>` heading with a `**State:**` line and an `**Owner:**` line below it
(the seats kit's plan grammar: `unattended`, `urgent`, `building`, `waits until YYYY-MM-DD`, `after <ID>`,
`blocked: desk #N`).

## RM40 — `curate fetch` stops at the article and never looks at its supplement
**State:** unattended
**Owner:** lead

**What it cost, measured rather than imagined.** On 2026-12-23 three subagents and the lead spent a day deciding
that the HIrisPlex eye and hair coefficients were unobtainable. They are in Supplementary Table 3 of Walsh 2014
(PMID 24528593), the authors' own Excel prediction tool, and the publisher serves that file openly although the
paper is paywalled: a plain GET to the CDN returns it, 200 and sixty kilobytes, verified that day. The ladder had
asked Europe PMC whether the article was open access, been told no, and stopped.

**The fault.** `fetch` treats "is the article open?" as "is anything of this paper reachable?". Those are
different questions, and for a supplement they are often answered differently — supplementary files are commonly
served from a publisher's static host with no paywall in front of them, because the paywall sits on the article
page. A reading that needs a coefficient table, a methods figure or a data file is exactly the reading that needs
the supplement rather than the article, which is also why exit 4 exists.

**Measured 2026-12-24, and it narrows this item rather than closing it.** Europe PMC's supplementary-files
endpoint is `{base}/<PMC id>/supplementaryFiles` — neither `MED/<pmid>` nor `PMC/<pmcid>` is that path, both
answer 404 — and it serves an archive **only for an article it calls open access**: one it holds otherwise
answers 200 with an XML error in place of the archive. So this route reaches the articles whose full text we
already have, and not the paywalled ones this item was written for. Worse, the search record's `hasSuppl` answers
a different question than it appears to: Walsh 2014 (PMID 24528593) carries `hasSuppl: N` while the publisher
serves its Supplementary Table 3 openly to anyone who asks.

**Two more measurements, each of which changed the code.** The archive carries the article's own figures unless
the request says `includeInlineImage=false`: one paper's supplement arrived as three megabytes of gifs and jpgs
with two real files among them (PMC3258128). And the index and the store disagree — PMC5334499 is recorded as
`hasSuppl: N` and the endpoint answers for it all the same — so a run that asks for the archive asks the store
rather than trusting the index, which costs one request and settles it.

**Done so far.** `curate fetch` now reports what Europe PMC holds on every line and writes it into the sidecar,
in words that cannot be misread as the article having none: `in_hand`, `held`, `not_in_europepmc`, `unknown`.
`fetch --supplement` brings a held archive into the cache beside the text and lists its member names without
unpacking it. A reading can no longer conclude "unobtainable" with a supplement sitting in Europe PMC unmentioned.

**What is left, and it is the part that cost the day.** The publisher's own route for an article with no open
full text: the landing metadata that names its supplementary files. Crossref does not carry them (checked for
this paper: its `link` entries are text-mining copies of the article, nothing else), so this means reading what
the publisher declares, which the headless browser step already reaches.

**Why that route is not a plain GET, measured on this paper 2026-12-24.** Its DOI resolves to a JavaScript
redirect shell of 2.7 kB with no article and no supplement in it, so a scrape of what a GET returns finds
nothing — this is why the ladder's browser rung exists rather than being a nicety. The same page declares
`tdm-reservation: 1` with a policy URL, which is the publisher's machine-readable reservation against text and
data mining. **So the remaining work is not "scrape the landing page".** It is: read what the publisher
declares, including that reservation; fetch a named supplementary file a curator is going after, as a person
would; and never walk a publisher's pages in bulk. A tool that mined every landing page it met would be both
rude and, here, told not to.

**Landed meanwhile:** a run that stops at the abstract now prints the article's own DOI link and says the next
rung is the publisher's page through the browser step. The ladder's cost was never the missing route; it was
stopping with nothing in front of the reader.

**What it should do.** For an article with no open full text, ask what supplementary files it has and try them,
and say in the result what was found: no text and no supplement is a different answer from no text but a
supplement in hand. Europe PMC exposes a supplementary-files endpoint for anything it holds, and a publisher's
own landing metadata names them for much of what it does not.

**What it must not do.** Guess a CDN path from a DOI, or present a file as the paper's supplement without having
been told it is one. A fabricated URL that happens to 200 is worse than a miss.

**And it does not relax the ladder.** A supplement reached this way is still a machine route; a person is asked
only after curl, the literature tools, the supplement route and a browser have all failed.

## RM39 — Check a shipped module against what people say about themselves
**State:** unattended
**Owner:** lead

**The archive is down and whole, 2026-12-24T03:20Z:** 33,376,559,758 bytes on disk, matching the
size the server declared, so this item and RM38 are no longer waiting on the download. It is not yet unpacked,
and nothing has read a byte of it: whole is not the same as usable, and the 7z extraction is the next step.

**The colour traits are not this item's to use (D43).** Tanning, freckling and hair colour go to RM38 as
training data with a held-out split; this check runs on traits no model of ours trains on — lactose tolerance,
blood type, earwax. The scout's eight direction comparisons on the colour variants (728a9f77) are quoted as a
direction read, never as validation of `skin_looks`.

Anton, 2026-12-23, on the recovered openSNP archive: "If openSNP archive can be downloaded can you actually check
what is there and how we can use it in our modules". The trait sweep is the scout's; this item is the use.

**We have published twenty-five modules and never once checked a module's call against what a person reports about
themselves.** Rows are checked against papers, reports against reviewers. Neither is that. openSNP's final dump
gives, under a public-domain waiver, people who published both a genotype file and a trait, counted on this
machine: lactose intolerance 783, blood type 603, ability to tan 699, freckling 609, colour blindness 804, earwax
type 431, among 752 columns holding at least one answer over 6,804 people with a genotype file.

**Lactose tolerance first**, because the module is in production and 783 of these people answered. Then blood type
and earwax, both strongly determined by one place in the genome.

**What this check can and cannot show, written before any number exists.** Self-report is not the trait: a person
may avoid milk without the genotype, or carry the tolerant genotype and avoid it anyway. So **a mismatch is not
automatically our fault and agreement is not proof we are right**, and no accuracy-sounding figure comes out of
this. What it catches, and nothing else we run catches, is a module wrong in a way no paper can reveal: a flipped
allele, a wrong reference base, a call backwards for everybody. On a trait with one dominant site, a mismatch rate
above a few per cent means the fault is ours.

**So the output is a finding, never a score.** Either "nothing here contradicts the module", or a named, reproduced
disagreement with the rows it comes from. A module is never tuned to improve its agreement with self-report; that
would be fitting our evidence to a noisy label, which is the fault D9 removed from four modules in a different
costume.

**And nothing from this data reaches a reader, in this item.** These are other people's genomes and other
people's answers, published for research. Here they test our work; they do not appear in it.

**A module built from the same data is a separate thing, and the two must not touch.** Anton, 2026-12-23: "Do you
think we can have just open-snp report as some people love it and want to get results in open-snp structure?" —
agreed, as one curiosity module whose rows read "of the contributors with your two copies, this share said that",
the scout holding the plan. Three constraints are the lead's and belong here, beside the check, because the thing
that could go wrong is the interaction between them:

* **A trait is tested with this data or described from it, never both.** If we check the lactose module against
  these people and also build a lactose row from them, the check is the module checking itself and agrees
  perfectly. That is the fault §2 names first, in a new costume.
* **Its own evidence tier, and no row of it ever states a risk, an odds ratio or a recommendation.** Every row we
  otherwise ship cites a paper; these rows cite a tally of ours over a public dataset, which is the shape D9
  removed from four modules. What keeps it honest is that it describes people rather than claiming an effect, and
  the moment a row says what the share means for the reader it has become a claim we cannot support.
* **A floor on how many people stand behind any share, set before the first one is computed.** These contributors
  are real and their files are public; a share over three of them is meaningless and is closer to pointing at
  individuals than we should ever be.

## RM38 — Our own eye, hair and skin colour model, trained and validated rather than borrowed
**State:** unattended
**Owner:** lead

Anton, 2026-12-23, answering the question of what to do about the colour model we cannot copy: "for eye and skin
nothing blocks us for researching the patent , so please reproduce it, learn how they did it and the train a
proper machine learning model that will put them to dust by its accuracy". That closes desk
https://github.com/longevity-genie/desk/issues/243 with a fourth answer none of our three options held.

**The labels are openSNP's, and they are this item's alone (D43):** tanning, freckling and hair colour from the
volunteers' own answers, with a split held out before any fitting and unread until the model is finished. A
held-out split measures generalisation within openSNP and is never reported as an independent check of our rows.

**Why this is not what D9 removed.** D9 took a score out of four modules because its weights were ours and chosen.
This is the opposite and must stay the opposite: a model fitted to data, held out, validated, with its accuracy
measured per outcome class and published beside it, and refused rather than shipped where the validation does not
support it. The moment it becomes weights we picked because they looked right, it is D9 again and it comes out.

**What the patent turned out to be**, read rather than quoted (CLAUDE.md §8 carries the correction). EP2195448B1,
"Method to predict iris color", Erasmus MC, filed 2007-08-20, expiry 2027-08-20. Five claims, every one confined
to HERC2 and to the iris: assay of fifteen named HERC2 variants or a HERC2 marker in LD with them, three
single-variant rules, and one laboratory probe method. It is the 2007 discovery patent, not the multinomial model,
and it reaches neither hair nor skin nor the other thirty-odd variants the published system uses. The EPO
post-grant record shows it lapsed for non-payment in Germany effective 2014-03-01, and in BE, CH, CY, CZ, DK, HU,
IT, LT, LU, LV and MT; only France shows renewal payments, last at year twelve in 2018. **That is a register read,
not legal advice**, and anything that comes to rest on it wants an hour from someone qualified against the German
and European registers.

**The risk runs toward this item, not toward what we already ship** (the curator, 2026-12-23). Our existing HERC2
rows report an effect per variant with a scale — one copy of T moves a self-rated eye-colour score by 2.605 points,
in 157,483 people — rather than returning a colour. Claim 1 is precisely about taking a HERC2 genotype and
returning a colour. So the shape we ship today sits outside the claims and the shape this item would output sits
inside them, wherever the patent is still alive. Nothing in `skin_looks` or `eyes_ears` names the patent and
neither needs changing. What this item owes: when the model has a shape, an hour from someone who gives legal
opinions, **on what it outputs** rather than on what it was trained on, before it ships. If a class output is
fine we have lost nothing; if it is not, a per-variant output is still worth building and we already write those.

**What a sober gain looks like, so the item is not measured against a boast.** Blue against brown is near its
ceiling: one variant, rs12913832, carries most of eye colour in Europeans, and no modelling adds signal the
biology does not hold. The room is in green and hazel eyes, where the published system is much weaker; in hair,
especially shades of blond and brown, where no single variant dominates; in skin as a gradient rather than a few
boxes; and in anyone not of European ancestry, where the published models were trained thin. The lever is more
people, far more variants than forty, and a phenotype that is measured rather than guessed — not the model class.
Their reported accuracies go here as figures read from the papers, not quoted from memory.

**The training data, surveyed 2026-12-23, and the headline is that we can start without anyone signing anything.**
openSNP shut down and deleted its data on 2025-04-30, but its final dump survives on the Internet Archive under
CC0: https://archive.org/details/opensnp_datadump.20250407. Counted in the phenotype tables on this machine rather
than read off a page — **about 1,700 people with a genotype file and an eye-colour answer, about 1,000 with hair,
about 740 with both, about 1,100 with skin or tanning.** Three consumer genotype files checked against the
published 36-variant list carry rs12913832 directly, and 22 to 23 of the 36. The phenotype tables are preserved
on this machine's large-file storage beside the other datasets, outside git since they are not ours to republish;
the genotype files themselves are a 33 GB download, measured at about five hours through our proxy.

**Two hazards in it, both measured.** The labels are free text the users typed: 52 distinct answers in the eye
column, so classing them is curation and not parsing. And **29 rows answer the eye-colour question with the
person's own rs12913832 genotype** — those teach the model the answer and are dropped, never parsed. The archive
item was uploaded by a private individual rather than by openSNP, with no published checksum; it cross-checks
against the 2017 staff-uploaded dump for structure and growth, which is corroboration and not proof.

**The honest ceiling without a signature is about 1,700 mostly European people**, against roughly 9,500 for the
system we are measuring against. That is a credible model and an honest validation, not a model that beats theirs
on blue against brown. Two further free sets help: ENA PRJEB35224, 286 people with exome sequence over 53
pigmentation genes and expert photograph-graded labels, which is the best label quality obtainable openly and the
only open source covering MC1R properly; and a Kazakh set of 515 under CC BY, useful for the brown end.

**The Estonian Biobank is decided and the answer is no.** It holds about 200,000 genotyped people and records eye
colour where UK Biobank does not — UK Biobank carries hair, skin and tanning and has no eye-colour field at all —
but it costs about €6,020 to apply plus €1,250 for their secure environment. Anton, 2026-12-23: "we have no money
for that". So we train on openSNP and the free sets, and **where our accuracy lands below theirs the report says
so** rather than quietly hoping. That cost was named before the question was asked and it is not renegotiated now.

**Still open and free:** two dbGaP melanoma studies would add about 4,600 Europeans with eye, hair and skin,
roughly quadrupling the training set. They need a signature rather than money — a permanent independent
researcher plus an institutional signing official. Asked; nothing waits on it.

**Not obtainable by anyone, so nobody should look:** CANDELA, with instrument-measured skin pigmentation and
photograph-measured iris colour in 6,236 people, whose ethics approval forbids release in the authors' own words;
the published system's own training sets; and the 23andMe arm of the largest eye-colour scan. Every eye-colour
study in the GWAS Catalog is top-hits-only — there are no full summary statistics for eye colour anywhere, and no
polygenic score for it in the PGS Catalog, while hair and skin have several under CC0.

**The work, in order.**
1. The training data, above: pull the openSNP genotypes, curate the free-text labels into classes with the rule
   written down, and drop the contaminated rows.
2. The method as the papers describe it, read for what it does rather than for its numbers: which variants, which
   outcome classes, which link, how the classes were defined from photographs or self-report, and how accuracy was
   measured. None of that is secret; only the fitted parameters are.
3. Our own fit, judged by `docs/COLOUR_VALIDATION.md`, which fixes the split, the measures, the comparison and
   what would make us throw the model away — all written before any model exists, as the labelling rule was. A multinomial regression over forty variants in a few thousand people is seconds of computation, so the
   cost here is the data and the discipline, not the machine.
4. **The head-to-head, which is now clean.** The authors' published eye and hair models, with their intercepts,
   are in our compiler repository already. So their model and ours run on the same held-out people, in our own
   code, from published numbers — no guessing what a webtool would have said, and nothing sent to anyone's
   server. That removes the question `docs/COLOUR_VALIDATION.md` reserved for Anton.
5. The model written as `model_terms.csv` and `score_references.csv`, which is RM34 — so RM34 stops being a writer
   with nothing to write and becomes this item's last step.

**What must be stated wherever the result appears.** Which data it was trained on, its ancestry composition, how
the colour categories were decided, and the accuracy per class. A model that beats theirs on a European set and is
untested elsewhere says exactly that.

## RM37 — Other species, from what the evidence actually supports rather than from the species list
**State:** blocked: desk #244 for the licence (https://github.com/longevity-genie/desk/issues/244); the parts that
do not need it are unattended
**Owner:** lead

Anton, 2026-12-23: "I remember I had a plan to add other species: cow, mice, cat, dog, horse whenever we have
enough annotations. The work must be done ... to prepare both UI, backend and curation for them. Also, the curator
has to download all avaliable variant annotations datasets and decide which species to start from ... if we do
analysis on say dogs it should not run human mdules on them and vice versa we also need filters in the module
catalog ui ... If for example for species we donot have prs- better no t to display a tab. Also, prioritize the
species on which we have the most high quality variants data." And, on the genomes themselves: "in tersm fo
species genomes and annotations becasue of kron-genome work we have pretty much all of them downloaded."

**What five surveys found, 2026-12-23.** Counts are of curatable trait-to-variant records, not of variants in a
reference: dog about 300 to 380 traits, cattle 303, cat 219, horse 120. Mouse has far more than any of them and is
the wrong shape for us: its records are about inbred strains, so they describe a line rather than an individual
animal, and a report on one animal's genome is not what they answer. **Three facts hold for every one of the four.**
There is no GWAS catalogue, so nothing plays the part the human catalogue plays in our tiers. There are no
published polygenic scores, so a species tab offering one would be empty, which is Anton's own point about not
showing a tab we cannot fill. And there is no gnomAD equivalent, so no allele frequency to put a finding in context.

**OMIA is the backbone for all four, and it names no licence at all.** Not a restrictive one; none. So we do not
know whether we may carry its records, and that is a question for a person rather than a judgement for us. It is on
Anton's desk and it blocks the curation half of this item for all four species.

**What is not blocked, and is moving upstream already.** The format carries no species or taxon field anywhere, so
a dog module could not say it was a dog module even if every row were ready, and nothing stops a human module being
run against a dog's genome. **The tools are better behaved than our first filing said**, and the correction is
worth keeping: the module-creator maintainer tested 0.13.0 and the tools decline rather than guess — a module
relabelled `CanFam3.1` compiles with its rows keyed by coordinate and the compile states that VRS identity is
GRCh38-only, and a GRCh38 `resolution.csv` is skipped as the compiler being GRCh38-bound, reporting
`fully_resolved: False`. What holds is sharper: **nothing refuses.** `genome_build: banana` validates with a
warning, and nothing in the spec or the manifest names an organism.

Filed as https://github.com/dna-seq/just-module-creator/issues/17, closed on 2026-12-23 because it was passed to
the format's own consumer inbox as S250, and **accepted there as RM652**: an optional `species` on the spec and the
manifest, an NCBI taxon id with the binomial beside it, a refusal where a stated species and a known assembly
disagree, and a warning for an unknown build. It does not wait on multi-build resolution. Our direct filing,
https://github.com/dna-seq/just-dna-compiler/issues/59, is the same ask and is asked to be closed as a duplicate so
one item is tracked rather than two.

Our side is now to say what a module of another species needs from the format in our own terms, and to watch RM652
rather than to file again. One thing already passed to them: for all four species there are no published scores and
no frequency reference, so a consumer reading a module's species should expect those tables **absent** rather than
empty, which is Anton's own point about not showing a tab we cannot fill.

**Order, when the licence clears:** dog first, then cattle, then cat, then horse. Mouse is not in that line and
needs its own decision about what a strain record means for a reader, which nobody has made.

**What this must not become.** A module that reads like a human one with the species swapped. Our evidence tiers
rest on a catalogue, a frequency reference and a replication practice that none of these species has, so the tiers
have to be rewritten for the evidence that exists before a single row is curated, not after.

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

## RM34 — A published model carried as model terms, not only as rows
**State:** after RM38 — the writer had no model waiting for it while colour looked unreachable; RM38 now produces
one, and this item is its last step rather than a thing on its own.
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
check one against its citations, and `docs/FORMATS.md` does not describe either. That is this item, and it still
stands: the table writer is worth having for any published model.

**Corrected 2026-12-23, within hours: the eye and hair coefficients are obtainable, and we already had them.**
`reference_examples/hirisplex` in our own compiler repository carries all three published models with every
intercept, taken on 2026-12-15 from Supplementary Table 3 of Walsh 2014 (PMID 24528593), the authors' own Excel
tool. **The paper is paywalled and that supplement is not** — a plain GET to the publisher's CDN returns it,
verified here. So carrying the published eye and hair models is ordinary work. Everything below is what was
concluded before that was found; it stands only for **skin**, which upstream judged unavailable for the same
reason and which Anton dropped on 2026-12-19.

**The original finding, which holds for skin alone:**
This is a finding, not a fetch that is still being retried. Four routes were run to the end. Liu 2009 (PMID
19278628) is two pages of correspondence, R192 to R193, with no supplement; Europe PMC records no open copy and
no PDF, and the authors' own repository at Rotterdam records it as closed access with no file deposited, which its
metadata endpoint answers plainly even while its web pages sit behind a bot check. A headless browser against the
publisher and against that repository returned Cloudflare's challenge and HTTP 403, which finishes Anton's
2026-12-14 ladder. Walsh 2017 (PMC5487854, CC-BY) prints the 36 per-variant coefficients and no intercepts, so it
cannot yield a probability. And the authors' own webtool manual, a public download, carries the two sentences that
decide it: the knowledge is covered by European patent EP2195448 and no part of the site or manual may be
reproduced without consent, and the tool's predictions differ from the published ones because the model was refit
on a larger database that was never published. So the published parameters are an old model, the live model is
unpublished, and reproducing it is refused in writing. Reading the intercepts off the tool by predicting a genome
carrying none of the variants would be exact arithmetic on the wrong model and against that notice, so it is not
done. No open implementation carries the coefficients either: a CRAN package, a Go toolkit for ancient DNA and
several converters all format input for the authors' website or tidy its output.

**So colour is not shipped as a model of ours.** What a reader sees instead is Anton's call, filed as desk question
https://github.com/longevity-genie/desk/issues/243; we build the recommended option, each variant's own effect in
plain words with the authors' tool linked for the single answer, unless he says otherwise.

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

## RM41 — statin_response 0.3.1: a diagnostic 0.13 raises that 0.12 never did
**State:** unattended
**Owner:** curator

**How it surfaced.** The 0.13 rebuild of statin_response, published to production as 0.3.0 on 2026-12-23, carries
a note for the module's authors that no 0.12 build ever raised: `study_effect_units_disagree`, under the SLCO1B1
and CYP2C9 results. D31 recorded that 0.13.0 adds four diagnostic codes and that we had read none of the roughly
10,700 changed lines behind them; this is the first of those codes to fire on our own work.

**Why it is not urgent and not ignorable.** It is curator-facing, so no reader meets it, and the module is in
production with a render the substitute reviewer compared against the cleared pair line by line. But a code
saying two studies' effect units disagree is the kind of thing that is either a labelling slip in our rows or a
real mismatch between what two papers measured, and only reading the rows against the papers tells which. A
diagnostic that fires and is never read is worse than one that does not exist, because the next person assumes
somebody looked.

**What done means.** Each firing site read against its source, the disagreement either corrected in the rows or
written down as real with the reason, and 0.3.1 published. If it turns out to be a false positive on a shape our
rows use legitimately, that goes to just-module-creator as a finding rather than being silenced here.

## RM42 — The LDL heritability line speaks statistics at a reader
**State:** unattended
**Owner:** curator

**The text, unchanged from the cleared pair and still live in production:** "uncertain, standard error 0.086, not
significant", in statin_response's LDL heritability line.

**Why it breaks a rule we already hold.** Anton's standing instruction is that no reader has to decode an
acronym or a coefficient to understand their own result, and that a report section names its heritability span
or says plainly that none is known. A standard error and a significance verdict are neither: they are the
apparatus behind the figure, printed where the figure belongs. The model-reviewer passed the pair because the
line is unchanged from what was already cleared, which is the right call on a toolchain rebuild and is also how
a fault survives a review — nothing compares a line against the rules when the comparison is against the
previous build.

**What done means.** The line says what is actually known about how heritable LDL is, in words, with the
uncertainty kept rather than dropped: "we could not tell" is an honest answer and "not significant" is not a
reader's sentence. It ships with RM41 in 0.3.1.

## RM43 — A reader is shown a tier letter and given nothing to read it with
**State:** unattended
**Owner:** curator, with the lead on where the text lives

**What a reader actually meets.** The report's tier column is ours. Each row ships `flags: tier:B`, and 17 of our
modules define those letters. A reader sees `B` in a results table beside their own genotype.

**Where the explanation is, and why it does not count.** Two places, neither of them usable as it stands. The
`holds` line in `vocab.yaml` is the real definition — "a lead of the source GWAS (P < 5e-8), genome-wide
significant there only" — and `vocab.yaml` is not shipped at all: it sits beside the spec in this repository and
never reaches a published module. The shipped `module_spec.yaml` carries a shorter version in its `method` field,
in the same register: "a lead of the source GWAS that replicated in an independent sample, same allele and
direction".

**Why this is a fault rather than a marked methods section.** Our own rule allows a technical section where
three things hold: it says who it is for, it comes after everything written for the reader, and nothing in it is
needed to understand a result. The third fails here. The letter is printed in the results table, so decoding it
is not optional reading — a reader cannot tell whether `B` means "we are confident" or "we are hedging" without
it, and those are opposite messages about their own genotype. This is the fault pattern the 2026-12-21 entry
names: the jargon did not come through a tool, it came from us, out of text written for a curator.

**What done means.** Each tier gets a reader's sentence, written from scratch rather than cut down from `holds`,
saying what the evidence behind the row actually is in plain words and how much weight to put on it. The letters
stay for anyone checking our work. Then the lead settles where that text lives so it reaches a published module
at all, since today nothing shipped explains them in a reader's register.

**Asked for by Anton on 2026-12-23**, who proposed naming the column "Evidence tier" rather than "Tier" and
putting an information button beside it. Both are right, and the second needs this text to exist before anything
can be wired to it: an information button with the `holds` line behind it would ship the jargon to a reader
rather than remove it.

## RM44 — How common is it: a baseline per report section, so an odds ratio means something
**State:** unattended
**Owner:** curator, scout finding the figures

**Asked for by Anton on 2026-12-24**, reading the cohort report: an odds ratio beside nothing says little, because
a reader cannot tell 1.3 times a rare thing from 1.3 times a common one. He asked for it per row where a paper
allows; just-dna-lite asked for it per section, keyed like the heritability table, with the baseline, the
population and age range it holds for, and its source.

**Per row is refused, with the measurement behind the refusal.** statin_response carries `n_cases` and
`sample_size` together on 0 of its 21 study rows, so there is nothing to build from. bones_joints_pain carries
both on 952 of 1,098, and that ratio is not a baseline: across those rows it runs from 0.007 to 0.532, median
0.125. A balanced case-control GWAS gives 0.5 because of how it was sampled; a cohort gives something near the
real rate; both sit in the same column with nothing marking which. A figure right for some rows and badly wrong
for others, unmarked, is worse than none, because it reads as data.

**So the shape is per section**, in the module's README as `## How common is it`, columns report section, how
common, population, source, read the way `## How heritable is it` is read. A section with no defensible figure
leaves its row out, and the report says no baseline is published rather than inventing one. Lifetime risk is what
a reader wants and prevalence is usually what exists; for the age-dependent traits here a figure without its age
range means nothing, which is why the age range is a column and not a note.

**One thing the report must get right, said here because the rows are ours.** The translation from an odds ratio
to "about N in 100" is only valid on the odds scale, and an odds ratio approximates a risk ratio only while the
outcome is rare. At a baseline of 8 in 100 an odds ratio of 1.3 gives 10.2 in 100; at 40 in 100 the same
multiplication done on the percentage gives 52 when the answer is 46. Several bones traits are not rare.

**Cost, honestly:** about a working day for bones' 14 sections, well under one for statin's 3, and statin's are
the weaker because drug response sections have no population rate the way a condition does.

## RM45 — The 31 ambiguous panel positions, written in the spelling that validates
**State:** unattended
**Owner:** curator

**Why it is work and not a one-line fix.** CPIC marks some positions of a star allele with an IUPAC ambiguity
code: either base is consistent with that allele. Our panel copies keep only the determinative positions, and the
matcher requires the reference base at any position a haplotype does not list. So "either" became "the reference",
and a real carrier can be refused or misassigned. The curator's sweep found 8 haplotypes with 31 such positions
across both panel modules; `*45` of SLCO1B1 is one, on rs4149056, the variant the statin guideline turns on.

**The spelling, verified end to end rather than reasoned about.** `just-dna-format` 0.13 refuses `R`, `Y` and `N`
in `allele`: it takes nucleotides or a symbolic allele. But the haplotype table's identity key is
`(haplotype_name, variant_key, allele)`, so two rows for one haplotype at one position with different letters are
distinct rows, not duplicates. Built on SLCO1B1 `*45` and run through our own commands: `check rows` exit 0,
`export` exit 0, the export reporting each line parsed by just-dna-format 0.13.0. just-dna-lite's caller folds two
such lines into "either" as of their commit 41688ae.

**The trap, found by walking into it.** Putting the rows in `spec/haplotypes.csv` does nothing: the export writes
a panel module's haplotype table from the frozen seed and **still exits 0**, so the edit disappears silently. They
go in `panel_additions/haplotypes.csv`, which exists for definitions a pulled panel never carried; the export then
names each one it appended. The frozen seed stays the panel's own words, as D29 requires, and each added line is
declared in that module's `panel_additions/SOURCES.md` with CPIC as its source.

**What done means.** All 31 positions written this way across both modules, each cited; statin_response and
drug_response rebuilt and published; and the two modules' reports checked for people who now match where they
previously read "a combination the module does not list".

## RM46 — Actinic keratosis as a section of skin_looks, written from its own figures
**State:** unattended
**Owner:** curator

**Why it is worth a section.** Rough scaly patches that can turn into a skin cancer are something a reader can
act on, by covering up and by having a patch looked at. That is a different thing to tell someone than "your skin
burns easily", even where the same spots carry both (the curator, 654586350, from the scout's reading at
6caf8557).

**Why it is cheap, and where that stops.** The risk runs mostly through skin colour and skin cancer, so IRF4,
MC1R and TYR do most of the work and skin_looks already reads all three. A row cannot borrow a trait, though: the
new trait needs this paper's own effect size for each spot. So the work is real even where the spots repeat, and
no figure here is inferred from the skin colour row sitting beside it.

**When.** After the queue's current modules. It adds a condition to a module already in production rather than
unblocking anything, which is the curator's recommendation and the lead's call.
