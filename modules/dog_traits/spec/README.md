# Dog traits, version 0.1.1

A module about one dog, for the person who lives with it. It reads 37 places in the dog's DNA, in 32 genes, and says what
each is known to do. Thirty of them are changes that can make a dog ill. They concern the eyes, the nerves, the bladder, the
blood, the skin, the jaw and teeth, the paws, and the way a dog handles some common medicines. One more goes with legs a
little shorter than usual, and one with a blood count that can be misread in a healthy dog. Five decide the colour of the
coat.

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
- **Weak, wobbly hind legs in old age, from a failing spinal cord (degenerative myelopathy):** a change in the gene SOD1.
  Two copies raise the chance of the illness, and they are a risk, not a diagnosis. In a study of five breeds, 96 of 100
  sick dogs had two copies, but so did 148 of 437 dogs not found to be ill. Signs usually begin at eight years or later.
  Other illnesses of the back look the same and some can be treated, so a dog with weak hind legs needs a vet.
- **Sight that fails in adult life, from the light-sensing cells dying:** five changes, in the genes PRCD, ABCA4, SLC4A3,
  TTC8 and NECAP1. A dog needs two copies of one of them. The PRCD change was found in sick dogs of 18 breeds, among them
  Poodles, Cocker Spaniels and Labradors. The ABCA4 change was studied in Labradors, which kept some sight for life. The
  SLC4A3 and TTC8 changes were studied in Golden Retrievers. The loss was most often found at about six years of age with the
  first, and at four and a half on average with the second. The evidence for the NECAP1 change is one litter of Giant Schnauzers, so nobody knows yet how many dogs with two
  copies lose their sight.
- **Raised patches of fluid at the back of the eye, from puppyhood (multifocal retinopathy):** a change in the gene
  BEST1. With two copies the patches form before four months of age. It was found in Great Pyrenees and two related
  breeds. The study does not say how well such dogs see.
- **A lens that slips out of place in the eye, which hurts and can blind (lens luxation):** a change in the gene
  ADAMTS17, found in sick dogs of 17 breeds, many of them terriers. Most dogs that fall ill have two copies, and one copy
  carries a low risk too. We have read only the studies' summaries, which do not say how many dogs with two copies fall
  ill. A red, cloudy or painful eye needs a vet the same day.
- **Collapse after hard exercise, with weak hind legs:** a change in the gene DNM1. A dog with two copies can collapse
  after hard exercise: the hind legs go weak and limp, the dog stays alert, and it recovers quickly. An attack can be
  deadly. In one study, 83.6 % of Labradors with two copies had collapsed by four years of age. Dogs also collapse for
  other reasons.
- **Slow blood clotting, with a mild tendency to bleed (factor VII deficiency):** a change in the gene F7. With two
  copies the blood holds almost none of a clotting protein, factor VII. Most such dogs show nothing in daily life, but
  they can bleed longer, so a vet should know before any operation or tooth extraction.
- **Bouts of fever and swollen joints in Shar-Pei:** a change in the gene MTBP that goes with the illness in Shar-Pei,
  already with one copy. In one study, all 29 Shar-Pei over six years old with two copies had been ill, and 17 of 25
  with one copy. The sick dogs were sought out, so the study gives no chance for a single dog. We checked the marker
  only. A nearby duplication may explain the link. It was studied in Shar-Pei only.
- **Loss of balance in adult life, from waste that builds up in the brain (ceroid lipofuscinosis):** a change in the gene
  ARSG, studied in American Staffordshire Terriers. All 138 sick dogs in one study had two copies, and so did 4 of 181
  well ones. In most, it began between three and five years of age with stumbling on turns, slopes or stairs.
- **Scaly, flaking skin from puppyhood (ichthyosis):** two changes, and a dog needs two copies of one of them. The one in the
  gene PNPLA1 was studied in Golden Retrievers, where it is often mild. The one in the gene NIPAL4 was studied in American
  Bulldogs: all 40 sick dogs had two copies, and none of the 760 well ones did. Skin and ear infections can follow, and a
  vet can treat them.
