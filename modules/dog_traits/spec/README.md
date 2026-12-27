# Dog traits, version 0.1.0

A module about one dog, for the person who lives with it. It reads ten places in the dog's DNA, in six genes, and says
what each is known to do: a change that lets some common medicines reach the brain, three changes that go with an
early blindness, one that leads to bladder stones, and five that decide the colour of the coat.

**The first thing to read is the result on medicines (the gene ABCB1).** A vet who knows it can choose another drug or a
smaller dose. The module is not a diagnosis, and no treatment should start, stop or change on it alone.

A breed is a closed population. A result found in Collies is known for Collies, and may not hold for another breed. So
each result names the breed and the number of dogs where its paper gives them, and says so where it does not. Several
papers could be read only as their summaries.

Curated in just-dna-curation from `modules/dog_traits/`: what the module reports and what counts as evidence are in its
`REQUIREMENTS.md`, each variant's reading in `rows/`, the order of work in `PROGRESS.md`.

## What each trait is

- **Medicines reaching the brain, because the pump that keeps them out is not built:** a pump in the walls of the
  brain's blood vessels keeps many medicines out. A dog with two copies of this change does not build it. Collies with two
  copies were poisoned by an ordinary dose of ivermectin, a wormer. One copy is not harmless for every drug: dogs with one
  or two copies had more harm to their blood counts from vincristine, a cancer drug.
- **Urate stones in the bladder, from a leak the kidney cannot stop:** a dog with two copies passes uric acid in its
  urine, and that can form stones. All 247 Dalmatians in the study carried two copies. Not every such dog forms a stone.
  A dog that strains to pass urine, or passes none, is an emergency.
- **Blindness that begins in the first months of life, from the light-sensing cells failing:** three changes in one gene,
  each found in its own breed: Irish Setters, Sloughis and American Staffordshire Terriers. Each needs two copies. A dog
  with one copy sees normally and can pass the change on.
- **Coat colour: brown, solid black, or red to yellow:** five changes that are read together. Brown needs two changes, from
  any of three places. One copy of the solid black change is enough. Two copies of the red change hide the other two in the coat,
  though not in the nose. A coat colour is neither good nor bad for the dog.

## How heritable is it

Each result here is a single change with a known effect, so there is no share of the differences between dogs to
divide up.

| Report section | Genes overall (twin or family studies) | Share explained by common DNA spots | What it means |
|---|---|---|---|
| Medicines reaching the brain, because the pump that keeps them out is not built | not applicable | not applicable | One change decides whether the pump is built |
| Urate stones in the bladder, from a leak the kidney cannot stop | not applicable | not applicable | One change causes the leak when a dog carries it twice; water and diet affect whether a stone forms |
| Blindness that begins in the first months of life, from the light-sensing cells failing | not applicable | not applicable | Each change acts by itself when a dog carries it twice |
| Coat colour: brown, solid black, or red to yellow | not applicable | not applicable | Each change sets the colour by itself or together with one of the others |

## What this module cannot tell you

- **Nothing about how common a version is.** No reference collection for dogs supports a word such as "rare". Where a count is
  given, it is a count of the dogs in one named study or screen.
- **Nothing about the genes left out.** The coat's pattern (ASIP), the diluted blue or fawn coat (MLPH) and degenerative
  myelopathy, a disease of the spinal cord (SOD1), are well established and not yet in this module. Their absence says nothing
  about your dog.
- **A place missing from a dog's file is not a result.** Many files list only the places where the dog differs from the reference
  dog.

## What changed in 0.1.0

The first release: ten places in the DNA, in four sections.

## How the rows were chosen, for anyone checking the module's work

- **Evidence.** The letters are those of `docs/NON_HUMAN_MODULES.md`, not of the human modules. F: the change is shown to do
  something in protein, expression or an animal, and travels with the trait. S: it travels with the trait and holds in a second,
  independent set of dogs. A: one mapping study with its counts. B: an association, or no genotype counts.
- **Sources.** Mealey 2001 (PMID 11692082) with PMIDs 18537875 and 26822006 for ABCB1; Bannasch 2008 (PMID 18989453) for SLC2A9; PMIDs
  8387203, 11124530 and 24045995 for PDE6B; Schmutz 2002 (PMID 12140685) for TYRP1; Candille 2007 (PMID 17947548) for CBD103;
  Newton 2000 (PMID 10602988) for MC1R. Positions and dog counts of the disease changes: Donner 2023 (PMID 36848397).
- **Positions.** The rows stand on CanFam3.1, the assembly their papers use. For the published tables each position is recomputed on
  the newest assembly, ROS_Cfam_1.0, and its letters are checked there. The papers for the brown and red changes print no position,
  so those four were worked out from the protein change on CanFam3.1; the solid black one comes from a later paper (PMID 31658272).
- **No score and no weight.** None exists for dogs that this module could rest on.
