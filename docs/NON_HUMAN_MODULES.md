# Modules for other species: what the evidence supports, and what it cannot

RM37's unblocked half. A module for a dog, a cow, a cat or a horse is **not a human module with the species
swapped**, and this file exists so that is settled before the first row rather than argued after it. It holds the
evidence ladder those species' literature can actually carry, what every row of such a module must say, what our
own checks cannot do for a non-human variant, and what the format still has to gain. Nothing here is a plan to
curate: the curation half waits on the licence question (https://github.com/longevity-genie/desk/issues/244).

## Why the human ladder cannot be reused

Our tiers rest on three things, and for dog, cattle, cat and horse **none of the three exists** (surveyed
2026-12-23, RM37):

| What a human tier rests on | For these four species |
|---|---|
| a GWAS catalogue, so replication can be looked up | none; replication is read paper by paper |
| a frequency reference such as gnomAD | none; no allele frequency to put a finding in context |
| published polygenic scores | none; a score tab would be empty |

And one thing is present that human curation rarely meets: most of this literature is **monogenic within one
breed**, mapped in tens of animals rather than thousands, by linkage or homozygosity mapping with functional
follow-up. So the human ladder's rungs — genome-wide significance in an anchor study, confirmation in a second
publication drawn from a different cohort — name events that mostly do not happen here, and a ladder built on
them would put nearly every real finding at the bottom.

## The ladder for a species with no catalogue

The question each rung answers is not "how significant", but **how much of the animal's own trait this variant
is shown to explain, and in which animals**.

| Tier | Holds when |
|---|---|
| F | the variant's effect is shown in function (protein, expression, a model) **and** it segregates with the trait in the animals reported |
| S | it segregates with the trait in the mapped animals, with genotype counts given, **and** holds in a second, independently sampled set: another breed, another cohort, another group |
| A | one mapping study, genotype counts given, no independent set |
| B | association only, or no genotype counts, or a comparison across breeds where breed itself could carry the signal |
| D | contradicted: a later study finds it in unaffected animals at an appreciable rate, or absent in affected ones |

Rules that go with it:

- **No borrowed threshold.** `5e-8` belongs to a million-test human scan. A study's own statistic is recorded as
  the study prints it, and a row never carries a significance label the paper did not state.
- **The number of animals is on every row.** Twelve dogs is an ordinary study here, and a reader who is not told
  that reads a breed anecdote as a population finding.
- **The breed is on every row and in the reader's text.** "In Labrador Retrievers" is the non-human counterpart of
  ancestry, and it is stronger: a variant can track a breed rather than a trait, because a breed is a closed
  population. A result in one breed is not a result in the species, and the row says which it is.
- **No frequency word without a counted cohort.** With no gnomAD of any kind, "rare" and "common" are claims we
  cannot support; a row gives a count in a named group or says nothing.
- **No score, and no empty tab.** These modules carry no polygenic score, and a consumer should find the score and
  frequency tables **absent** rather than empty (passed upstream, RM37).
- **The index is not the source.** A record in a species database points to the paper; the row cites the paper,
  read. Whether we may carry such a database's own records at all is the open licence question.
- **The position may come from a different paper than the evidence, and the row says which.** Measured on the
  first five dog genes (2026-12-24): almost no primary paper in this literature states a genomic position on a
  build we can name — they print a codon or a cDNA position, and one states an assembly two generations old. So a
  position may be taken from a later paper that names its build on the line it is read from, while the evidence
  stays with the paper that did the work. The row names both, separately, because they are two different claims:
  what the variant does, and where it is. They must agree on the allele; where they print different bases, the
  gene's strand is checked and the row records which base is genomic and which is coding, since a coding `G>A` on
  a minus-strand gene is a genomic `C>T` and the disagreement is then only apparent.
- **Dose is read from genotypes, never from a word.** Where one paper calls a variant dominant and another reports
  that only animals with two copies were affected, the row carries what each actually counted, and the reader is
  told what their own genotype has been seen to do. A word in an abstract does not settle it.

## What our own checks can and cannot do for a non-human variant

Measured against the commands as they stand:

- `curate check alleles` reads Ensembl's **human** record and 1000 Genomes European frequencies. For a dog variant
  it has nothing to read, so its answer is **unknown**, never a pass. Until it learns a species route, a non-human
  module's alleles are checked by hand against the paper and the assembly, and the row says so.
- `curate check rows`, `check quotes`, `export` and the corpus are species-neutral: they read our own files.
- Allele identity (GA4GH VRS) is GRCh38-only upstream, so rows are keyed by coordinate on a named assembly, and
  the compile says so rather than guessing (measured upstream 2026-12-23).

- **A human-shaped field a non-human cohort cannot fill stays empty, and nobody fills it to make a warning go
  away.** Measured 2026-12-24, compiling the first dog module on the preview lane: the compile warns that a study
  row states a population without an ancestry code, and asks for the 1000 Genomes superpopulation codes. Those
  codes describe human populations; a cohort of 247 Dalmatians has none, and writing `EUR` because the dogs were
  European would be inventing an answer to quieten a check. The warning itself allows this — "a cohort no
  superpopulation covers stays uncoded by design and needs no edit" — so the breed goes in the population text,
  the ancestry cell stays empty, and the warning is expected output rather than work waiting.
- **The species is stated the hour the toolchain allows it, and not before.** Measured 2026-12-24: the released
  library's module spec forbids a key it does not declare, so a `species: 9615` line does not sit harmlessly in a
  dog spec, it refuses the whole spec and takes every check and export of that module with it. On the preview lane
  the same line is asked for by name. So `curate new-module` writes the taxon only where the installed library
  both states that assembly's taxon and declares the field, and a module scaffolded today carries none; adding it
  is part of moving the pins, listed with them.

- **A position is checked against the assembly, and a lifted position is checked again at its destination.**
  Measured 2026-12-24 on the SLC2A9 row, with both builds on this machine: CanFam3.1 chromosome 3 at 69,456,869
  reads `G`, which the row claims, and the same site lifted to ROS_Cfam_1.0 at 70,212,531 reads `G` with the same
  eleven bases around it. **A lift never says it went to the wrong place.** The first attempt that evening used
  the chain whose nickname is `canFam6`, taken for the current dog build; UCSC names that assembly
  `Dog10K_Boxer_Tasha`. It returned one mapping on the same strand and no warning, in a different genome, and only
  reading the base at the destination showed it: `C`, in unrelated sequence. So the destination build is named by
  its accession rather than its nickname (`canFam3ToGCF_014441545.1`, not `canFam3ToCanFam6`), and a lifted
  position with no base check is not a position.
- **A row keeps the position its paper states.** The lifted coordinate is derived: recomputable, re-verifiable,
  and never the thing the evidence is attached to. Moving a row onto a newer build would turn a transcription we
  checked into one we did not, and would do it silently.

- **The enrichment step refuses human sources for a module that states its species, and that refusal is woven
  from the species line.** Measured 2026-12-24 on 0.14's merged branch, with `species: 9615` in the spec:
  "Resolver declined human links. enrich cannot use Ensembl, ClinVar, gnomAD, dbSNP, PGS Catalog, CIViC, PubMind,
  GRCh38 reference sequence and IPD-IMGT/HLA for stated species 9615." Every one of those describes people, and
  before this a dog position would have been looked up in them as a person's, answering with a human identifier
  or a human disease label on a dog row. **So a non-human module is not enriched until it can state its species**:
  on the pinned library the key is refused, the enricher cannot know, and the protection is absent exactly when
  the module looks ready. Nothing is lost by waiting, since those sources hold nothing about a dog.
- **Read what a refusal prints, not the flag beside it.** The same run reports `fully_resolved: True` with
  `rows: 0` and `sources: []`. True in its context and a trap out of it: anything downstream reading the flag
  alone calls an empty answer a success.

- **A dog variant has an identity, and we were wrong to treat the species as having no records at all.** Ensembl
  keeps a dog variation database fed by five sources: EVA, the dbSNP archive, DGVa and OMIA. EVA is where NCBI
  moved non-human variation when dbSNP became human-only, so "dbSNP has no dog" is true and "there is no record
  for a dog variant" is not. Measured 2026-12-24 on the SLC2A9 row: lifted to ROS_Cfam_1.0 and asked of Ensembl's
  dog data, its site returns `rs1152388406`, alleles G and T, from EVA, consequence `missense_variant` — matching
  the row's alleles and the paper's reading of the change. **What this does not give** is a frequency in a breed
  or a catalogue of trait associations: identity only. The ladder's counting rule is untouched, and no frequency
  word goes in a row without a counted cohort from a paper.

## What the format still has to gain, in our terms

1. **A module must be able to say which species it is for**, or a dog module cannot be kept off a human genome and
   a human module cannot be kept off a dog's — which is the whole point of the ask. Upstream has this as RM652, an
   optional NCBI taxon id with the binomial beside it, decided for their 0.14; the field is written and in
   acceptance on its own lane, not yet merged and not yet released (read 2026-12-24).
2. **The contigs of the species' own assembly.** A dog has 38 autosomes and a cat's are named `A1`, `B2` and so
   on; today a row is held to the human set, so most of a dog module's rows could not be written at all. Upstream
   carries this beside RM652, for the same release.
3. **Absent rather than empty** for the tables these species have no data for.

Until 1 and 2 are released, a non-human module can be drafted and checked here but not honestly published.

## What is blocked, and on whom

- **The licence.** OMIA, the backbone for all four species, names no licence at all — not a restrictive one, none.
  Whether we may carry its records is a question for a person, open as desk
  https://github.com/longevity-genie/desk/issues/244 since 2026-12-23. It blocks curating rows **from OMIA's own
  records**; it does not block curating from the primary papers, which is how we curate for humans anyway.
- **The order, when it clears:** dog, then cattle, then cat, then horse, by curatable trait records (about 300 to
  380, 303, 219, 120). Mouse is not in that line: its records describe inbred strains, so they describe a line
  rather than an animal, and nobody has decided what that means for a reader.
