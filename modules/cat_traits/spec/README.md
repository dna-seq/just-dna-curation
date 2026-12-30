# Cat traits, version 0.1.4

A module about one cat, for the person who lives with it. It reads 38 places in the cat's DNA, in 26 genes.
Twenty-seven of them are changes that can make a cat ill: kidney cysts, a thickened heart muscle (two changes, each found in its
own breed), poisoning by some parasite medicines, slow clotting of the blood, bladder stones made of cystine (four
changes), an anaemia in which red blood cells break down early, a slow loss of sight, blindness early in life (two changes),
three illnesses of the muscles, the joint disease that comes with folded ears, and ten changes behind rare illnesses of
kittens in which a substance the body cannot clear builds up in its cells. Four set the blood type, which a vet needs
before a transfusion. Two explain a clotting test that comes out long in a cat that does not bleed. Five are about the coat: one gives the Cornish Rex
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
- **Early blindness: the light-sensing layer at the back of the eye dies in the first months of life:** two changes, each
  in its own gene and breed. One, in the gene AIPL1, was found in a family of Persians: all 26 blind cats had two copies and
  none of the 59 sighted cats did. The other, in the gene KIF3B, is the likely cause in Bengals. Of 195 cats whose genomes
  were read, only two had two copies, and both were blind; that is too few to say how often such cats lose their sight. A cat
  with one copy of either change sees normally. There is no cure, and an eye examination shows how far it has gone.
- **Weak muscles from kittenhood: the signal from nerve to muscle goes wrong, so the muscles tire quickly:** a change in the
  gene COLQ, found in Sphynx and Devon Rex cats. A cat needs two copies to be ill: all three affected cats in the study had
  two. Signs start in the first months of life, and swallowing can be hard, so a vet should be asked how to feed the cat safely.
- **Attacks of weakness from low potassium: when potassium in the blood falls too low, the muscles give way:** a change in
  the gene WNK4, found in Burmese cats. A cat needs two copies to be affected: all 43 affected cats in the study had two. The
  first attack usually comes between two and six months of age. It can be treated with potassium given by mouth.
- **Stiff muscles: after tightening, the muscles are slow to relax, which stiffens the walk and the jaw:** a change in the
  gene CLCN1. A cat needs two copies to be affected: all five affected cats in the study had two, and no healthy cat did.
  There is no cure, but knowing the cause helps a vet give the right care.
- **Folded ears and joint disease: the change that folds a Scottish Fold's ears also harms its cartilage and bone:** a change
  in the gene TRPV4. This is the one illness here where one copy is enough. With two copies the joints get worse until the cat
  cannot walk. With one copy it varies: in one study 1 of 12 such cats showed signs. Pain can be treated.
- **Fatal brain disease of young cats: a fat the body cannot clear builds up in the nerve cells (gangliosidosis):** five
  changes, one in the gene GLB1, three in HEXB and one in GM2A. A cat needs two copies of one of them to be ill. The
  strongest evidence is for GLB1: all 61 cats with two copies in one study fell ill, with a tremor from about three and a
  half months, and blindness and fits by nine to ten months. The HEXB changes were found in Korats, in European Burmese and
  in cats of no breed in Japan. For the GM2A change we have read only the study's summary, which does not say how many
  cats were tested, so its result is marked neutral: that means uncertain, not harmless. The illness is fatal.
- **Niemann-Pick disease of kittens: cholesterol gets stuck inside cells and harms the brain and liver:** two changes, in
  the genes NPC1 and NPC2. A cat needs two copies to be ill. All 16 cats with two copies of the NPC1 change in one study
  fell ill, with a tremor and an unsteady walk from six to seven weeks of age. The NPC2 change is known from one litter.
- **Stunted growth, bad joints and cloudy eyes: long sugars the body cannot break down build up in its tissues
  (mucopolysaccharidosis):** three changes, in the genes ARSB, GUSB and IDUA. A cat needs two copies to be ill. Such cats
  stay small, with a broad face, cloudy eyes and diseased joints or misshapen bones. A vet can check the joints and eyes
  and treat pain.
- **Blood type: A, B or the rare AB; blood of the wrong type can make a cat very ill, and some pairs of parents can lose
  kittens:** four changes in the gene CMAH. Three go with type B and one with type AB. A blood type is no illness. It matters
  because a type B cat has strong antibodies against type A blood, so the wrong blood in a transfusion can make it very ill,
  and a type B mother's antibodies can destroy the blood of kittens fathered by a type A male. Two copies of one change say
  which type is most likely. One copy each of two changes could give type B or AB, but only if the two sit on different
  copies of the gene, which this test does not show. The ordinary pair at all four places does not prove type A, because a few
  cats have type B or AB for reasons not yet found. A vet tests the blood before a transfusion whatever this report says.
