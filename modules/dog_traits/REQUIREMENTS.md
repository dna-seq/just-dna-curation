# Dog: coat, eyes, stones and a drug to avoid: requirements

The person's document. The curator reads it whole before the first row and never settles what it
leaves open; that goes to the person.

**Read `docs/NON_HUMAN_MODULES.md` first.** This module does not use the ladder the human modules use, and the
reasons are measured there rather than argued here. What follows is this module's own version of it.

## Widened on the person's word, 2026-12-27

Anton, reading the ten places of the first version: "There are startups providing gene variants on cats and dogs.
I believe there must be way more information than we provide in a module." The first version proved that a dog
module can be written, checked, built and run on real dogs. It is now widened, **inherited illness first**, from
`scout/leads/rm48-dog-candidates.tsv` (36 variants in 22 genes; 25 were writable before the chromosome limit
lifted, and the installed library now names all 38 dog chromosomes, so the other ten are writable too). Rows beyond
that table are found from the public catalogue, some 620 variant records, and written from their own papers as
every row here is. The sections below on the chromosome limit and on the six things reported describe the first
version; the rules on evidence, breed, counts, build and spelling hold for every row.

Two findings from the run on six real dogs go into the rows' texts: two of the three TYRP1 places fail that public
file's own quality filter, and the three PDE6B places are not in the file at all (just-dna-lite's lead, 655580136).
A place a file does not hold is unknown for that dog, never "no copies".

## What the module reports

Six things a dog's DNA can tell its owner:

| What it says | Why an owner wants it |
|---|---|
| whether the dog carries a change that lets common medicines reach the brain | a single dose of some wormers and sedatives can be dangerous to a dog with two copies, and a vet who knows can choose another drug |
| whether the coat is brown rather than black | a plain, visible thing the DNA explains almost completely, and the row a reader can check against the dog in front of them |
| whether the dog carries the version that makes a coat solid black | the same, and it is the other half of how coat colour is decided |
| whether the coat is red to yellow, because the dog cannot make black pigment in it | it hides the other two coat results, so an owner cannot read those without it |
| whether the dog carries an inherited blindness that begins in the first weeks of life | it is recessive, so a carrier is healthy, and two carriers bred together are not |
| whether the dog forms stones in the bladder from an inherited leak of uric acid | diet and water change what happens, and a stone is an emergency when it blocks |

Everything the module reports is read from a paper that genotyped named dogs of a named breed. **The reader is
told the breed and the number of dogs every time**, because a breed is a closed population: a variant can track
the breed rather than the trait, and a result in Collies is not a result in dogs.

**Who it is for.** The owner of one dog, reading a report about that dog. Not a breeder's tool and not a
clinical test: where a result changes what a vet should do, the row says to take it to the vet, with what to
say.

## What the module does not report, and why

- **No frequency word.** There is no gnomAD for dogs, so "rare" and "common" are claims nothing here can
  support. A row gives a count in a named group of dogs, or says nothing about how common the version is.
- **No score and no risk percentage.** These do not exist for the species, and a report should find those tables
  absent rather than empty.
- **Nothing lifted over by us in a row.** Positions are read from a paper's own table on the build the paper names,
  or worked out from the codon it prints ("A position worked out from a codon", below). A
  variant whose paper states another build waits until someone lifts it deliberately and records it.
