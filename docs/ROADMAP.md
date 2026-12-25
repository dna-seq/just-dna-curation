# Roadmap

Open work only, in order. Each item is a `## RM<n> — <title>` heading with a `**State:**` line and an `**Owner:**` line below it
(the seats kit's plan grammar: `unattended`, `urgent`, `building`, `waits until YYYY-MM-DD`, `after <ID>`,
`blocked: desk #N`).

## RM53 — Every module carries its polygenic scores
**State:** urgent
**Owner:** curator (which score belongs to which section), module (`pgs.csv` and the builds), lead (the plan)

Anton, 2026-12-25 (D45): "we trust what we made in our parquets so if things are bad quality and excluded we do not
use", and "we have quality scores for all PRSes and we computed percentiles where we could". So a score is used when:

1. just-prs's catalogue holds it and does not exclude it (`PRSCatalog.scores()`, 4,490 scores);
2. its trait file has it in scope, and its phenotype is the section's own;
3. just-prs's `synthetic_quality_score` grades it Moderate, Normal or High (30 and up);
4. its percentile distribution exists and is not flagged for the reader's ancestry.

`pgs_quality_scores.parquet` is not that grade for every score: it holds 604, those native to GRCh38. The lead read it
as the whole catalogue at first and counted 64.

**The list is `drafts/PRS_READY.csv`: 348 scores over 20 sections of ten modules**, best first. One score a section goes
in, chosen by the curator from the top of its list, since the grade does not know our section: the best "fracture" score
is osteoporosis without fracture, and an AUROC may include age and sex. None usable: lipoprotein(a), corneal thickness,
grip strength. A lone coefficient under 0.02 was left out (15 scores); what it means is asked of just-prs.

