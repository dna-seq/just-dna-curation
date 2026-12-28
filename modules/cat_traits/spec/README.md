# Cat traits, version 0.1.2

A module about one cat, for the person who lives with it. It reads sixteen places in the cat's DNA, in ten genes.
Eleven of them are changes that can make a cat ill: kidney cysts, a thickened heart muscle (two changes, each found in its
own breed), poisoning by some parasite medicines, slow clotting of the blood, bladder stones made of cystine (four
changes), an anaemia in which red blood cells break down early, and a slow loss of sight. Five are about the coat: one gives the Cornish Rex
its curl, and four give long hair. The coat results are here because anyone can check them against the cat.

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
  often it leads to stones is not known. Three more changes, two in SLC7A9 and one in the gene SLC3A1, were each found in a
  single cat with the condition; for those, that one cat is the whole evidence, and each result says so. A cat that strains to pass urine, or passes none, needs a vet at once.
- **Anaemia from pyruvate kinase deficiency: red blood cells short of energy break down early, in bouts that can be mild or
  severe:** a change in the gene PKLR breaks an enzyme that red blood cells need for energy. A cat needs two copies to be
  affected. How ill it becomes varies a great deal: in one study of Abyssinian and Somali cats with two copies, 11 of 25 showed
  their owners no signs over several years, and 6 of the 25 died of it or were put down. In other breeds, illness from this
  change has not been confirmed by a vet. A blood count shows the anaemia.
- **Late blindness: the light-sensing layer at the back of the eye slowly dies, and sight fades by middle age:** a change in
  the gene CEP290, found first in Abyssinians. A cat needs two copies to be affected. In a study that examined cats' eyes
  without knowing their genes, all seven cats with two copies had signs of the disease, and such cats are expected to see very
  poorly by about five to six years of age. A cat with one copy had healthy eyes. There is no cure, and an eye examination
  shows how far it has gone.
- **Long hair: a long coat, which a cat has when both its copies of the gene FGF5 are broken:** four different changes break
  this gene, each found in its own breeds. A cat has long hair when both copies are broken, by the same change twice or by two
  different ones, so the four results are read together. One broken copy leaves the coat short. A long coat is neither good nor
  bad for the cat. Two of the four changes sit at the same place in the gene, the commonest one and a deleted letter found in
  Maine Coons and Ragdolls. A file that reports both gets one result for the pair: a cat with one copy of each has both
  copies broken. A file that reports only the commonest change gets a result that says it covers that change alone.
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
- **Nothing about the changes left out.** This is an early version with sixteen places. Many more inherited illnesses, and most
  of what decides a cat's colour, pattern and coat length, are known and not yet in it. Their absence says nothing about
  your cat.
- **A place missing from a cat's file is not a result.** Many files list only the places where the cat differs from the
  reference cat, and a place that was never tested looks the same as one that reads as ordinary.
- **A cat of another breed.** Each change was studied in the breeds its result names. For a cat of another breed, or of no
  breed, the change means the same thing in the body, but how often it leads to illness there has not been measured.

## What changed in 0.1.2

- **The two long-hair changes that share one place are read together.** In 0.1.1 a cat with the commonest change on one
  copy and the deleted letter on the other was told it had one broken copy. It has two, and the result now says so.
- A result for the commonest change alone now says that it does not cover the deleted letter beside it.
- No result says that a cat's coat is short because neither change was found.
- The places are the same sixteen. Version 0.1.1 was a test version and was not released.

## What changed in 0.1.1

- **Nine more places:** four changes that give long hair, one that causes an anaemia (pyruvate kinase deficiency), one that
  causes a slow loss of sight, and three more that go with cystine bladder stones, each of those three found in a single cat.
- The medicine result is now named after what is counted: "ABCB1 deletion: one copy".
- No other earlier result changed.

## What changed in 0.1.0

The first version: seven places in the DNA, in six sections. It was a test version, run on six real cats, and was not released.

## How the rows were chosen, for anyone checking the module's work

- **Evidence.** The letters are those of `docs/NON_HUMAN_MODULES.md`, not of the human modules. F: the change is shown to do
  something in protein, expression or an animal, and travels with the trait. S: it travels with the trait and holds in a second,
  independent set of cats. A: one study with its genotype counts. B: an association, or no genotype counts. D: contradicted.
- **Sources.** Lyons 2004 (PMID 15466259) and Shitamori 2023 (PMID 37489504) for PKD1; Meurs 2005 (PMID 16236761), Meurs 2007
  (PMID 17521870), Godiksen 2011 (PMID 21306647) and Borgeat 2014 (PMID 24906243) for MYBPC3; Mealey 2015 (PMID 25660379),
  Mealey 2021 (PMID 34125616) and Mealey 2024 (PMID 38366723) for ABCB1; PMID 35627175 for F11; Mizukami 2016 (PMID 27404572)
  and Mizukami 2015 (PMID 25417848) for SLC7A9 and SLC3A1; Gandolfi 2013 (PMID 23826204) for LPAR6; Kehler 2007 (PMID 17767004) and Drögemüller 2007 (PMID 17433015)
  for FGF5; Grahn 2012 (PMID 23110753), Barrs 2009 (PMID 19178476) and Kohn 2008 (PMID 18077199) for PKLR; Menotti-Raymond 2007 (PMID 17507457) and Menotti-Raymond 2010 (PMID 19747862) for CEP290. Positions: Anderson 2022 (PMID 35709088).
- **Positions.** The rows stand on Felis_catus_9.0, the assembly their papers use. For the published tables each position is
  recomputed on the newest assembly, F.catus_Fca126_mat1.0, and its letters are checked there.
- **No score and no weight.** None exists for cats that this module could rest on.
