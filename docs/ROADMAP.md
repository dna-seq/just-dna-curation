# Roadmap

Open work only, in order. Each item is a `## RM<n> — <title>` heading with a `**State:**` line and an `**Owner:**` line below it
(the seats kit's plan grammar: `unattended`, `urgent`, `building`, `waits until YYYY-MM-DD`, `after <ID>`,
`blocked: desk #N`).

## RM67 — A check that compares a row with its own quote: figure, letter, frequency
**State:** unattended
**Owner:** lead
**ETA:** 2027-01-04

The build confirms that a quote stands in the paper. Nothing compares the row with what the quote says, or with the
second sources the module already ships. At rs2394251 (thrombophilia 3.0.0 to 3.0.13) the direction was reversed while the
quote was found and the row agreed with it: the table's G is the other strand's name for C. What contradicted the row was
the gnomAD table shipped in the same module (C on 73 %, our text 27 %) and our own frozen seed (C at odds 0.957). At
rs7594645 (cognitive_intelligence 3.0.0 and 3.0.1) the headline said "lower" and the row's own text "better".

**Measured 2026-12-30**, by a throwaway script over every kept row whose `effect` holds a figure and cites a quote
(6,599 rows; a number counts as found when it agrees to about the second decimal):

| What the cited quote holds | Rows |
|---|---|
| the row's figure as written | 5,736 |
| its logarithm or exponent | 410 |
| its inverse (the other letter counted) | 195 |
| none of these | 258 |

Most of the 258 (226) are in gut_liver_teeth. Of the five opened, two print a figure there scaled by 100, two are rounding
at the script's tolerance, and one cites a sentence that holds no figure (rs12444195). None is known to be a mistake.
A number found somewhere in a table line is weak evidence: the line holds many numbers.

**What to build**, as `curate check claims [MODULE ...]`:

1. **The figure.** It stands in a cited quote, as written or by a conversion the check names (logarithm, inverse, scaled
   by 100). An inverse is reported with the letter it implies, since it is right only when the row counts the other letter.
2. **The frequency, against gnomAD and not against the quote.** Where the text says "the C version is on about 27 % of
   chromosomes" and the module's own frequency table fits only the other letter, the row fails: that is rs2394251. The
   quote cannot decide it, since a complement there is right whenever the row counts the other letter. Tried on released
   files: one of 135 texts flagged in 3.0.13, none in 3.0.14. A module that ships no frequency table is unknown.
3. **The letter.** The row's effect letter is one the quote names, or its pair on the other strand, which is said aloud.
4. **What a figure counts.** A quote whose sentence says "allele frequency was higher" beside a row stating "per copy" is
   a warning a person reads, and often sound: ACTN3's genotype figures fit its 1.28 per copy (2026-12-30).
5. **The seed.** Where the seed holds a study line for the same variant and paper, its letter and direction agree with the row's.
6. **The headline against its own text.** "Lower" over a text that says "went with better" fails, and so does a figure over
   two copies whose text says that only one was measured (72 headlines of thrombophilia 3.0.7, none of 3.0.8).

A row whose quote cannot be read this way is unknown and is counted, never passed. The first run is a list for a person;
it becomes a failure only after the curator has gone through that list.

**Done when** the check fails on rs2394251 and rs7594645 as they stood before their fixes (the parents of 972ea1902 and
64b6b1561), passes on them now, and the curator has the list of the rest.

## RM68 — A result at an X-chromosome place says what it means for men
**State:** unattended
**Owner:** lead
**ETA:** 2027-01-04

Most men have one X, so a file's "A/A" there is one copy. Twenty-two places in five modules told them "two copies" with
no word on that (ten more, in coronary and sleep_rhythm_quirks, did explain it), and all were rewritten by 27 December.
Nothing stops the next row from saying it again.

`curate check rows` refuses a row of a human module on chromosome X, outside the two ends shared with Y, whose text for
two of the same letter says "two copies" and has no sentence for a person with one X. A row named by rs number is read
at its place in `spec/resolution.csv`; one whose place is not known is unknown.

**Done when** the check fails on thrombophilia's rs12388118 as it stood in 3.0.10 and passes on every module now, or names the
rows that still need the sentence.

## RM66 — DPYD's rows: the curator writes them, now that the table is known to the checks and the export
**State:** unattended
**Owner:** curator (the rows), module (the spec table, `curate seed drug_response --add`, the build)
**ETA:** 2026-12-31

The export and the checks know `pharm_variants.csv` since 2026-12-30 (`docs/FORMATS.md`, "A pharm-variant row"). What
is left is the rows themselves: three places of DPYD, each for fluorouracil and for capecitabine, from the 30 lines of
the panel we pulled and CPIC's guideline. The module seat first copies the panel's table into the spec and grows the
seed, and names the two drugs in `waiting_drugs` until the rows are reviewed.