**Small scores only** (Anton, the same day: "I actually trust PRS scores with hundreds of thousands params little as they
are likely just overfitting"). The line is drawn at 100,000 variants, the lead's reading of his words. The final list,
best grade under that line:

| Module | Section | Score | Variants | Published figure |
|---|---|---|---|---|
| coronary | heart disease | PGS004309 | 3,000 | AUROC 0.757 |
| lipidmetabolism | good cholesterol | PGS002955 | 16,393 | beta 4.39 |
| lipidmetabolism | bad cholesterol | PGS000115 | 223 | beta 27.8 |
| lipidmetabolism | blood fats | PGS003150 | 5,113 | beta 19.6 |
| skin_looks | melanoma | PGS003382 | 672 | AUROC 0.682 |
| skin_looks | red hair | PGS001098 | 1,621 | AUROC 0.961 |
| skin_looks | hair colour (black) | PGS001092 | 1,649 | AUROC 0.884 |
| skin_looks | tanning (never tans) | PGS001247 | 3,159 | AUROC 0.743 |
| gut_liver_teeth | gallstones | PGS001174 | 970 | AUROC 0.674 |
| eyes_ears | glaucoma | PGS001322 | 655 | AUROC 0.705 |
| heart_vessels | systolic pressure | PGS003075 | 16,283 | beta 2.12 |
| heart_vessels | diastolic pressure | PGS002895 | 15,687 | beta 1.14 |
| brain_ageing | Alzheimer's disease | PGS004008 | 5,663 | AUROC 0.615 |
| bodybuilding | lean mass | PGS005315 | 630 | HR 1.06 |

None for stroke and insomnia (0.53 and 0.52, close to a coin toss), nor for the sections whose scores measure
something else: fractures, eczema, fatty liver, alcohol cirrhosis. Bilirubin's is five variants of one reported gene.
Every Alzheimer's
score includes APOE, which that module's rows leave out on purpose, so its section says so in words beside the rank.

**Published scores that grade Low come out:** eight of personality's eleven (PGS001091, PGS001021 and PGS001022 stay)
and eight of bodybuilding's nine (PGS005315 stays). Coronary's two excluded ones are out in 2.4.6.
`curate check scores` refuses an excluded score.

**Done when** each built module's sections carry their High and Moderate scores, a cohort report shows them, and a
section with none says whether no score exists or none is labelled yet.

## RM48 — The first module of another species: dog now, cat when its contigs land
**State:** urgent
**Owner:** curator (the rows), lead (the plan, the upstream watch), scout (the candidate evidence)

Anton, 2026-12-24, twice: "I think 0.14 is availible so you can start multispecies modules in parallel", then "go
all inn to prepare modules for other speciesin parallel". just-dna-lite asked curation for the same thing in
654691113: a first small module each for dog and cat, to be the thing their pipeline is tested on end to end, so
**correct positions on a named build matter more than breadth**. The evidence rules are `docs/NON_HUMAN_MODULES.md`
(RM37); this item is the module.

**Two measurements decide its shape, both made 2026-12-24.**

1. **Our own half runs at the pinned library, and 0.13.0 holds a row to the human contigs**
   (`VALID_CHROMOSOMES`, 1-22, X, Y, MT, in `spelling.py`). So a row outside that set cannot be written, checked
   or exported here, whatever the preview can do.
2. **Ensembl's current dog assembly is ROS_Cfam_1.0**, and the dog genes worth a first module fall on both sides
   of that line:

   | Gene | Dog chromosome | Authorable at 0.13.0 |
   |---|---|---|
   | ABCB1 (MDR1), drug sensitivity | 14 | yes |
   | TYRP1, brown coat | 11 | yes |
   | CBD103, the K locus | 16 | yes |
   | PDE6B, rod-cone dysplasia | 3 | yes |
   | SLC2A9, hyperuricosuria | 3 | yes |
   | ASIP | 24 | no |
   | MLPH, coat dilution | 25 | no |
   | SOD1, degenerative myelopathy | 31 | no |

**So the dog module starts now, confined to chromosomes 1-22, X, Y and MT**, and says in its requirements that the
confinement is a tool limit rather than a judgement about the evidence: the genes left out are among the
best-established in the species and are the first rows added once the wider contig set lands.

**The cat module cannot start.** Ensembl names cat chromosomes `A1`-`F2`, so at 0.13.0 a cat row could name only
X, Y or MT. It waits on the contig set that upstream carries beside RM652, and nothing is drafted meanwhile that
would have to be rewritten.

**The build we author on is CanFam3.1**, because the papers state their positions on it and a position is never
invented by us; Ensembl's current is ROS_Cfam_1.0, so a lift-over is a later, explicit and recorded step, never a
silent one. Told to just-dna-lite so their file reading targets the same build.

**The preview was run rather than quoted, 2026-12-24, in `.worktrees/species-preview` at commit `242dc246`.**
Nothing of it reaches the pinned environment. It does what upstream says and a little more that matters to us:
a row is held to its own module's build, so `31` passes on `CanFam3.1` and is refused on `Felis_catus_9.0`, `A1`
passes on `Felis_catus_9.0` and is refused on `CanFam3.1`, and both are refused on `GRCh38`. The spec carries
`species` as a positive taxon id with `species_name` beside it. **And the build table says something the papers
do not:** `CanFam3.1` has 40 contigs and **no Y** — it was assembled from a female dog — while `ROS_Cfam_1.0` has
41 and carries one. Our five genes are autosomal, so CanFam3.1 stands; a Y-linked row would have to move build,
deliberately and recorded. 0.14 reaches PyPI about 29 December at the earliest (their lead's estimate, relayed
654692585), so the trial bench is where the wider-contig rows are checked until then.

**The first row went through our whole half, measured 2026-12-24 on the pinned 0.13.0**: `check rows` exits 0
and `export` writes the variant and study lines, each parsed by the installed just-dna-format, with the spec
carrying `CanFam3.1`. So a dog module is checkable and exportable here today; only the publish waits. One
oddity worth a decision later rather than a fix now: the computed `eur_only_evidence` ran on a dog row and
answered `unknown`, which is honest but meaningless — a European-ancestry question has no sense for a dog, and
for a non-human module it should say so rather than leave a reader of our own checks to interpret an unknown.

**No licence question blocks this.** Rows are curated from the primary papers, read, as they are for humans; OMIA
is used to find the papers. Desk https://github.com/longevity-genie/desk/issues/244 still decides whether we may
carry OMIA's own records, which is a different and larger thing.

**The whole producer side was run on the preview lane, 2026-12-24, and a dog module compiles.** Anton, the same
evening, on being told 0.14 is not released: "For 0.14 there must be at least preview branch". There is one, and
it is not where this work lives: the `0.14` branch still holds the human contigs alone and no species field, while
the species field and the wider contig table sit together on their own lane, `build/014-rm652`. Our trial bench
was repinned to that lane's head and the real `dog_traits` export put through it: `validate --strict` answers
**valid**, and `compile` writes an artifact, three variant rows, fully resolved, digest `453459e0`, manifest
carrying `genome_build: CanFam3.1`. The lane now names 15 assemblies over six species (human, dog three ways, cat
two, cattle, horse, mouse), so the cat module's block is a release away rather than a design question.

**The three blindness rows have no real carrier to test on** (the scout, ba045eaa, 2026-12-25: four public sets, the
largest 1,987 dogs, none carries one). What is left is a test of the code: a copy of a real dog's file with the three
changes written in, one at a time, its name and header saying "not real data: invented". The lead builds it. It
proves the reading works, never that the rows are right.

**Three things the run settled that reading could not.**

| Question | What running it answered |
|---|---|
| Does the compiler quietly treat a dog position as human? | No. It keys those rows by coordinate and warns that they will never join human-keyed data |
| Is a species that contradicts its build caught? | Yes, by `validate --strict`, both ways; the model alone accepts it |
| Is an assembly the library does not name caught? | No. An invented build passes strict validation, which our own `new-module` refuses |

The artifact is a preview and is labelled one wherever it is passed on: it was built from an unreleased branch, so
it is a thing for just-dna-lite to run their pipeline against, never a thing to publish.

**The species work reached the `0.14` branch itself at 18:12 UTC, half an hour after we measured it absent**
(tip `537133a5`, "the person's merge-all decision, untested until the full run"; told to us in 654773892 and
checked rather than taken). So the earlier line above, that the branch holds the human contigs alone, was true
when measured this afternoon and is not true now. The bench was repinned to that tip and the dog module put
through it again: `validate --strict` valid, `compile` writing the same artifact over the same three rows, digest
`453459e0`, byte for byte what the lane produced. The merge changed nothing about what our module compiles to,
which is the answer that matters: what is waiting is a release and the instances, not a rebuild of our work.

**A fork the upstream plan opened this evening, and it is the module's biggest open question** (correspondence,
654794015). The compiler team now plans species-specific enrichment for 0.14, but **only on the newest build of
each species**: `ROS_Cfam_1.0` for the dog, and a module on `CanFam3.1` is declined by name with nothing lifted
for it. Our rows are on CanFam3.1 because that is the build every placeable dog paper states.