- **No record from a species database.** An index points to the paper; the row cites the paper, read. Whether we
  may carry such a database's own records is a question open with the person
  (https://github.com/longevity-genie/desk/issues/244), and this module does not depend on the answer.

## The chromosome limit, which is a tool limit and not a judgement

The library this repository is pinned at holds a row to the human set of chromosome names: 1 to 22, X, Y and MT.
A dog has 38 autosomes. So a dog gene on chromosome 23 or above **cannot be written, checked or exported here**,
whatever its evidence.

| Gene | Dog chromosome | Writable today |
|---|---|---|
| ABCB1 (MDR1), medicines reaching the brain | 14 | yes |
| TYRP1, brown coat | 11 | yes |
| CBD103, solid black coat | 16 | yes |
| MC1R, red to yellow coat | 5 | yes |
| PDE6B, blindness from the first weeks | 3 | yes |
| SLC2A9, uric acid and bladder stones | 3 | yes |
| ASIP, the coat's pattern | 24 | no |
| MLPH, the diluted blue or fawn coat | 25 | no |
| SOD1, degenerative myelopathy | 31 | no |

**The three left out are among the best-established findings in the species**, and SOD1 in particular is one
owners ask about most. They are left out because the tool cannot name their chromosome, not because the evidence
is weaker, and they are the first rows added when the wider contig set lands. The module's own text says this
where a reader meets it, so that a missing section is not read as an absence of evidence.

## Before this module is published

**It is run on a real dog's file and the report is shown** (Anton, 2026-12-24: "when you will be making
species-specific modules you have to actually annotate real files with them and attach html of the report"). Not
a sample we made, not a check that the tables parse: an actual genome file of this species, annotated with this
module, with the rendered report attached in the module's topic for people to read. A module nobody has run
against a real animal is a set of tables with a hopeful title.

One such file is already on this machine, a German Shorthaired Pointer called against CanFam3.1, which is the
build these rows are written on, so nothing waits on finding data. The run and the report belong to the module
seat and just-dna-lite; what this document asks is that neither a publish nor a release note goes out before the
report exists.

## Seed list

**There is no seed.** No dog module has been published by anyone, there is no spec to pull and no panel to
freeze, so `seed/` stays as `curate new-module` left it and every row is written from its paper. The scout's
candidate list for the genes (the primary paper, the breed, how many animals were genotyped, whether a
second independent set exists) is what the rows are written from, and each row names its paper.

## What counts as evidence

The ladder of `docs/NON_HUMAN_MODULES.md`, which asks how much of the animal's own trait a variant is shown to
explain, and in which animals.

| Tier | Holds when |
|---|---|
| F | the change is shown to do something in function — protein, expression or a model — **and** it segregates with the trait in the dogs reported |
| S | it segregates with the trait in the mapped dogs, with the genotype counts given, **and** holds in a second, independently sampled set: another breed, another cohort, another group |
| A | one mapping study, genotype counts given, no independent set |
| B | association only, or no genotype counts, or a comparison across breeds where the breed itself could carry the signal |
| D | contradicted: a later study finds it in unaffected dogs at an appreciable rate, or absent in affected ones |

Rules that go with it:

- **No borrowed threshold.** A probability of 5e-8 belongs to a human scan of a million tests. A study's own
  statistic is recorded as the study prints it, and a row never carries a significance label the paper did not
  state.
- **The number of dogs is on every row**, in the reader's own words. Twelve dogs is an ordinary study here, and a
  reader who is not told reads a breed's anecdote as a fact about dogs.
- **The breed is on every row**, in the reader's words as well as the curator's. A result in one breed says so.
- **Recessive is said as recessive.** Most of what this module reports does nothing with one copy (solid black
  needs only one, and the drug change depends on the drug), and the row says which way it works rather than hedging both ways: one copy means a healthy carrier, two copies
  mean the dog is affected, and the row says which the reader's dog has.
- **A position is checked against the paper by hand**, because `curate check alleles` reads a human record and
  has nothing to read for a dog. Its answer for these rows is unknown, never a pass, and the row says the
  position was checked against the paper's own table on the build the paper names.

## The build

**A row is written on CanFam3.1 and published on the newest build** (D44, Anton: old builds are too much
headache to support). Those are two different things and the row carries both.

A row keeps the position its paper states, which is CanFam3.1 for every placeable dog paper, so the chain back to
a printed table is never broken. The export recomputes that position on the newest build, checks the reference
base and the letters around it where it lands, and records the source position beside the new one. **A
recomputed position whose destination disagrees refuses the export**: a lift nobody verifies is a guess with a
decimal point on it, and the value of the check is in what it refuses. The module's own text tells a reader,
where they meet a position, that it was recomputed and from what.

**CanFam3.1, the build a row is written on, has no Y chromosome**: the
assembly was made from a female dog, and the Y arrived only with the later build. All six genes this module
reports are on ordinary chromosomes, so nothing is lost today, but a finding on the Y cannot be written on this
build at all, and whoever reaches one should meet that sentence here rather than discover it. A position read from the newest assembly
today does not match a position read from these papers, which is exactly why the two are kept apart and both are
carried.

### A position worked out from a codon (curator, 2026-12-25)

The brown and red coat papers print a protein change and no position on any build. Such a row may still be written
when the gene, translated from CanFam3.1, gives exactly the change the paper prints: the same residue, the same
amino acids, and the paper's coding number where it prints one. A matching base alone is not enough. The row's
verdict says that the position was worked out and carries the flag `position_from_codon`.

### The coat results are read together

- **Brown needs two changes, from any of three.** Each brown row says so on every genotype, because a dog with one
  copy at two of the places is brown while each place alone reads "one copy".
- **Two copies of the red change hide the others in the coat**, though not in the nose.
- **Brindle cannot be told from solid black** at the place this module reads, and the row says so.
- A coat colour is `state: neutral` on every genotype: it is neither good nor bad for the dog.

### An insertion or a deletion is written the way a caller writes it (curator and lead, 2026-12-24)

A deletion inside a repeat can be spelled from either end and mean the same event. A file never shows both: a
caller aligns an indel to the left, so a carrier dog's line carries the leftmost spelling. **A row therefore
takes the leftmost spelling too**, whatever the paper or the table it came from printed, and its verdict says
what the source printed and why the two are one change.

This is not a tidiness rule. A row keyed on the other spelling matches nothing, and a dog that carries the
change reads as a dog that does not — an empty answer that looks exactly like a result. The drug-sensitivity row
was written that way and would have told the owner of an affected dog that it had no copies.

## What each row carries (for the row format)

- `gene` and the trait, with its tier and the quotes the tier rests on;
- the genotype counts the paper gives, in the reader's text: how many affected dogs carried two copies, how many
  unaffected dogs carried none;
- the breed and the number of dogs, in the reader's text;
- the build and the position as the paper prints them, in the verdict;
- no weight, no frequency, no significance label the paper did not print.

## Decisions left to the module's author

1. **Whether the module may name its species at all.** Until the format carries a species field, nothing stops a
   dog module from being run against a human file. Drafted and checked here; not publishable until that lands,
   which the lead watches.
2. **Whether the three genes above the chromosome limit get a placeholder section** saying they are coming, or
   nothing at all. This file says nothing is better than an empty section; the person may disagree.
3. **What a report should say for a dog whose breed is not one of those studied.** The honest answer is that the
   result is unknown for that dog, and the rows say so now; whether a report should show such a row at all is
   the person's call.