- **Bleeding that is slow to stop (von Willebrand disease type 1):** a change in the gene VWF leaves the blood with little of a
  protein that helps wounds stop bleeding. In a study of Kromfohrländer dogs, 45.5 % of those with two copies had shown
  bleeding signs, and so had 23.2 % of those with one. In most other breeds the illness is said to take two copies. A vet
  should know before any operation or tooth extraction.
- **Vitamin B12 that the gut cannot take up, which can be treated:** a change in the gene CUBN, studied in Border Collies. All
  seven sick dogs in one study had two copies, and none of the 193 well ones did. Not every dog with two copies has to show
  signs. In two dogs, injections of the vitamin relieved the symptoms within weeks, though they still lost protein in their
  urine.
- **Males born with a womb beside their male organs (persistent Müllerian duct syndrome):** a change in the gene AMHR2, which
  matters only in males with two copies. Such a dog looks like any male. In about half of them one or both testicles stay
  inside the body, where they can form a tumour with age, and the womb can become infected.
- **A painful swelling of the jaw in puppies, which stops by itself (craniomandibular osteopathy):** a change in the gene
  SLC37A2, found in terriers. It begins between four and eight months of age. Of 123 West Highland White Terriers with two
  copies, 48 % had been reported with it. In a grown dog that is well it has most likely passed.
- **Teeth with poor enamel, the hard outer layer:** a change in the gene ENAM. The evidence is one litter of Parson Russell
  Terriers, in which three dogs had two copies and poor enamel, so nobody knows yet how many dogs with two copies have poor
  teeth.
- **Few but large platelets in a healthy dog, which a blood test can misread:** a change in the gene TUBB1, studied in Norfolk
  and Cairn Terriers. Platelets help blood to clot. The dogs with two copies in the study were healthy, but a low count in a
  blood test can be mistaken for an illness, so a vet should know.
- **A dry nose that crusts and cracks from a young age (nasal parakeratosis):** a change in the gene SUV39H2, studied in
  Labradors. All 26 sick dogs in one study had two copies, and none of the 375 others did. The sick dogs were otherwise
  healthy.
- **An unsteady walk that begins in youth (hereditary ataxia):** two changes, and a dog needs two copies of one of them. The one
  in the gene VPS11 was studied in Rottweilers, where the walk becomes high-stepping in young adult life and slowly gets
  worse. The one in the gene KCNJ10 was studied in terriers, where it began at two to six months of age; many of those dogs
  also have twitching muscles, and some have seizures. A seizure or a stiff, overheated dog needs a vet at once.
- **High pressure in the eye, which hurts and can blind (glaucoma):** a change in the gene ADAMTS17, studied in Shar-Pei. It is
  not the ADAMTS17 change of the section on the lens. All 21 sick dogs in one study had two copies, and none of the 42 well
  ones did. We have read only the study's summary. A red, cloudy or painful eye needs a vet the same day.
- **Legs a little shorter than usual on a body of ordinary length:** a change in the gene COL11A2, studied in Labradors from
  working lines. It takes two copies and does not show in every dog. The owners in the study reported no joint disease, so it
  is a matter of build and not an illness.
- **Bladder stones of cystine, from a leak the kidney cannot stop (cystinuria):** a change in the gene SLC3A1, studied in
  Australian Cattle Dogs. Four of six sick dogs in one study had two copies. One copy is a warning for males only, above all
  males that are not castrated. In two small studies three males with one copy had had stones, and two more had much cystine
  in the urine but no stones.
  Five females with one copy had neither, so the risk for a female is uncertain. How many dogs with one copy ever form
  stones is not known. A dog that strains and passes no urine needs a vet at once.
- **Paws that feel no pain and can be injured (acral mutilation syndrome):** a change near the gene GDNF, studied
  in 250 dogs of four sporting breeds, among them French Spaniels and Pointers. With two copies the paws feel no pain. Some
  puppies lick and bite them from about four months of age and can badly injure them, and one dog that felt nothing never
  bit. In other breeds the risk is less certain.
- **Coat colour: brown, solid black, or red to yellow:** five changes that are read together. Brown needs two changes, from
  any of three places. One copy of the solid black change is enough. Two copies of the red change hide the other two in the coat,
  though not in the nose. A coat colour is neither good nor bad for the dog.

## How heritable is it