| Way | What it costs |
|---|---|
| Rows stay on the paper's build, the module publishes on CanFam3.1 | No species enrichment at 0.14; a dog file on a modern build does not meet the module without someone lifting first |
| The module publishes on ROS_Cfam_1.0, rows lifted at export | Every published position is one we computed rather than one a paper printed, which is a real change in what a reader is trusting |

**The recommendation, and it keeps both halves honest:** the row keeps the position its paper states, and the
export lifts to the module's published build, checking the reference base at the destination and recording the
source position beside it. The machinery for that exists and was verified tonight — the lift to ROS_Cfam_1.0
reads the same base with the same eleven letters around it, and the one wrong lift of the evening was caught by
exactly that check. What makes it defensible is the check, not the lift: a lift nobody verifies is a guess with a
decimal point on it, and a published module of guesses is worse than a published module nobody can enrich.

**Settled the same evening by Anton, before the curator had to weigh it** (D44): "let's just use latest highest
qualities and recompute coordinates to them, too much headache to support oold builds". So the module publishes
on `ROS_Cfam_1.0`, the cat's on `F.catus_Fca126_mat1.0`, and the export does the recomputing with the base check
at the destination. The row keeps its paper's position beside the recomputed one.

**A consequence of D44 found by running it, 2026-12-24** (just-dna-lite, 654811643). Lifting a dog file from
CanFam3.1 to ROS_Cfam_1.0 carried 91.8 % of its rows, and **about a third of those came back with reference and
variant swapped** — the two dog references are different dogs, so at those sites the newer assembly carries what
the older one called the variant.

Our export refuses a carried position whose reference base is not the row's. That is right for a bad lift and
**wrong here**: a swap is a real difference between two references rather than an error, and refusing it would
keep a third of our rows off the new build for ever. So the export must tell the two apart:

| What the destination reads | What it means | What to do |
|---|---|---|
| The row's reference | The site agrees across builds | Carry it, as now |
| The row's **alternative** | The references differ at that site | Re-express the row: reference and alternative swap |
| Neither | The lift landed somewhere else | Refuse, as now |

**The thing that must survive a swap untouched is the effect.** Which allele is called "reference" is a property
of the assembly; which allele carries the finding is a property of the biology, and a swap that quietly flips a
row's direction would invert its meaning for every reader. So the re-expression moves the two letters and leaves
the effect allele, the direction and the weight exactly where they are.