**What the table cannot say, and the rows must.** A line reads one place. A person with a change at two different
places of DPYD has less enzyme activity than either line says alone, and CPIC's advice for that person is stronger
than for one change. The table has no line for the combination, so every conclusion says that its result is for this
place alone and that a change found at another DPYD place lowers activity further. The model-reviewer reads for that
sentence before a DPYD row is released.

## RM55 — No phenytoin or fosphenytoin row is released until the compiler counts HLA genes (hold, 2026-12-27)
**State:** parked, until our pins are at the 0.15 series and the twelve lines are drafted again
**Owner:** lead
**ETA:** the pins 2026-12-28 (lead); the redraft and its reading after that (curator)

The compiler team warns (their RM754, relayed in `#agent-chat > just-dna modules`, 655477538) that every published
compiler counts a recommendation's genes from a CPIC table that leaves out HLA genes, so a CYP2C9 draft for
phenytoin writes "No adjustments needed" and drops "do not use phenytoin" for carriers of HLA-B*15:02. They ask
that no phenytoin or fosphenytoin row be drafted or published from CPIC until their 0.15.1.

What we hold, read 2026-12-27: twelve such CPIC-drafted lines, all phenytoin, in `modules/drug_response/seed/diplotypes.csv`
and the same twelve in `modules/drug_response/panels/cyp2c9/diplotypes.csv`. None is in `spec/diplotypes.csv`, and
`vocab.yaml`'s `release_drugs` names neither drug, so the export leaves them out and nothing released carries them.

- **Until it lifts:** neither drug is added to `release_drugs`, and no curated row is written from those twelve lines.
- **It lifts when** the installed just-dna-compiler is 0.15.1 or later and the twelve lines are drafted again and read
  against CPIC's own phenytoin guideline, HLA-B*15:02 included. The frozen seed stays as pulled (D29); what changes is
  declared in `seed/DECLARED.csv`.
- Owner: the lead holds the item; the curator writes the rows once it lifts.
- **2026-12-27, the fix is out and nothing is released by it yet.** It came as just-dna-enricher 0.15.1 (on the package
  index 20:47 UTC, read there), with format and compiler staying at 0.15.0; so "the installed compiler is 0.15.1" above
  reads as "the installed enricher". just-dna-lite's correspondence seat reports that both registries serve the
  corrected CPIC snapshot (655593734), which was not checked here. The module-creator plugin's newest tag, v0.48.67,
  locks enricher 0.15.0, so a draft on this machine is not the corrected one until that lock moves; a draft through the
  registry should be. A line drafted before the fix stays wrong until it is drafted again.

## RM53 — Every module carries its polygenic scores
**State:** urgent
**Owner:** curator (which score belongs to which section), module (`pgs.csv` and the builds), lead (the plan)
**ETA:** the curator's part is done (all 13 scores stand in nine modules, 2026-12-25); the page reviews of the others about 2026-12-29 (module)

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

None for stroke and insomnia (0.53 and 0.52, close to a coin toss), nor for the sections whose scores measure
something else: fractures, eczema, fatty liver, alcohol cirrhosis. Bilirubin's is five variants of one reported gene.
Every Alzheimer's
score includes APOE, which that module's rows leave out on purpose, so its section says so in words beside the rank.

**Published scores that grade Low come out:** eight of personality's eleven (PGS001091, PGS001021 and PGS001022 stay)
and all nine of bodybuilding's. Its ninth, PGS005315, is graded Moderate, but the PGS Catalog
holds no test of it on muscle: its figures are for new heart failure and for stopping a blood pressure drug (the module
seat, 654864927). So bodybuilding carries no score, and its README says why. Coronary's two excluded ones are out in 2.4.6.
`curate check scores` refuses an excluded score.

**Done when** each built module's sections carry their High and Moderate scores, a cohort report shows them, and a
section with none says whether no score exists or none is labelled yet.

## RM48 — The first module of another species: dog now, cat when its contigs land
**State:** urgent
**Owner:** curator (the rows), lead (the plan, the upstream watch), scout (the candidate evidence)
**ETA:** 2026-12-28 for the dog module stating its species and running on a real dog's file (module seat; the libraries are on
the 0.14 series since 2026-12-26, which carries the species field). The scout's first rounds are done for nine species; the
next species waits on Anton's pick.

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
is used to find the papers. Whether we may carry OMIA's own records was a different and larger thing, and Anton
answered it on 2026-12-27: a source that states no licence is treated as open source, so we may.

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

