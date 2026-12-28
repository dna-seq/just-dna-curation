# Cat traits, version 0.1.0

A module about one cat, for the person who lives with it. This first version reads seven places in the cat's DNA, in six
genes. Six of them are changes that can make a cat ill: kidney cysts, a thickened heart muscle (two changes, each found in
its own breed), poisoning by some parasite medicines, slow clotting of the blood, and bladder stones made of cystine. The
seventh gives the Cornish Rex its curly coat, and is here because it is a result anyone can check against the cat.

**The results to read first are the ones a vet can act on.** A vet who knows that a cat carries the kidney cyst change or
one of the heart changes can look for the disease before the cat shows it. A vet who knows about the medicine result can
choose another parasite treatment. The module is not a diagnosis, and no treatment should start, stop or change on it alone.

A breed is a closed population. A result found in Maine Coons is known for Maine Coons, and may not hold for another
breed. So each result names the breed and the number of cats it rests on.

Curated in just-dna-curation from `modules/cat_traits/`: what the module reports and what counts as evidence are in its
`REQUIREMENTS.md`, each variant's reading in `rows/`, the order of work in `PROGRESS.md`.

## What each trait is

- **Kidney cysts: fluid-filled sacs that grow in both kidneys with age and can lead to kidney failure:** a change in the
  gene PKD1, found first in Persians. One copy is enough to cause the disease. In the study that found it, all 48 cats with
  the disease carried one copy and no healthy cat did. The cysts grow with age, so a young cat with the change may show
  none yet. An ultrasound of the kidneys shows them.
- **Thickened heart muscle: the heart's wall grows thick and stiff, which can cause heart failure or sudden death:** two
  changes in the gene MYBPC3, one found in Maine Coons and one in Ragdolls. Two copies carry the clear risk. In 332 Maine
  Coons, half of the 18 cats with two copies already had the disease, though most were young. What one copy does in an
  older cat is not well measured. The disease has other causes too, so a cat with neither change can still have it.
- **Poisoning by some parasite medicines: with two copies of a deletion in the gene ABCB1, the pump that keeps certain medicines out of the brain is missing:** a pump in
  the walls of the brain's blood vessels keeps many medicines out. A cat with two copies of a deletion in the gene ABCB1
  does not build it. Such cats have been poisoned by flea, worm and heartworm medicines used at the dose on the label,
  most of all spot-on products that contain eprinomectin. A cat without the deletion is not guaranteed safe.
- **Bleeding after injury or surgery, from too little of the clotting protein factor XI:** a change in the gene F11, found
  in Maine Coons. A cat needs two copies to be affected, and may then bleed too much after an operation or dental work.
  How much varies a great deal from cat to cat. A cat with one copy did not bleed abnormally.
- **Bladder stones made of cystine, from a building block of protein the kidney fails to take back:** a change in the gene
  SLC7A9. With two copies, cystine leaks into the urine and can form stones. Only three affected cats were studied, so how
  often it leads to stones is not known. A cat that strains to pass urine, or passes none, needs a vet at once.
- **Curly coat: the soft, wavy coat of the Cornish Rex:** a deletion in the gene LPAR6. Two copies curl the coat: all 39
  Cornish Rex tested carried two. One copy leaves the hair straight. A curly coat is neither good nor bad for the cat.

## How heritable is it

Each result here is a single change with a known effect, so there is no share of the differences between cats to
divide up.

| Report section | Genes overall (twin or family studies) | Share explained by common DNA spots | What it means |
|---|---|---|---|
| Kidney cysts: fluid-filled sacs that grow in both kidneys with age and can lead to kidney failure | not applicable | not applicable | One copy of one change causes the disease; cysts have other causes too |
| Thickened heart muscle: the heart's wall grows thick and stiff, which can cause heart failure or sudden death | not applicable | not applicable | Each change acts by itself; other causes of the disease exist and nobody has measured how much they add |
| Poisoning by some parasite medicines: with two copies of a deletion in the gene ABCB1, the pump that keeps certain medicines out of the brain is missing | not applicable | not applicable | One change decides whether the pump is built |
| Bleeding after injury or surgery, from too little of the clotting protein factor XI | not applicable | not applicable | One change lowers the clotting protein when a cat carries it twice |
| Bladder stones made of cystine, from a building block of protein the kidney fails to take back | not applicable | not applicable | One change causes the leak when a cat carries it twice |
| Curly coat: the soft, wavy coat of the Cornish Rex | not applicable | not applicable | One change curls the coat by itself when a cat carries it twice |
| Long hair: a long coat, which a cat has when both its copies of the gene FGF5 are broken | not applicable | not applicable | Two broken copies of one gene make the coat long; how long it grows differs by breed, and nobody has measured what adds to that |
| Anaemia from pyruvate kinase deficiency: red blood cells short of energy break down early, in bouts that can be mild or severe | not applicable | not applicable | One change breaks the enzyme when a cat carries it twice; how ill the cat becomes varies, and nobody has measured why |
| Late blindness: the light-sensing layer at the back of the eye slowly dies, and sight fades by middle age | not applicable | not applicable | One change kills the retina slowly when a cat carries it twice; other changes and illnesses also harm it |

## What this module cannot tell you

- **Nothing about how common a version is.** No reference collection for cats supports a word such as "rare". Where a count
  is given, it is a count of the cats in one named study.
- **Nothing about the changes left out.** This is a first version with seven places. Many more inherited illnesses, and most
  of what decides a cat's colour, pattern and coat length, are known and not yet in it. Their absence says nothing about
  your cat.
- **A place missing from a cat's file is not a result.** Many files list only the places where the cat differs from the
  reference cat, and a place that was never tested looks the same as one that reads as ordinary.
- **A cat of another breed.** Each change was studied in the breeds its result names. For a cat of another breed, or of no
  breed, the change means the same thing in the body, but how often it leads to illness there has not been measured.

## What changed in 0.1.0

The first version: seven places in the DNA, in six sections.

## How the rows were chosen, for anyone checking the module's work

- **Evidence.** The letters are those of `docs/NON_HUMAN_MODULES.md`, not of the human modules. F: the change is shown to do
  something in protein, expression or an animal, and travels with the trait. S: it travels with the trait and holds in a second,
  independent set of cats. A: one study with its genotype counts. B: an association, or no genotype counts. D: contradicted.
- **Sources.** Lyons 2004 (PMID 15466259) and Shitamori 2023 (PMID 37489504) for PKD1; Meurs 2005 (PMID 16236761), Meurs 2007
  (PMID 17521870), Godiksen 2011 (PMID 21306647) and Borgeat 2014 (PMID 24906243) for MYBPC3; Mealey 2015 (PMID 25660379),
  Mealey 2021 (PMID 34125616) and Mealey 2024 (PMID 38366723) for ABCB1; PMID 35627175 for F11; Mizukami 2016 (PMID 27404572)
  for SLC7A9; Gandolfi 2013 (PMID 23826204) for LPAR6. Positions: Anderson 2022 (PMID 35709088).
- **Positions.** The rows stand on Felis_catus_9.0, the assembly their papers use. For the published tables each position is
  recomputed on the newest assembly, F.catus_Fca126_mat1.0, and its letters are checked there.
- **No score and no weight.** None exists for cats that this module could rest on.