- **A long clotting test without bleeding: too little clotting factor XII, which matters only for reading a blood test:** two
  changes in the gene F12. Neither is known to harm a cat: none of the cats studied bled abnormally, even during surgery. They
  make one clotting test, the aPTT, come out much too long, and a vet who knows this will not mistake it for a bleeding disease.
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
| Early blindness: the light-sensing layer at the back of the eye dies in the first months of life | not applicable | not applicable | One change blinds the cat when it carries it twice; other changes and illnesses also harm its sight |
| Weak muscles from kittenhood: the signal from nerve to muscle goes wrong, so the muscles tire quickly | not applicable | not applicable | One change causes the illness when a cat carries it twice |
| Attacks of weakness from low potassium: when potassium in the blood falls too low, the muscles give way | not applicable | not applicable | One change causes the illness when a cat carries it twice; potassium also falls for other reasons |
| Stiff muscles: after tightening, the muscles are slow to relax, which stiffens the walk and the jaw | not applicable | not applicable | One change causes the illness when a cat carries it twice |
| Folded ears and joint disease: the change that folds a Scottish Fold's ears also harms its cartilage and bone | not applicable | not applicable | One change does both, and one copy is enough; how ill a cat with one copy becomes varies |
| A long clotting test without bleeding: too little clotting factor XII, which matters only for reading a blood test | not applicable | not applicable | Two changes in one gene lower this clotting factor; neither is known to harm a cat |
| Blood type: A, B or the rare AB; blood of the wrong type can make a cat very ill, and some pairs of parents can lose kittens | not applicable | not applicable | A few changes in one gene set the type; a few cats have type B or AB for reasons not yet found |
| Fatal brain disease of young cats: a fat the body cannot clear builds up in the nerve cells (gangliosidosis) | not applicable | not applicable | The changes in GLB1 and HEXB cause the illness when a cat carries one twice; the evidence for the one in GM2A is limited, and other changes cause it too |
| Niemann-Pick disease of kittens: cholesterol gets stuck inside cells and harms the brain and liver | not applicable | not applicable | Each of the two changes causes the illness when a cat carries it twice; other changes cause it too |
| Stunted growth, bad joints and cloudy eyes: long sugars the body cannot break down build up in its tissues (mucopolysaccharidosis) | not applicable | not applicable | Each of the three changes causes the illness when a cat carries it twice; other changes cause it too |

## What this module cannot tell you

- **Nothing about how common a version is.** No reference collection for cats supports a word such as "rare". Where a count
  is given, it is a count of the cats in one named study.
- **Nothing about the changes left out.** This is an early version with 38 places. Many more inherited illnesses, and most
  of what decides a cat's colour, pattern and coat length, are known and not yet in it. Their absence says nothing about
  your cat.
- **A place missing from a cat's file is not a result.** Many files list only the places where the cat differs from the
  reference cat, and a place that was never tested looks the same as one that reads as ordinary.
- **A cat of another breed.** Each change was studied in the breeds its result names. For a cat of another breed, or of no
  breed, the change means the same thing in the body, but how often it leads to illness there has not been measured.

## What changed in 0.1.4

- **Ten more places, in three new sections:** a fatal brain disease of young cats (five places), Niemann-Pick disease of
  kittens (two) and an illness of stunted growth, bad joints and cloudy eyes (three). A cat needs two copies of a change to
  be ill with any of them.
- No earlier result changed. Version 0.1.3 was the first one released, earlier the same day.

## What changed in 0.1.3

- **Twelve more places, in seven new sections:** early blindness in Persians and in Bengals, weak muscles from kittenhood,
  attacks of weakness from low potassium, stiff muscles, the joint disease of folded ears, blood type (four places), and a
  long clotting test without bleeding (two places).
- No earlier result changed. Version 0.1.2 was a test version and was not released.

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
  for FGF5; Grahn 2012 (PMID 23110753), Barrs 2009 (PMID 19178476) and Kohn 2008 (PMID 18077199) for PKLR; Menotti-Raymond 2007 (PMID 17507457) and Menotti-Raymond 2010 (PMID 19747862) for CEP290; Lyons 2016 (PMID 27030474) for AIPL1; Cogné 2020 (PMID 32386558) and Ofri 2015 (PMID 26258614) for KIF3B; Abitbol 2015 (PMID 26327126) for COLQ; Gandolfi 2012 (PMID 23285264) for WNK4; Gandolfi 2014 (PMID 25356766) for CLCN1; Gandolfi 2016 (PMID 27063440), Rorden 2021 (PMID 34406467) and Sartore 2023 (PMID 38055304) for TRPV4; Kehl 2018 (PMID 30235335), Gandolfi 2016 (PMID 27171395), Omi 2016 (PMID 27755584) and Kehl 2019 (PMID 30854707) for CMAH; Bender 2015 (PMID 24793828), Maruyama 2017 (PMID 28392508) and Maruyama 2019 (PMID 31022435) for F12; the papers with PMID 18353697, 19231264, 8178934, 16872651, 18772556 and 16200419 for GLB1, HEXB and GM2A; the papers with PMID 12809639, 18614965 and 25396745 for NPC1 and NPC2; the papers with PMID 8910299, 12892300, 10366443 and 10356309 for ARSB, GUSB and IDUA. Positions: Anderson 2022 (PMID 35709088).
- **Positions.** The rows stand on Felis_catus_9.0, the assembly their papers use. For the published tables each position is
  recomputed on the newest assembly, F.catus_Fca126_mat1.0, and its letters are checked there.
- **No score and no weight.** None exists for cats that this module could rest on.