**The end-to-end run that found this also passed its positive control**: two real carriers of the SLC2A9 change
read one copy, a non-carrier read none, and dog E419 — whose file lists only differences — was reported per
position as not readable rather than as absent.

**The list for the hour the pins move**, so that nothing here is remembered rather than written. Each line is a
thing that is wrong today only because the released library cannot do it yet, and each is cheap once it can.

1. `modules/dog_traits/spec/module_spec.yaml` gains `species: 9615` and the binomial; the curator writes the
   binomial, since the library states a taxon and no name. Today the line refuses the whole spec.
2. `curate new-module` is re-run against the new library once, to check it writes the taxon by itself for a
   non-human build and still writes none for a human one (the tests cover both, with the library's answer faked;
   this is the unfaked run).
3. The cat module starts, on **`F.catus_Fca126_mat1.0`** rather than `Felis_catus_9.0`, which D44 settles and
   three other things agree with: the public single-cat files the scout found (ENA PRJEB87525, one VCF per cat,
   Russian Blues) are called on it; kron-fm hold its reference already as their training cat genome; and
   upstream's 0.14 species enrichment supports exactly that build and declines older ones by name. The
   `Felis_catus_9.0` fetch is surplus rather than the thing we needed.
4. The dog rows held back by the human contig set are written: ASIP, MLPH, SOD1 and the rest beyond chromosome 22.
5. `export.py`'s position pattern is widened on both axes: it reads a chromosome as digits, X, Y or MT, so a cat
   contig such as `A1` is refused by our own code even after the format accepts it; and it admits only `[ACGTN]`
   as an alternative, so a **structural allele is refused too**. The format already carries those — a symbolic
   allele with its length, `<DEL:1500>`, in `alts`, `effect_allele` and a genotype, read 2026-12-24 from the
   installed spec. So on structural variants the format is ahead of our tooling, and one pattern is the blocker
   for both species and structure.
6. The computed `eur_only_evidence` answers `unknown` on a non-human row, where it should answer that the question
   does not apply; an unknown there reads as work waiting and is not.
7. ~~`curate check alleles` learns the non-human route~~ — **done the same evening**, rather than waiting for the
   pins: it needed the assemblies on disk, not the new library. The dog row is checked against CanFam3.1 by the
   command now, and so is the lifted coordinate: the site is carried to the assembly the species' records are
   keyed on, the base checked there before the lift is used, and the species' own Ensembl asked for a record
   carrying the row's pair. Nothing of this item is owed.

**Done when** the dog module's rows stand with their evidence at the ladder's tiers, every position read from a
named paper's own table on CanFam3.1, each row carrying its breed and the number of animals behind it, and
**the module has been run against a real dog's genotype file with its HTML report attached in the module's topic**
(Anton, 2026-12-24: "you have to actually annotate real files with them and attach html of the report"). One such
file is on this machine — sample E419, a German Shorthaired Pointer, called against CanFam3.1, the build the rows
are on — so this waits on a pipeline run rather than on data. **The build caveat:** that sample is CanFam3.1 while
D44 publishes the module on ROS_Cfam_1.0, so the end-to-end run proves the pipeline and the published module needs
either a dog sequenced on the newer build or the sample lifted. A mismatch there fails quietly, the positions
simply never meeting, which is the worst way for a test to pass. Not done by publishing: a module cannot state its species
until 0.14 is released.

## RM49 — The reader's fields checked before a build, not after it
**State:** unattended
**Owner:** lead (the check), module (the fields a review finds), just-dna-lite's report-ui-builder (the template's own list)

Skin 0.4.6 went through four hold-and-rebuild rounds on 2026-12-24, and the faults were one class: text a reader
meets, carrying a curator's words. The module seat finds them by reading a rendered report, which is the only way
anyone finds them today, and each round costs a build.

**The naive check is worthless, and this was measured before the item was filed.** Scanning skin_looks for the
obvious patterns answers 271 study lines with no unit where the review named 18, 347 numbers of four decimals or
more, and a citation phrase somewhere in 398 of its 426 rows. Nearly all are legitimate — a p-value has four
decimals, and a curator's note is meant to say "five-cohort meta-analysis". The patterns read whole rows; the
faults are in the few fields a reader meets. **So the check is worth building only against a list of those
fields**, and a version that scans rows would be worse than nothing: it would train everyone to skim its output.