Almost every result here is a single change with a known effect, so there is no share of the differences between dogs to
divide up. For five illnesses, other causes take part and nobody here has a figure for how much of the illness runs in
families: the failing spinal cord, the Shar-Pei's fever, the bleeding that is slow to stop, the swelling of the jaw in
puppies, and the bladder stones of cystine.

| Report section | Genes overall (twin or family studies) | Share explained by common DNA spots | What it means |
|---|---|---|---|
| Medicines reaching the brain, because the pump that keeps them out is not built | not applicable | not applicable | One change decides whether the pump is built |
| Urate stones in the bladder, from a leak the kidney cannot stop | not applicable | not applicable | One change causes the leak when a dog carries it twice; water and diet affect whether a stone forms |
| Blindness that begins in the first months of life, from the light-sensing cells failing | not applicable | not applicable | Each change acts by itself when a dog carries it twice |
| Weak, wobbly hind legs in old age, from a failing spinal cord (degenerative myelopathy) | not yet found | not yet found | Two copies raise the chance of this illness, and other genes shift it; nobody here has a figure for how much of it runs in families |
| Sight that fails in adult life, from the light-sensing cells dying | not applicable | not applicable | The changes in PRCD and ABCA4 cause it when a dog carries one twice; the one in SLC4A3 and the one in TTC8 go with it in Golden Retrievers that carry one of them twice; the evidence for the one in NECAP1 is a single litter, and other changes cause the same loss |
| Raised patches of fluid at the back of the eye, from puppyhood (multifocal retinopathy) | not applicable | not applicable | One change causes it when a dog carries it twice; other changes cause it too |
| A lens that slips out of place in the eye, which hurts and can blind (lens luxation) | not applicable | not applicable | One change causes it when a dog carries it twice, and one copy carries a low risk; some breeds have another cause |
| Collapse after hard exercise, with weak hind legs | not applicable | not applicable | One change brings it to most dogs that carry it twice; dogs also collapse for other reasons |
| Slow blood clotting, with a mild tendency to bleed (factor VII deficiency) | not applicable | not applicable | One change causes it when a dog carries it twice |
| Bouts of fever and swollen joints in Shar-Pei | not yet found | not yet found | One change goes with the illness in Shar-Pei, already with one copy; nobody here has a figure for how much of it runs in families |
| Loss of balance in adult life, from waste that builds up in the brain (ceroid lipofuscinosis) | not applicable | not applicable | One change causes it in most dogs that carry it twice |
| Scaly, flaking skin from puppyhood (ichthyosis) | not applicable | not applicable | One change in Golden Retrievers and another in American Bulldogs cause it when a dog carries one of them twice; in Golden Retrievers it is often mild |
| Bleeding that is slow to stop (von Willebrand disease type 1) | not yet found | not yet found | One change raises the chance of bleeding, already with one copy in one breed; nobody here has a figure for how much of it runs in families |
| Vitamin B12 that the gut cannot take up, which can be treated | not applicable | not applicable | One change goes with it in Border Collies that carry it twice; other changes cause the same illness |
| Males born with a womb beside their male organs (persistent Müllerian duct syndrome) | not applicable | not applicable | One change causes it in male Miniature Schnauzers that carry it twice |
| A painful swelling of the jaw in puppies, which stops by itself (craniomandibular osteopathy) | not yet found | not yet found | One change raises the chance of it in three terrier breeds; nobody here has a figure for how much of it runs in families |
| Teeth with poor enamel, the hard outer layer | not applicable | not applicable | One change goes with it in one litter of Parson Russell Terriers |
| Few but large platelets in a healthy dog, which a blood test can misread | not applicable | not applicable | One change goes with it in Norfolk and Cairn Terriers that carry it twice |
| A dry nose that crusts and cracks from a young age (nasal parakeratosis) | not applicable | not applicable | One change goes with it in Labradors that carry it twice |
| An unsteady walk that begins in youth (hereditary ataxia) | not applicable | not applicable | One change goes with it in Rottweilers and another in Jack Russell and related terriers, in dogs that carry one of them twice; there are many other causes |
| High pressure in the eye, which hurts and can blind (glaucoma) | not applicable | not applicable | One change goes with it in Shar-Pei that carry it twice |
| Legs a little shorter than usual on a body of ordinary length | not applicable | not applicable | One change goes with it in working Labradors that carry it twice; it is a matter of build, not an illness |
| Bladder stones of cystine, from a leak the kidney cannot stop (cystinuria) | not yet found | not yet found | One change goes with the stones in Australian Cattle Dogs that carry it twice, and in some males that carry it once; for females with one copy the risk is uncertain, and how many dogs with one copy form stones is not known |
| Paws that feel no pain and can be injured (acral mutilation syndrome) | not applicable | not applicable | One change goes with it in four sporting breeds, in dogs that carry it twice; in other breeds the risk is less certain |
| Coat colour: brown, solid black, or red to yellow | not applicable | not applicable | Each change sets the colour by itself or together with one of the others |