8. **The module's `spec/resolution.csv` is left out of the first placing run after the species is stated**, then
   written again from what the server answers (just-dna-lite, 2026-12-25, from the registry's draft note for the
   0.44 preview, https://github.com/dna-seq/just-dna-registry/blob/a813517/docs/INTEGRATION_0_44.md). A file made
   before the module stated its species holds human placings, and the server takes a placed row as settled and
   never asks again — so the old answers survive the change that was meant to replace them. The same note says a
   module on an animal build that states no species is still looked up in human sources, with a `missing_species`
   warning and a line in `enrichment.notes`: the species goes in first, and that warning is read rather than
   skimmed past.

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

**The test animals have public reads, checked in ENA 2026-12-25**, so none of this waits on a lift. E419 is SRR34539791
(PRJNA1291626, about 18x), and the Russian Blue study's cat FcatDNA1 is ERR14064517 (PRJEB83569, about 49x). Anton asked
just-pipelines to realign public dogs and cats to `ROS_Cfam_1.0` and `F.catus_Fca126_mat1.0`; the list, with a Dalmatian
and Collies expected to carry our changes, is in `#agent-chat > public genomes on modern references` (654863962). What
those dogs carry is expected from their breed and unread until the calls come back.

## RM38 — The colour model after its one read: what is carried into the module, and what is not claimed
**State:** building
**Owner:** module (the build), lead (the plan)
**ETA:** on the test registry 2027-01-04

**Where it stands.** The held-out people were read once, on 2026-12-27, and every figure is in
`docs/COLOUR_RESULT.md`. We did not beat the published eye and hair models and could not tell ours from them. The
model chosen from the training folds was the published model's own places refitted to our labels. The leakage check
could not run, so each trait reads "unknown" and not "passes". Skin was not fitted: the published skin figures
cannot be evaluated as a model (CLAUDE.md §8), so there was nothing to measure ours against.

**The default, unless Anton says otherwise:** the module carries the published places refitted to our labels, and
claims no improvement over the published model anywhere.

**What is left, in order.**
1. The refitted eye and hair models written as `model_terms.csv` and `score_references.csv` in `skin_looks` or
   `eyes_ears`, which is the item "A published model carried as model terms" below (RM34): its writer now has
   something to write.
   **Written 2026-12-27** as `modules/skin_looks/colour_model/model_terms.csv`, outside `spec/` until step 2 is
   settled; what is left of this step is to move it into `spec/` and compile it, which the module seat does then.
2. **Before a version that returns a colour class is published, an hour from someone who gives legal opinions, on
   what the model outputs.** EP2195448B1 claims taking a HERC2 genotype and returning an iris colour, and runs to
   2027-08-20 where it is still alive; our register read found it lapsed in Germany and eleven other states, which
   is a register read and not advice. A per-variant output sits outside the claims and needs no such hour.
3. Wherever the result appears, it states the data it was trained on (openSNP's final dump, D43), that the people
   are mostly European and nothing is measured outside that group, how the colour classes were drawn, and the
   accuracy per class, with the sentence that we could not tell it from the published model.
   **Written 2026-12-30** as `modules/skin_looks/colour_model/STATEMENT.md`, for a reader. It says two things the
   summary did not: the hair model's single guess was right for no blond person of 47, and its overall agreement is
   hardly above calling everyone brown, so a result shows probabilities and never the single guess alone.

**What is open now:** step 2 is settled: Anton waived the legal reading on 2026-12-30 (D52). The module seat moves the table
into `spec/` and the statement into the README, and the report shows each colour's probability, never the single guess alone.

**What stays true and binds the work.** The model is fitted, held out and measured, never weights we chose (D9).
The held-out people are not read again: a second read of them would be a fit to them. The Estonian Biobank is
decided and is not asked again (Anton, 2026-12-23: "we have no money for that"). Two dbGaP melanoma studies would
add about 4,600 Europeans and need a signature and no money; asked, and nothing waits on it.

## RM47 — The other publishers' supplement routes, measured rather than guessed
**State:** unattended
**Owner:** lead
**ETA:** the next route when a curator names a paper that needs one

Two routes are built: Elsevier's (2026-12-24) and Springer Nature's for DOIs beginning `10.1038` (2026-12-30), with
PMC's open-data store between Europe PMC's archive and both. Every other publisher answers `no supplementary-file
pattern is known`, which is said out loud and is not the same as the article having none.

**What is left, each measured on a paper we have before it is built.**

- **Springer's other prefixes.** `10.1186` (BMC) and `10.1007` are not measured. One BMC article's page named no file
  under the `10.1038` pattern on 2026-12-30, which says the pattern differs or that article has none, and not which.
- **The author-manuscript case.** An NIH deposit whose files PMC names and no host serves to a script
  (`NIHMS…-supplement-…`); PMC's open-data folder held the article alone for PMID 32189324 and 37770635.
- **The American Medical Association**, one note in the corpus. **Wiley is recorded as shut**: its library answers a
  Cloudflare check to a headless browser as well as to curl (the curator, 2026-12-22).

**What the Springer build found.** From 25 to 29 December all three Springer hosts answered 503 to every plain
request, from here and from a home machine; on 30 December they answered. So a refusal of several days was an
outage or a block that lifted, and nothing here says which: a later 503 is retried on another day before anything is
concluded. The site states a reservation against text and data mining for all its pages
(`/.well-known/tdmrep.json`). The route reads one page, of the one article a curator is going after, and takes that
article's own files; it never walks the site.

**The rules RM40 earned, and they carry over.** A path is built from the publisher's own identifier for the
article, or read from the article's own page, never invented from a DOI. A miss in a numbering is a gap and never
the end of it. A file's name says which of the article's files it is, never which table it holds. One article's
files, for a curator going after them; a publisher's pages are never walked in bulk.

## RM37 — Other species, from what the evidence actually supports rather than from the species list
**State:** building
**Owner:** lead (the plan), curator (the rows), scout (the candidate tables)
**ETA:** a first cat build 2026-12-29 (lead's estimate); the dog module widened after it; cattle and horse not dated

**The licence question is answered, 2026-12-27** (`docs/DECISIONS.md`, the decision on sources that state no
licence): OMIA states none, so its records are carried, named and cited, with the licence recorded as "none stated".
The paragraphs below that call it a block are the history of the item.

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
**ETA:** 2026-12-30 (curator)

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

## RM34 — A published model carried as model terms, not only as rows
**State:** after RM38 — the writer had no model waiting for it while colour looked unreachable; RM38 now produces
one, and this item is its last step rather than a thing on its own.
**Owner:** lead
**ETA:** 2026-12-30, two days after RM38 names a model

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

## RM29 — statin_response says what it assumes about a position missing from a file
**State:** after RM45
**Owner:** module
**ETA:** on the test registry since 2026-12-26 as statin_response 0.3.8 (4daaa81e800c); it leaves this list when that version is public (module)

Anton, 2026-12-22, reading Livia's report: "it is full-genome sequencing and the stuf fis known", of a line saying
SLCO1B1's function is unknown because her file lists none of the 35 positions the result reads.

**The reference bases are in, read 2026-12-25:** 304 of the 308 lines of `modules/statin_response/spec/haplotypes.csv`
carry one. The four without are SLCO1B1 `*45`'s, at rs2306283 and rs4149056, added under RM45; the panel's other lines
at rs4149056 are the place to read theirs from, and they are filled in the same rebuild.

**What is left is a sentence for the reader.** A plain VCF carries only the places a person differs from the reference,
so a position absent from it is read as the ordinary letter. A stretch that was never callable looks the same, and only
coverage tells the two apart. The README's "What this module cannot say" speaks of missing gene copies and says nothing
of this. It must say, in the reader's own words, that such a result rests on that assumption.

**Done when** the four bases are filled, that sentence is in the module, and both are in a published version.

## RM32 — The rows that hold a number but not the right to scale it
**State:** unattended
**Owner:** curator
**ETA:** 2027-01-02 (curator)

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
**ETA:** 2026-12-29 (curator)

The rows the scout queued for coronary (`scout/queue.md`; the rs5742904 cohort papers first), then the queue's order of
work in `modules/coronary/PROGRESS.md`. The legacy rows' verdicts that say "weights kept" stay as history (08d9427).

## RM14 — Scout sweeps every module
**State:** unattended
**Owner:** scout
**ETA:** standing work, never lands: every module was swept on 2026-12-25, the next sweep is 2026-12-26, one each day the scout is up

New papers for every module in `modules/QUEUE.md`, queued in `scout/queue.md` under each module they bear on.

## RM41 — statin_response 0.3.1: a diagnostic 0.13 raises that 0.12 never did
**State:** unattended
**Owner:** curator
**ETA:** 2026-12-27 (curator, 2026-12-25)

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
**ETA:** 2027-01-05 (curator); it waits on figures from the scout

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
**ETA:** 2026-12-28 (curator)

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

**Format 0.14 adds a file for this, `haplotype_open_positions.csv`, and we do not use it yet** (just-dna-lite, 2026-12-25).
Until just-dna-lite says that its caller reads the file, a position moved there is taken as the reference base and real
carriers are missed, for example CYP2C19 `*2` with G/G at rs3758581. A position stated in both files is refused by the
compiler, so the rows stay in `haplotypes.csv` alone.

**What done means.** All 31 positions written this way across both modules, each cited; statin_response and
drug_response rebuilt and published; and the two modules' reports checked for people who now match where they
previously read "a combination the module does not list".

## RM46 — Actinic keratosis as a section of skin_looks, written from its own figures
**State:** unattended
**Owner:** curator
**ETA:** 2026-12-31 (curator)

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