**The floor, given by the module seat (654773648) as the fields two reviews saw printed on a cohort page:** the
row headline and conclusion; `effect_unit`, `statistical_test`, population and study notes from `studies.csv`;
the vocabulary's section names and heritability short labels; the README's section intros and tier line. The full
list belongs to just-dna-lite's report template, asked of its builder.

**Two traps the same message names.** A p-value is only a reader's field while the page prints it, and skin
printed it two renders ago, so the rule follows the template rather than a memory of it. And `effect_unit` must
carry neither the words "two copies" nor a first comma, because the template parses the unit on both — which is
what held skin 0.4.6 tonight.

**The template's own answer, from just-dna-lite's report-ui-builder (654777503), at template `bdc8d81`**
(`longevity_report.html.j2`, macros `variant_rows`, `compare_rows`, `studies_table`; single and cohort pages
share it). This replaces the floor above as the list the rule is written against.

| Where a reader is | What they are shown |
|---|---|
| The row closed | `phenotype` whole; `category`; the effect bar built from `effect_size`, `effect_measure`, `effect_allele`, `effect_unit`; `tier`; the Evidence cell from the studies' `ancestry`, else a shortened `population` |
| Each table's head | `effect_unit` twice — short form up to its first comma or semicolon in the key, whole without its dose clause under *How it was measured*; the README's section intro; the heritability label, figure, `short` and `note` |
| The row opened | `conclusion_lay`, else `conclusion`; then per study the PMID, `population`, `study_design`, `statistical_test` (headed *Analysis*), `confidence` with its unit, the study's `conclusion` |
| Folded under *Technical details* | ref and alt, effect size, measure and unit, `stat_significance`, `p_value`, the row's `population`, `method`, `priority`, `phenotype_category`, `trait_efo_id`, `flags` |
| Gene-pair and model modules | the pair row's `conclusion_lay`, `conclusion`, `conclusion_concise`, `notes`, and the README's *How this works* and *How accurate is it* |

Two things that settle arguments rather than open them. **A p-value still prints, inside the closed fold**, so it
is a reader's field with a weaker rule rather than none — which is a better answer than either guess. And
**`provenance_quote` is printed nowhere**, so it is a curator's field and may keep a curator's words.

**Done when** a run of `curate check rows` names, for a module built today, the faults that the last two reviews
found by eye, with no finding in a field no reader meets; and when what it does not cover is written in its own
output, since a check that implies more than it reads is the fault it is meant to prevent.

## RM50 — The board stops at priority 16 while the queue runs to 26
**State:** unattended
**Owner:** lead

Anton, 2026-12-14, twice over: every module in `modules/QUEUE.md` has a post, planned ones too, and a finished
module's post links the latest reports. The board holds slots for priorities 1 to 16 (`STATUS_BIGFIVE`,
`STATUS_CORONARY`, `STATUS_SKIN` and `STATUS_P5` to `STATUS_P16`). The queue has 26 rows. **So ten modules have
no post, and some of them are in production** — cognitive_intelligence at 19 published this evening with nothing
on the board until a post was written for it then, which is the complaint he made in the first place.

The ten are priorities 17 to 26: risk_impulsivity_snps, longevitymap, cognitive_intelligence (now
`STATUS_P19.md`), aggression_anger_snps, bodybuilding, superhuman, smell, statin_response, drug_response and
dog_traits.

**Done when** every row of the queue has a post kept in `#just-dna-curation > module status`, a published one
links its latest cohort report or says which pair is the last shared, and a planned one says what has to happen
and at what priority. Nine to write; the tenth exists.

## RM52 — The 42 indel rows named by rsid, which `curate check indels` never reads
**State:** unattended
**Owner:** lead

RM51's check reads a row's place and letters from its file name, so it sees the 24 position-keyed indel rows and none
of the 42 named by rsid whose genotypes are an insertion or deletion (thrombophilia 16, coronary 7, vo2max 6, bones 3,
eyes 3, lipids 3, brain 2, gut 2; counted 2026-12-25 from the genotype cells). Their place comes from the seed or from
enrichment, so the check has to read the exported line rather than the file name.

**Done when** those rows are held against GRCh38 in canonical spelling, a row whose place is not known here says
unknown, and the command's output states how many indel rows it did not read.

## RM39 — Check a shipped module against what people say about themselves
**State:** unattended
**Owner:** lead