## What this module cannot tell you

- **Nothing about how common a version is.** No reference collection for dogs supports a word such as "rare". Where a count is
  given, it is a count of the dogs in one named study or screen.
- **Nothing about the genes left out.** This is an early version with 37 places. Many more inherited illnesses
  are known and not yet in it, and so are the coat's pattern (ASIP) and the diluted blue or fawn coat (MLPH). Their absence
  says nothing about your dog.
- **A place missing from a dog's file is not a result.** Many files list only the places where the dog differs from the reference
  dog.

## What changed in 0.1.1

- **27 more places, in 21 new sections.** They cover more illnesses of the eyes, nerves, skin, blood, bladder, jaw, teeth and
  paws, and also a build with shorter legs and a blood count that can be misread. The section on sight that fails in adult
  life holds five of them.
- No earlier result changed. Version 0.1.0 was a test version and was not released.

## What changed in 0.1.0

The first release: ten places in the DNA, in four sections.

## How the rows were chosen, for anyone checking the module's work

- **Evidence.** The letters are those of `docs/NON_HUMAN_MODULES.md`, not of the human modules. F: the change is shown to do
  something in protein, expression or an animal, and travels with the trait. S: it travels with the trait and holds in a second,
  independent set of dogs. A: one mapping study with its counts. B: an association, or no genotype counts.
- **Sources.** Mealey 2001 (PMID 11692082) with PMIDs 18537875 and 26822006 for ABCB1; Bannasch 2008 (PMID 18989453) for SLC2A9; PMIDs
  8387203, 11124530 and 24045995 for PDE6B; Schmutz 2002 (PMID 12140685) for TYRP1; Candille 2007 (PMID 17947548) for CBD103;
  Newton 2000 (PMID 10602988) for MC1R; the papers with PMID 19188595, 26401327 and 27185954 for SOD1; PMID 16938425 for PRCD;
  PMID 30889179 for ABCA4; PMID 31117272 for NECAP1; PMID 21738669 for SLC4A3; PMID 26401321 for TTC8; PMID 17460247 for BEST1; PMIDs 20375329 and 22050825 for ADAMTS17 and the lens, PMID 29287154 for ADAMTS17 and eye pressure; PMIDs
  18806795, 21782486 and 23445289 for DNM1; PMID 16961583 for F7; PMIDs 28472921 and 21437276 for MTBP; PMID 20679209 for ARSG; PMIDs 22246504, 26178606 and
  29738490 for PNPLA1; PMID 28122049 for NIPAL4; PMIDs 31131110 and 23911791 for VWF; PMIDs 23613799 and 23746554 for CUBN; PMID 18723470 for AMHR2;
  PMID 27187611 for SLC37A2; PMID 30877375 for ENAM; PMID 25060661 for TUBB1; PMID 24098150 for SUV39H2; PMID 29945969 for
  VPS11; PMIDs 24708069, 25998802 and 37905444 for KCNJ10; PMID 23527306 for COL11A2; PMIDs 24001348 and 41600767 for SLC3A1;
  PMID 28033318 for GDNF. Positions and dog counts of the disease changes: Donner 2023 (PMID 36848397).
- **Positions.** The rows stand on CanFam3.1, the assembly their papers use. For the published tables each position is recomputed on
  the newest assembly, ROS_Cfam_1.0, and its letters are checked there. The papers for the brown and red changes print no position,
  so those four were worked out from the protein change on CanFam3.1; the solid black one comes from a later paper (PMID 31658272).
- **No score and no weight.** None exists for dogs that this module could rest on.
