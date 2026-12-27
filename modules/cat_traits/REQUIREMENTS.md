# Cat traits: coat, build and inherited illness: requirements

The person's document, written by the lead from Anton's words of 2026-12-27 ("There are startups providing gene
variants on cats and dogs. I believe there must be way more information than we provide in a module. Also, waiting
for cat cohort and cat report"). The curator reads it whole before the first row and never settles what it leaves
open; that goes to the lead.

**Read `docs/NON_HUMAN_MODULES.md` first.** This module uses the non-human ladder, not the human one.

## What the module reports

What a cat's DNA says about three kinds of thing, each from a paper that genotyped named cats of a named breed:

- **the coat**: its colour, pattern, length and curl (pointed, long hair, curly, hairless and the like);
- **the build**: folded ears, short legs, a short tail, a short face;
- **inherited illness**: the diseases with a known causal change, which is where an owner or a vet can act.

**Illness comes first.** Where the curator must choose an order, a change that makes a cat ill is written before a
change in how it looks, because that is the row an owner can do something with.

**Who it is for.** The owner of one cat, reading a report about that cat. Not a breeder's tool and not a clinical
test: where a result changes what a vet should do, the row says to take it to the vet, with what to say.

## The list the rows are written from

`scout/leads/rm48-cat-candidates.tsv`: 33 variants, each with its primary paper, the breed, the number of cats, the
position on both cat assemblies and whether the reference base agreed there. **There is no seed**: no cat module
exists anywhere, so every row is written from its paper.

The same survey publishes each of its 11,036 cats' genotypes with the breed (https://doi.org/10.1371/journal.pgen.1009804,
its S3 Table). just-dna-lite's lead runs the module on six of those cats. A row may cite that survey's counts as a
second, independent set where the survey genotyped the same change.

This is the first version, not the whole of it. The public catalogue lists some 219 variant records for cats. Rows
beyond the 33 are found from it and written from their own papers, as below; the module grows by versions.

## What the module does not report, and why

- **No frequency word.** There is no gnomAD for cats. A row gives a count in a named group of cats, or says nothing
  about how common a version is.
- **No score and no risk percentage.** None exists for the species.
- **No record from a species database.** An index points to the paper; the row cites the paper, read. Whether we may
  carry such a database's own records is open with the person (https://github.com/longevity-genie/desk/issues/244),
  and this module does not depend on the answer.

## What counts as evidence

The ladder of `docs/NON_HUMAN_MODULES.md`, read for cats:

| Tier | Holds when |
|---|---|
| F | the change is shown to do something in function (protein, expression or a model) **and** it segregates with the trait in the cats reported |
| S | it segregates with the trait in the mapped cats, with the genotype counts given, **and** holds in a second, independently sampled set |
| A | one mapping study, genotype counts given, no independent set |
| B | association only, or no genotype counts, or a comparison across breeds where the breed itself could carry the signal |
| D | contradicted: a later study finds it in unaffected cats at an appreciable rate, or absent in affected ones |

- **No borrowed threshold.** A row never carries a significance label its paper did not state.
- **The breed and the number of cats are on every row**, in the reader's words.
- **Recessive is said as recessive, dominant as dominant.** The row says which the reader's cat has, one way, and
  never hedges both ways. Where two copies are worse than one, or lethal before birth, the row says that.
- **A paper held only as its abstract** (the table's `primary_text_held` column) supports a row only for what the
  abstract itself states; what the paper says beyond it is unknown, and the tier is the lower one.

## The build

**A row is written on the assembly its paper or the scout's table states, Felis_catus_9.0, and published on the
newest, F.catus_Fca126_mat1.0** (D44). `vocab.yaml` names the first as `rows_genome_build`; the spec names the
second. The export carries each position across and checks the reference base where it lands; a position whose
destination disagrees refuses the export.

The scout's table already found five places where the two assemblies run the other way round ("reference swapped")
and two whose base reads differently. Those rows are written last, each with what the export says about it, and one
that cannot be carried across honestly stays out of the first version and is listed in `PROGRESS.md`.

An insertion or a deletion takes the leftmost spelling, as a caller writes it, whatever the paper printed
(`curate check indels` names the key).

## Before this module is published

**It is run on real cats and the report is shown** (Anton, 2026-12-24: "when you will be making species-specific
modules you have to actually annotate real files with them and attach html of the report"). just-dna-lite's lead
runs it on six cats of the survey, of six breeds, from an unpublished build, and the page is attached in the
module's topic and reviewed before any publish.

## Decisions left to the lead or the person

1. Which of the changes that only describe a breed's look (a Sphynx is hairless) are worth a row for an owner who
   can see the cat. The first version writes them, because they are the rows a reader can check against the cat.
2. What a report should say for a cat whose breed is not one of those studied: today the row says the result is
   unknown for that cat.