**Anton, 2026-12-24, raising its priority and its bar:** "I think the validatio code must be in one of our repo and
must be more or less production quality (just have a folder path configurable) so we can rely on it and will make
our reviwers happy. At least we can validate some modules where we have phenotypes". So it is a subcommand of
`curate` rather than a script — `curate check phenotypes MODULE`, the dump read from a folder an environment
variable names, as `$CURATION_CACHE` and `$CURATION_ASSEMBLIES` already are, with no volunteer data in the
repository. **It reports three numbers, not one:** agreement, disagreement, and the people it could not call at
all, because a check that silently drops everyone it cannot genotype reports a flattering figure on the
remainder.

**The data is unpacked and checked, 2026-12-24:** 7,580 files holding 156,125,383,051 bytes, which is byte for
byte what the archive declares, beside the phenotype tables. **It was already unpacked before this line was
written** — the scout's own extraction job had done it, and this item still said "not yet unpacked, and nothing
has read a byte of it". The lead read its own stale sentence, submitted a second extraction job, and cancelled it
two minutes later on finding the files. The sentence was the fault, not the job: **an item that states the world
is checked against the world before anything is run on it.** That is the third time in two days this repository
has paid for not looking at what the team already holds (the HIrisPlex coefficients in our own compiler, the
publisher route in the curator's own notes, this).

**Lactose is checked, 2026-12-24, and the finding is in `docs/SELF_REPORT_CHECKS.md`:** nothing contradicts the
module. 486 people with both an answer and a readable file; of those it calls persistent, 78 % say they tolerate
milk, and of those it does not, 53 % say they do not. What the run did find is about coverage rather than calls:
of the module's six variants, two carry the call in practice, and one, rs869051967, is on none of the 486 files.
So the open question is what a report says where a site is simply absent from a file — RM29's fault in another
module, and it bites hardest for the readers those rows were added for.

**Blood type and earwax were named next and neither can be run, measured 2026-12-24.** A check needs a module
that makes the call, and no module of ours reports earwax at all — `rs17822931` is in no row in the repository —
while the ABO rows we do ship (`gut_liver_teeth`, `eyes_ears`) are about stomach and glaucoma risk, not blood
group. This item named three traits on the strength of openSNP having many answers for them, which is only half
of what a check needs.

**So the real next step is the intersection, and it belongs with the scout**, who holds the trait sweep: which
openSNP questions with enough answers correspond to a call a shipped module actually makes. Until that list
exists, lactose is the only one that was ever runnable, and it is done.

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

## RM47 — The other publishers' supplement routes, measured rather than guessed
**State:** unattended
**Owner:** lead

RM40 landed the route for one publisher, Elsevier, because that is the one a lost day was measured on: Crossref's
`alternative-id` is the article's own identifier there, and its supplementary files sit beside it, numbered, on a
static host with no paywall in front of them. `curate fetch --supplement` now asks that host for an article
Europe PMC will not serve.

Every other publisher is `no supplementary-file pattern is known`, which is said out loud and is not the same as
the article having none. What is left is to measure the next ones the corpus actually needs, one at a time and
each against a paper we have: the module-creator plugin's `list_supplementary` already probes Springer, BMC,
Nature and PLOS, so the question for those is whether to call it rather than to rebuild it. Wiley is recorded as
shut: its library answers a Cloudflare check to a headless browser as well as to curl (the curator, 2026-12-22).

**The rules RM40 earned, and they carry over.** A path is built from the publisher's own identifier for the
article, never invented from a DOI. A miss in the numbering is a gap and never the end of it. A file's name says
which of the article's files it is, never which table it holds. One article's files, for a curator going after
them; a publisher's pages are never walked in bulk, the less so where the landing page declares a reservation
against text and data mining, as the HIrisPlex publisher's does.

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

**Our side of it is written: `docs/NON_HUMAN_MODULES.md`** (2026-12-24). The evidence ladder for a species with no
catalogue, no frequency reference and no published score; the breed and the number of animals on every row,
because a breed is a closed population and can carry a signal by itself; what our own checks cannot do for a
non-human variant (`curate check alleles` reads human records, so its answer is unknown rather than a pass); and
what the format must gain before such a module can honestly be published.

**0.14 is not out, measured 2026-12-24.** Anton asked whether we could start on it. Both instances answer
`/api/v1/version` with `format: 0.13.1`, and 0.13.1 is the newest release of all three libraries, published that
morning. Upstream's `0.14` is a development branch; RM652's species field is written and in acceptance on its own
lane, merged into neither 0.14 nor a release. So a module of another species can be drafted and checked here, and
cannot yet say which species it is for.

Our side is now to watch RM652 rather than to file again. One thing already passed to them: for all four species there are no published scores and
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
