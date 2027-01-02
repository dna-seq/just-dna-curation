# Dog: curation progress

The curator's order of work for this module, and why that order.

## Next

- **A dog that should read two copies.** E419, the dog on this machine, carries none of these changes, and so
  does the one Collie with an aligned file in the public set. Until a dog that truly carries one reads as
  carrying one, nothing has been shown to work. The raw reads for such dogs exist and need aligning, which is
  not this seat's work; the scout named them.
- **Read the coat rows on a real dog.** The scout found carriers of all five changes in public genomes, so unlike the
  blindness rows these can be tested on dogs that truly carry them. That run is the module seat's and just-dna-lite's.
- **Two more brown changes in TYRP1 wait for their papers**, Y185ter (pmid-30109695) and F342C (pmid-31468558), and so
  does a third in Siberian Huskies (pmid-33421162), which has no position yet. Only the titles have been seen. Tried
  2026-12-25: `curate fetch` (no text), the literature tools (no open copy), a headless browser (the publisher's
  robot check, not passed). A person with library access is asked in the dog_traits topic.
- **The rest of the survey's list.** `scout/leads/rm48-dog-candidates.tsv` names 87 changes for which the survey found a dog
  with two copies. The top of it has rows now; go on down by the number of such dogs.
- **CHRNE in Heideterriers and Smooth Fox Terriers (5:31707449 A>AG, 12 dogs with two copies) waits for its papers**,
  pmid-28508416 and pmid-38853290, and so does the English Springer Spaniels' change (5:31707451 C>A). Tried 2026-12-29: `curate
  fetch` (no text, and neither has an abstract), and a headless browser (Wiley answered 403 to both). Library access would settle it.
- **ENAM's five-letter deletion (Italian Greyhounds) has a note and no row.** The summary counts no dogs by their copies
  (pmid-23638899); the full text is wanted. On CanFam3.1 it is 13:59946492 ACTTTC>A.
- **The first paper on VWF's type 1 change is still to find.** The row stands on one later study of one breed.
- **SOD1 is written; ASIP and MLPH, the other two genes once above the chromosome limit, are not.** The installed library
  names all 38 dog chromosomes, so nothing blocks them. They are coat colours and come after the illnesses.
- **A male's single copy on the X chromosome must be read (F8).** The survey counts a male's one copy as a pair, and the row's text does the same. A file that
  writes one letter for a male, and not two, may match no genotype of the row. The module seat and just-dna-lite should try it on a male dog before a release.
- **The README needs a heritability line for each of the sections added on 2026-12-29** (the module seat's; the lines are in
  the dog_traits topic).

## Done

- **One published place corrected, 2027-01-01: PDE6B, the Sloughi's insertion.** The row is now `3-91747685-T-TGGACTTCA`; it was `3-91747685-T-TACTTCAGG`, the spelling of the survey's table (pmid-36848397#q5), two letters off.
  The scout found it against OMIA and two reviews. Held here on the assembly: on NM_001002934.1 the new letters make a stop at codon 817 of 856, 40 residues lost, as pmid-30050836#q1 prints; the old ones made it at 821.
  The survey's counts for this change are no longer printed: its table spells the insertion two places off, so its counts cannot be given to the corrected change (the model-reviewer). Other rows that took a small insertion or deletion from that table: the scout compared them with OMIA and found no other wrong.

- **Twelve more rows, 2027-01-02, the twentieth batch**, which makes 197 rows in 153 genes, in two new sections and three older ones. Tier A: COL5A1's Labrador deletion, its glycine 1571 change and the Golden Retrievers' early
  stop; CACNA1F (English Cocker Spaniel, X chromosome); GJC2 (Toy Poodle); DLL3 (one mixed-breed litter). Tier B, where no result is marked a risk: five COL5A1 changes found in one dog each (a mixed-breed dog, a Scottish
  Terrier, a Miniature Dachshund, a Beagle, a Maltese) and NECAP1's early stop in Belgian Malinois (abstract only). What to know about them:
  - **COL5A1 is the module's first gene where one copy is enough.** Every sick dog in the three papers had one copy, so "one copy" is the result marked a risk in the three tier A rows, and "two copies", which no paper
    describes, is marked a risk by inference and says so. The Labrador's change arose newly in his dam, who carried it in part of her cells, which is the strongest evidence one dog can give.
  - **The glycine 1571 change stands on two papers that do not know of each other.** The 2024 paper prints its German Shepherd Dog's change as glycine 1369 on another assembly and calls it new; carried to CanFam3.1 it is the
    same letter as the 2019 paper's. The owner's text says that this is our own reading.
  - **The 2024 paper's places stand in its Supplemental Table 1 only**, which was opened; those four rows carry `position_from_elsewhere`. Its Beagle's amino acid number does not follow the shift of 202 that its other
    numbers do, so that row is known by its place.
  - **GJC2 is spelled so that it reads the same on both assemblies.** The deletion removes one of two neighbouring repeats of fourteen letters. CanFam3.1 reads a T just after the second repeat where the newer assemblies read a
    G, so a file read against CanFam3.1 writes the sick dogs' sequence as 14:811630 GGGGCGGCGGGCGCT>G. The row is the leftmost spelling of one repeat missing, 14:811614 CCGGGGCGGCGGGCG>C, which the export carries to
    ROS_Cfam_1.0 as 14:532528, the spelling a file read against that assembly gives. In the public file of 219 dog genomes (CanFam3.1) the place is unread in 88 dogs and two are written with the deletion on two and three
    reads, one of them with two copies: too few reads to count for or against.
  - **CACNA1F's supplementary files disagree on one dog**: a male ancestor is listed as normal and a carrier of the deletion, while the pedigree drawing and the paper's table count him clear. The row and the note say so. The
    place printed is the letter before the one lost; only the A after it gives the protein of the authors' own file.
  - **NECAP1's paper is held as its abstract**: the publisher's page would not serve the article to a program. The abstract gives no counts for the family, so no result is marked a risk.
  - **PDGFRA's split nose (Çatalburun) has no row**: its authors call the change a candidate, the noses of the genotyped dogs were not recorded, and the place is intronic.
  - **Two helpers held every row and note against its paper; 37 faults were corrected** (`dog/d22/fix1.py`). One was plainly wrong: a female dog called "his". Others: the four sick Cockers have two mothers, half-sisters by
    one father, where I wrote "their mother's father"; "all from one kennel" where the paper says most; "lost sight" where the dogs were losing it; nerve fibres that "lack" their coating where it was reduced; a sentence on
    one dog's joints that the paper says of five unnamed dogs; and the sentence "every dog described had one copy", which did not hold for the Labrador's dam.
  - **One public dog genome of 219 carries one copy of the Labrador's deletion** (13 reads). The paper's own dog was deposited in a public archive; whether this sample is that dog is not known here. None carries any of the
    other eleven.
  - **For the README (the module seat's)**: `readme/d22.txt` of the curator's scripts, sent in the module's topic: two new sections with their lines for the heritability table, and additions to three older sections.

- **Eight more rows, 2027-01-02, the nineteenth batch**, which makes 185 rows, all in the older section on muscular dystrophy: eight changes in DMD, the dystrophin gene on the X chromosome. Tier F: the Golden Retriever's
  splice change (abstract only) and the Cavalier King Charles Spaniel's splice change. Tier A: the Brittany Spaniel's early stop. Tier B, where no result is marked a risk: the Norfolk Terrier, the Cavalier's seven-letter deletion, the
  Border Collie, the French Bulldog (one male each) and the Australian Labradoodle (abstract only, no counts). What to know about them:
  - **The X chromosome.** A male has one copy. Each row's three results are "only ordinary version", "both versions detected" (a female carrier; a male with this result is told to have the test repeated) and "only changed
    version", as the two MTM1 rows are written.
  - **The Cavalier's splice change is written C>A, against OMIA.** The paper prints G to T on the gene's own strand, twice, and no place; its test cuts the ordinary DNA at GTATAC, which on CanFam3.1 ends at X:26956239, the
    fifth letter after the fiftieth coding piece. G to T there is C>A on the forward strand. OMIA's record writes C>T for it and a later paper's table G>A; neither fits. Told to the scout for the list of database slips.
  - **Five papers were read whole and two as abstracts** (pmid-1577476 and pmid-30286978, both Elsevier, whose site refuses the headless browser). Their rows carry `abstract_only` and say that we hold only the summary.
  - **One helper read the papers and two more held every row and note against its paper**; 42 faults were corrected (`dog/d21/fix1.py`). The gravest was a sentence of mine in every row, that the illness shows in the first months so
    a grown, strong dog does not fit: no paper supports it, and two of them describe mildly affected dogs that live into adulthood. It is gone. The others: signs of single dogs given to all three Cavaliers; "no dystrophin" where
    staining left a few fibres; "the study tested no female" where the sex of control dogs is not stated; dystrophin staining given to both Brittanys where the second has no result.
  - **Places.** All eight were held against CanFam3.1 and the protein change the papers print (`dog/places_d21.py`, log `dog/d21/places.log`): each reference letter agrees. The Border Collie's T is printed at X:27,626,466 and is
    written leftmost at X:27626461. Five rows carry `position_from_codon`.
  - **Left out of this batch, read and waiting:** COL5A1 (nine changes in three papers, all in dogs with one copy, most newly arisen in one dog), CACNA1F, GJC2, DLL3, NECAP1's second change and PDGFRA. The reading reports are
    `r21/B.md` and `r21/C.md` in the curator's scratchpad.

- **Fourteen more rows, 2027-01-02, the eighteenth batch**, which makes 177 rows, in four new sections and one older one: illnesses in which a missing enzyme lets waste build up in the cells. Tier F: IDUA's Plott Hound change (abstract
  only), IDUA's Boston Terrier insertion, GALC's terrier change (abstract only). Tier A: IDUA's one-letter deletion (American Pit Bull Terrier), IDUA's early stop (one seized group of mixed breed), HEXB's Toy Poodle deletion (abstract
  only), HEXB's Shiba Inu deletion, GALC's alanine 50 change (one family of mixed breed), MANBA's German Shepherd change (one litter). Tier B, where no pair is marked a risk: IDUA's eight-letter deletion (one Husky mix), MANBA's
  duplication (one stray), MAN2B1 (one Doberman Pinscher), PPT1's Cane Corso and Dachshund changes (one dog each, in the older section on the failing brain). What to know about them:
  - **Nine papers were read whole and three as abstracts.** `curate fetch` served four as abstracts. The German Shepherd paper (pmid-30983534) was then read on its publisher's page with the headless browser and is in the cache. The
    three Elsevier papers (pmid-1339393, pmid-22766310, pmid-8661004) are not open access by the literature tools, and the publisher's site answered the headless browser with a refusal page, so they stay abstracts: each of
    those rows carries `abstract_only`, and its owner text says that we hold only the summary and gives no number of dogs. A person with library access could read them; nothing else in the batch waits on that.
  - **Three helpers read the papers and three more held every row and note against its paper** before the checks; 35 faults were corrected (`dog/d20/fix1.py`). The kinds: "reading the whole genome" where only the gene was read (GALC,
    MANBA's stray); "reading the gene in the sick dogs" where one was read and the other tested for the one change (IDUA twice); signs given to both dogs or to a fixed age where the paper gives them to one dog or to a span (HEXB's
    Shiba Inu, PPT1's Dachshund, GALC's fourth puppy); "two copies are needed" where the paper says the family fits it; and a letter "seen in other dogs" that is most likely the sick dog's own (MAN2B1).
  - **The Plott Hound row rests on three papers.** The 1992 abstract gives the change and what it does to the gene's message, and names neither a breed nor a number of dogs. The name c.155+1G>A and the breed come from the 2026 paper
    (pmid-43237432), and the signs in the owner's text from the Boston Terrier paper's account of Plott Hounds (pmid-32300136).
  - **HEXB's Toy Poodle place.** The abstract prints letter 283 and amino acid 59, which do not fit one numbering, in a reading frame it calls putative and read without the first coding piece. On CanFam3.1 the missing G that turns
    a valine codon into a stop is coding letter 391 of XM_022414769.1, exactly 108 letters later, where OMIA lists the change. The row stands on that fit and says so; the full paper would settle it.
  - **Sick dogs not tested, or dogs with two copies not examined.** GALC's family: three more dogs had two copies and were not examined; a figure's legend marks them as showing signs and the discussion says illness in them
    cannot be confirmed; the owner's text gives both. IDUA's seized group: two more sick dogs have no result. MANBA's litter: the third sick pup has no result.
  - **Places.** All fourteen were held against CanFam3.1 and the protein change the paper prints (`dog/places_d20.py`, `dog/d20/splice.py`, `dog/d20/shiba.py`; log `dog/d20/places.log`): each reference letter agrees. Our copy of GALC
    starts 20 codons before the papers' start, for both of its changes alike. HEXB's Shiba Inu deletion is printed four letters to the right of the leftmost spelling, and is the same change. MANBA's German Shepherd change is
    printed in the gene's letters, T to A, on the reverse strand, so the row is A>T. MAN2B1's place is printed three ways inside its paper; the row is the A of codon 104. Nine rows carry `position_from_codon`.
  - **Public dogs (file ERZ483497).** None of the 219 public dogs carries any of the fourteen changes (`dog/d20/dogs.log`).
  - **Slips in the papers**, none changing a result: the Boston Terrier paper counts 120 screened dogs of the breed in its results and 150 in its discussion; the German Shepherd paper calls T to A a transition and says two affected
    dogs were sequenced where its methods say one and his mother; the Shiba Inu paper numbers its leucine 317 in the text and 137 in a legend; the Dachshund paper once calls the sick dog's enzyme value the control's. Each stands in its note.

- **Thirteen more rows, 2027-01-02, the seventeenth batch**, which makes 163 rows, in five new sections and one older one: illnesses of the blood and of clotting. Tier S: CYB5R3's isoleucine 194 change (Pomeranians and other small
  dogs, two separate groups). Tier F: PKLR's Miniature Schnauzer change, F9's Hovawart change, ITGA2B (one litter of mixed breed), SERPINE1 (English Springer Spaniel). Tier A: PKLR's Beagle change, CYB5R3's arginine 219 change (Pit
  Bull Terrier), F9's Newfoundland change, FGA (Miniature Wire-haired Dachshund). Tier B, where no pair is marked a risk: PKLR's Pug and Labrador Retriever changes, CYB5R3's threonine 202 change (one dog), EHBP1L1 (two Labrador
  Retriever littermates). What to know about them:
  - **All papers were read whole**, by four helpers that returned counts and quotes; every quote was then found character for character in the cached text by the note script and by `check quotes`. Three more helpers then held
    every row and note against its paper, and the faults they found were corrected before the checks (`dog/d19/fix1.py`). The worst were mine in the writing: a sentence that made the authors of the EHBP1L1 paper doubt the cause,
    where they doubt only the way it is passed on; two puppies put to sleep where the paper has three (F9, Newfoundland); two copies given to a brother whose count the paper does not state (ITGA2B); "no healthy dog was tested"
    where healthy dogs gave blood and only their letters go unreported (CYB5R3); and "has been described", said of all dogs where only the one study is known.
  - **The two F9 rows are on the X chromosome**, and their results are named as F8's and MTM1's are. The Hovawart change is one letter missing 73 letters before the gene's coding sequence; its row reads the genotypes `AC/AC`,
    `A/AC` and `A/A`. The authors assume that males recover at puberty, as men with such a change do, and say it remains to be seen; four of five sick males were put to sleep, so the text promises nothing.
  - **Sick dogs with one copy, or none.** CYB5R3's arginine 219 change: three sick Pit Bull Terriers had one copy and no second change was found; the one-copy text says so. SERPINE1: one of four sick English Springer Spaniels
    did not carry the change; the text for no copies says so. CYB5R3's isoleucine 194 change: one sick dog had it once with a second change in the gene, glycine 76 to serine at 10:22832963, which was seen in that dog alone and
    has no row.
  - **Counts that disagree inside a paper.** PKLR's Beagle change: the results give 39 anaemic Beagles with two copies, the abstract 35 % of 68, which fits about 24. The row is tier A on the results' sentence, its owner text
    gives no number, and the reason says why.
  - **Rows that rest on one dog or one litter.** PKLR's Schnauzer change is tier F on one dog: her blood's message of the gene lacked a coding piece and the shortened enzyme did almost no work; she carried two blood parasites
    when first seen, which the reason says. ITGA2B is tier F on one litter: the platelets of both dogs did not clump and showed none of the protein on their surface. The four tier B rows mark no pair a risk.
  - **Places.** All thirteen were held against CanFam3.1 and the codon the paper prints (`dog/places_d19.py`, `dog/d19/extra.py`, `dog/d19/pk.py`): each reference letter agrees and each protein change comes out as printed.
    Eight rows carry `position_from_codon` (the four PKLR rows, F9's Hovawart change, ITGA2B, SERPINE1, EHBP1L1): their papers print no place, or one on another assembly. Our copy of CYB5R3's coding sequence starts 20
    letters late, so its codons are counted from the papers' start. F9's Newfoundland insertion is written leftmost, two letters before the paper's place.
  - **Names that do not fit.** PKLR's Schnauzer change: OMIA lists c.975G>T; the paper prints only g.4978G>T and a stop TAA in the eighth coding piece, and exactly one G of that piece gives TAA in frame, c.973 at 7:42268906.
    CYB5R3's threonine 202 change: the paper's table prints the genome's letters as A>G and the cDNA's as A>C; only A>G gives alanine, and the row follows the genome. ITGA2B: the paper counts the protein without its first 31
    building blocks, so its codon 422 is codon 453 of the full protein. SERPINE1: the discussion calls the doubled letter an adenine where the printed protein change takes a G.
  - **Public dogs (file ERZ483497).** None of the 219 public dogs carries any of the thirteen changes. At FGA's place two Labradors (LR1030, LR390) carry another change, four letters long (15:52240693 CAATT>C), which the row does
    not read.
  - **F13A1 waits, no row.** The Black and Tan Coonhound's change (pmid-42184124, read whole) replaces six letters by four, 35:6230201 CGGGCC>TTGA, in one dog. A variant file writes such a change as several smaller ones, as the
    paper's own caller did, so a row keyed on the one-piece spelling would match no file. It waits with L2HGDH for a result that reads several places at once.
  - **Slips in the papers**, none changing a result: PKLR's paper counts three Pugs in its abstract and four in its results, and gives the Pug's age once as 8 and once as 11 months; the Schnauzer paper gives the loss of enzyme
    work as complete and as more than 95 %; the Pomeranian paper calls A to C a transition; the CYB5R3 cohort paper counts three sick dogs with one copy in its results and four in its discussion, and writes threonine 201 once;
    the Newfoundland paper gives factor IX's length as 459 where its own subtraction fits 452; the FGA paper's table of Dachshunds does not add up to 393; the EHBP1L1 paper's conclusions call its stop change "missense".
    Each stands in its note.

- **Fifteen more rows, 2027-01-02, the sixteenth batch**, which makes 150 rows, in four new sections and four older ones: illnesses of muscle and of skin. Tier F: LAMA2 (one Italian Greyhound), SGCA (Miniature Dachshund), LARGE1 (one
  Labrador Retriever family), MTM1's Boykin Spaniel change, SLC27A4 (Great Dane), PLEC (one Eurasier litter). Tier A: MTM1's Rottweiler change, GAA (Lapphunds), ABHD5 (one Golden Retriever family), UNC93B1 (German Shorthaired
  Pointer). Tier B, where no pair is marked a risk: DNM2 (one Border Collie and his litter), SGCD (one Lagotto Romagnolo), DSG1 (one Rottweiler), LAMA3 (one litter of Australian Cattle Dog crosses), LAMB3 (one Australian Shepherd
  litter). What to know about them:
  - **All papers were read whole**, by helpers that returned counts and quotes; every quote was then found character for character in the cached text by the note script and by `check quotes`. Two more helpers then held every row
    and note against its paper, and the faults they found were corrected before the checks: signs given to the wrong dogs, an age range too narrow, and dogs called healthy or of other breeds where the paper
    does not say so.
  - **The two MTM1 rows are on the X chromosome.** Their results are named as F8's are: only the ordinary version, both versions detected, only the changed version. The text for the last says that a male has one copy, which a file
    may write once or twice, and the text for both versions says that only a female can carry one of each and what that means for her sons.
  - **DNM2 acts with one copy** in the one family known, a Border Collie and the litter bred from him for research: all five dogs with one copy were ill (pmid-35244154#q6). One family, so the row is tier B and no pair is marked
    a risk; the one-copy text carries the finding and the advice, as SLC7A9's does.
  - **Rows that rest on one dog.** LAMA2 is tier F because the protein the gene makes was missing from the sick dog's muscle and its mother carried one copy. SGCD is tier B although its protein was missing too: in that group of
    illnesses the loss of one partner protein takes the others with it, no relative was tested, no dog with one copy is known and the dog came from a mating of close relatives. DSG1 is tier B: one dog, no family, no test of the
    protein. Each two-copy text says that one dog is little to go on.
  - **A sick dog without the change is said.** UNC93B1: one of 24 sick German Shorthaired Pointers had no copy (pmid-32028618#q2); the two-copy text counts 23 of 24.
  - **Dogs with two copies and no outward sign.** SGCA: two of the sick Miniature Dachshunds showed only a very high muscle enzyme in the blood (pmid-33407862#q7); the two-copy text says so and names the blood test.
  - **Changes that kill in the first weeks or months** (LARGE1, both MTM1, SLC27A4, LAMA3, LAMB3, PLEC): the text says a grown, healthy dog does not fit the picture and asks for the test to be repeated. Their use is the one-copy
    result, for breeding.
  - **Places.** All fifteen were held against CanFam3.1 and the codon the paper prints (`dog/places_d18.py`): each reference letter agrees and each protein change comes out as printed. Six papers print no place on CanFam3.1
    (DNM2, SGCD, MTM1's Rottweiler change, GAA, SLC27A4, PLEC); those rows carry `position_from_codon`. ABHD5's missing letters are written leftmost, two letters before the paper's first.
  - **Names the papers print that do not fit.** MTM1's Boykin Spaniel paper prints c.1467C>T and p.Arg512X beside its place; the two do not fit each other, and the place turns codon 461 into a stop. LAMA3's paper prints c.8615T>A
    beside aspartate 2867, which is letter 8600. PLEC's paper prints no name; its count of 1,315 building blocks left fits the place on a transcript five building blocks longer. SLC27A4's paper numbers the change within the gene
    only. Each row follows the place and says so.
  - **Public dogs (file ERZ483497).** None of the 219 public dogs carries a change at any of the fifteen places.
  - **Left out, with the reason.** KRT1's three missing letters (pmid-36251712, read whole): the change arose new in one Chinese Shar-Pei puppy, with neither parent carrying it, so as with ASPRV1 and KCNQ1 a result would tell an
    owner nothing a second dog has shown.
  - **Slips in the papers**, none changing a result: LAMA2's methods list 13 healthy dogs where its results count 14; SGCA's methods count six more sick dogs and its results five; MTM1's Rottweiler paper counts 14 dogs with DNA in
    one place and 15 in another; the Boykin Spaniel paper says 17 more dogs were tested and lists 16; UNC93B1's methods count 55 healthy Vizslas and its table 56; LAMA3's abstract says a puppy died at one month and its text at
    two; SLC27A4's abstract puts the signal at another spot on the chromosome than its results. Each stands in its note.

- **Fifteen more rows, 2027-01-01, the fifteenth batch**, which makes 135 rows, in five new sections and five older ones. Tier F: SNX14 (one Vizsla litter), PKP1 (one Chesapeake Bay Retriever family). Tier A: SEL1L (Finnish
  Hound), VLDLR (Eurasier), SCN8A (Alpine Dachsbracke), NAPEPLD's Leonberger change, LAMP3 (Airedale Terrier), SAG (Basenji), IFT122 (Lapponian Herder), YARS2 (Belgian Shepherd). Tier B, where no pair is marked a risk: PLA2G6
  (Papillon), NAPEPLD's Rottweiler change, HES7 (one Miniature Schnauzer litter), SLC7A9 (one Miniature Pinscher family), P3H2 (Norwegian Lundehund). What to know about them:
  - **All papers were read whole**, by helpers that returned counts and quotes; every quote was then found character for character in the cached text by the note script and by `check quotes`.
  - **Healthy dogs with two copies are said where the paper has them.** NAPEPLD in Leonbergers: 6 of 574 dogs with no nerve trouble by eight years (pmid-29643404#q2). LAMP3: one healthy mother of six years (pmid-32150563#q3).
    SAG: one dog with healthy eyes at 6.4 years, and two sick dogs with none of the change (pmid-24019744#q1, #q2). Each two-copy text gives these counts.
  - **P3H2 (the paper's LEPREL1) is written to say what it does not show.** All 15 sick Lundehunds had two copies and so did 7 of 15 healthy ones (pmid-27485430#q1), so the pair does not tell a sick dog from a healthy one, and
    the row says so in plain words. It is tier B; tier D is kept for a later study that contradicts an earlier one.
  - **Changes that kill at birth or in the first weeks** (HES7, LAMP3, SEL1L, SNX14, SCN8A, PKP1, YARS2, PLA2G6): the two-copy text says a grown, healthy dog does not fit the picture and asks for the test to be repeated. Their use
    is the one-copy result, for breeding.
  - **SLC7A9 acts with one copy** in the one family known: all eight dogs with one copy leaked cystine and four formed stones (pmid-24001348#q9). One family, so the row is tier B and no pair is marked a risk; the one-copy text
    carries the finding and the advice. The paper already had a note; it gained a second reading, quotes q6 to q16.
  - **Places.** All fifteen were held against CanFam3.1 and the codon the paper prints (`dog/places_d17.py`): each reference letter agrees and each protein change comes out as printed. Two differences in naming, neither a fault:
    NAPEPLD's added letter is printed by the paper at 16987327 and written here leftmost, at 16987323, after a run of C; SAG's paper names its stop codon 405 where its own figure counts 406.
  - **Public dogs (file ERZ483497).** One Eurasier (EU008) carries VLDLR's missing letter twice and another (EU035) once; one Leonberger (LB1919) carries NAPEPLD's Leonberger change twice; two Malinois (MA008, MA094) carry YARS2's
    change once. These are most likely dogs of the papers' own laboratories, which is not confirmed. A page of public dogs can show a carrier's result at these three places. At HES7's place 12 dogs could not be read, at
    NAPEPLD's Leonberger place 26; no other public dog has a change at the fifteen places.
  - **Left out, with the reason.** MFN2's three-letter deletion (pmid-21643798, read whole): known from a research colony of no named breed, in puppies that die at birth, so no pet dog is expected to carry it. KCNQ1's change
    (pmid-25779927, read whole): it arose new in one English Springer Spaniel mother and is known from her one litter, all of whose carriers are dead; as with ASPRV1, a result would tell an owner nothing a second family has shown.
    The paper numbers it T377K, the scout's table T257K on another transcript.
  - **Slips in the papers**, none changing a result: SEL1L's paper says cytosine to thymine beside c.1972T>C; PLA2G6's table prints the protein change turned round and a legend prints residue 526; SAG's paper says tyrosine to
    cysteine for thymine to cytosine; P3H2's abstract names the pair A/A for a C>G change and its text counts 17 sick dogs where the table has 15; YARS2's paper prints A>G once for G>A; HES7's discussion counts three dogs with one
    copy where its results list four; PKP1's paper says 19 dogs were tested where its list adds up to 17. Each stands in its note.

- **Seven more rows, 2027-01-01, the fourteenth batch**, which makes 120 rows, in five new sections and two older ones. Tier F: CARD9 (Miniature Schnauzer), ARHGEF10 (Leonberger, Saint Bernard). Tier A: COL11A1
  (Old English Sheepdog). Tier B, where no pair is marked a risk: AMPD2 (two Cirneco dell'Etna brothers), CLCN1 (two related French Bulldogs), CASR and ALOXE3 (one dog each). What to know about them:
  - **All papers were read whole**, by helpers that returned counts and quotes; every quote was then found character for character in the cached text by the note script and by `check quotes`.
  - **COL11A1 is the module's first change marked a risk on one copy with healthy carriers known.** Of 20 dogs with one copy, 14 had an eye fault and six had healthy eyes, all examined under three years; four more healthy dogs with one
    copy stand in a second group (pmid-38153936#q3, #q4). The one-copy text gives those counts and says the study cannot say how many stay well.
  - **ARHGEF10's one copy is neutral.** 21.8 % of sick and 14.9 % of healthy Leonbergers had one copy, and the authors leave open whether it adds risk (pmid-25275565#q3); the text gives both figures.
  - **CARD9:** the paper's methods name one dog with two copies that was well, and its discussion says all such dogs fell ill (pmid-38710903#q8); the text says one was well and that the share is not known.
  - **CLCN1's French Bulldog change:** the paper never showed that the muscles stay tense (pmid-38473107#q6), so the section is named by the signs seen, and the text says what was not tested.
  - **Public dogs (file ERZ483497).** No dog of the 219 shows a change at any of the seven places; at CARD9 eleven dogs and at ARHGEF10 five could not be read there, so for those dogs it is unknown.
  - **ARHGEF10 on the newest assembly.** The stretch runs the other way on ROS_Cfam_1.0, so the export writes the deletion there as 16:61913278 CGCTCACCGTG>C, the same ten letters read from the other strand. The allele check
    cannot read such a place and says so (unknown, with the two coat places that were unread before): 117 computed, 3 unread.
  - **Left out, with the reason.** ASPRV1's change (pmid-28249031) arose new in one German Shepherd Dog with one copy: as with COL6A3 c.6210+1G>A, a result would tell an owner nothing a second dog has shown. The public dog
    DS043 carries one copy there; it is most likely the paper's own dog, which is not confirmed. ADAMTS3's change in Norwich Terriers (pmid-31095560, read whole): the paper says the stretch of the gene that holds it is missing from
    CanFam3.1, so the place in the scout's table cannot be held against the assembly, and the paper shows a raised risk with two healthy dogs carrying the pair, not a settled illness.
  - **Slips in the papers**, none changing a result: COL11A1's paper writes the coding letter as c.1775 and as c.4775; ALOXE3's figure legend says glycine 480 for 460; CASR's abstract counts wolves as dogs and calls a hormone raised
    whose values lie in the normal range; AMPD2's paper says about 50 amino acids are lost where the shift at 711 of 826 loses about 100. Each stands in its note.

- **Five more rows, 2026-12-30, the thirteenth batch**, which makes 113 rows, in two new sections and one older one. Tier F: COL6A3's deletion (two American Staffordshire Terriers). Tier A: COL6A1, CARMIL2, CDH23.
  Tier B: COL6A3's early stop found in one litter of Labradors, where no pair is marked a risk. What to know about them:
  - **All five papers were read whole.**
  - **COL6A3's deletion** is marked a risk on two littermates, because the protein was shown missing from their muscle; nobody else of the family was tested, so its one-copy text says the effect is not known from the study.
  - **CARMIL2**: three sick dogs with two copies, and the study does not say how many dogs with the pair stay well; the text says so.
  - **A real dog carries two copies:** LN048 of the public file ERZ483497 at COL6A1. CK023 has one copy at CARMIL2. None of the 219 public dogs has a change at the other three places (the lookup for COL6A3's early stop failed once and answered on the second try).
  - **Left out, with the reason.** COL6A3 c.6210+1G>A and COL5A1 c.3038del were each found as a single copy in one sick dog, a new change in that dog (pmid-32439203, pmid-31546637): a result for them would tell an
    owner nothing a second dog has shown. CNP's Weimaraner change (pmid-38397235, two dogs) has no section that names its illness rightly yet. AKNA's deletion reads codon 904 on the assembly where the paper prints 906.

- **Seven more rows, 2026-12-30, the twelfth batch**, which makes 108 rows, in five new sections and one older one. Tier F: COL7A1. Tier A: ALPL, ANLN, AGRN, ARSB's Miniature Pinscher change. Tier B: ARSB's change
  found in one Great Dane, and CLN6's found in two Australian Shepherds, where no pair is marked a risk. What to know about them:
  - **All seven papers were read whole.**
  - **AGRN**: of 31 Dobermans with two copies 28 were sick, and 34 of 1,047 Dobermans of unknown health had two copies (pmid-42650767#q3, #q5); the text says that how many fall ill is not known.
  - **CLN6**: no healthy Australian Shepherd of 637 had even one copy, and other sick dogs of the breed had none (pmid-21234413#q2, #q4), so the one-copy text says its effect is not known.
  - **ARSB's Miniature Pinscher change**: the paper counts 18 dogs with two copies over 17 years and does not say that each was sick.
  - **Three are in the survey** (ALPL, ANLN, COL7A1), none with a dog carrying two copies.
  - **Real dogs:** DO242 of the public file has one copy at AGRN. None of the 219 public dogs has a change at the other places; at ANLN and COL7A1 the file lists the place and every dog read has none.
  - **CYB5R3 (blue gums, Pit Bull Terriers) waits, no row.** The assembly's one transcript of the gene is not whole (883 coding letters), and the scout's place reads codon 212 on it where the paper prints 219.

- **Nine more rows, 2026-12-30, the eleventh batch**, which makes 101 rows, in four new sections and three older ones. Tier F: CNGA3's two changes, BIN1, CCDC39. Tier S: CNTNAP1. Tier A: ATG4D, CAPN1, COL9A3, ALDH5A1.
  What to know about them:
  - **All eight papers were read whole.** They came by `curate fetch` from the part of the scout's table that rests on OMIA alone.
  - **A sick dog of a study is in the public file.** SL006 of ERZ483497 has two copies at ALDH5A1, and the paper's own table names a dog SL006, a male Saluki from Germany put to sleep at four months (pmid-32887425).
    LR494 and LR753 have two copies at ATG4D, and GR0859 one copy at CNTNAP1. None of the 219 public dogs has a change at the other six places.
  - **CNGA3**: one German Shepherd is described for the first change, and the number of sick Labradors for the second is in an earlier paper that was not read (pmid-26407004#q7). Both are tier F on tests of the channel in
    cells, and both texts say how few dogs are known. The survey met no dog with the German Shepherd's change among a million.
  - **CNTNAP1 is not sure in every dog.** In Leonbergers, Saint Bernards and Labradors no dog known to be healthy had two copies, yet nine dogs with no health record did, and the change is common in English Bulldogs
    and Irish Terriers, where the authors say it may not be harmful (pmid-33261176#q8). The text for two copies says so. It carries no `breed_limited` flag.
  - **ATG4D**: three of 25 dogs with two copies had no clear signs, the oldest at seven years (pmid-25875846#q6, #q10); the text says so.
  - **BIN1**: the change sits two letters before a coding piece, so no codon checks it; the place is the survey's, and the letter and strand agree with the paper's IVS10-2A>G.
  - **Five are in the survey** (CAPN1, CCDC39, ATG4D, BIN1, CNGA3's first), none with a dog carrying two copies.
  - **BBS4 (Puli, sight loss with overweight) waits, no row.** The paper prints lysine 20 to a stop (pmid-28533336, read whole) and no place. The scout's place, 30:36063748 A>T, reads lysine 26 to a stop on the assembly's
    one transcript, where codon 20 is an alanine. The two may be one change numbered on two transcripts; nothing held here shows it.

- **Eight more rows, 2026-12-30, the tenth batch**, which makes 92 rows, in five new sections and one older one. Tier S: ABCC9. Tier A: COLQ, SERPINH1, ACADVL, ADAMTS2's deletion, ADAMTS20. Tier B: ADAMTS2's two changes
  found in one dog each (Doberman Pinscher, Catahoula Leopard Dog), where no pair is marked a risk. What to know about them:
  - **All seven papers were read whole.** They came by `curate fetch` from the part of the scout's table that rests on OMIA alone.
  - **Six of the eight are not in the survey**, so their places are the papers' own or worked out from the codon; SERPINH1 and ADAMTS20 are in it, with no dog carrying two copies.
  - **COLQ**: the assembly's annotation joins the gene to its neighbour, so the codon's number there is 921 and not the paper's 337; the letters and the amino acids agree.
  - **SERPINH1**: the paper's abstract prints c.977C>T and its Results c.977T>C. The Results are right. It changes no result.
  - **ADAMTS2's deletion**: eleven dogs with two copies were found and six are described; the paper does not say how the other five fared.
  - **A real dog carries two copies:** JT007 of the public file ERZ483497 at ACADVL, by its name a German Hunting Terrier. DH126 has one copy at SERPINH1 and AU178 one at ADAMTS2's Catahoula change.
  - **ABCB4 (gallbladder, Shetland Sheepdogs) has no row, and the two papers disagree.** The first (pmid-20598156, read whole) found one copy in 14 of 15 sick Shetland Sheepdogs and in one of 21 healthy ones. The second
    (pmid-24760133, abstract only) found it in 4 of 8 sick and 9 of 12 healthy Shetland Sheepdogs, and in 23 of 37 healthy dogs of other breeds, and no link. None of the 219 public dogs has a change at the scout's place, 14:13584928,
    which does not fit a change that six healthy dogs in ten carry: the two papers may not have read the same thing. No row until that is understood.

- **Five more rows, 2026-12-30, the ninth batch**, which makes 84 rows. Tier F: GUSB, HCRTR2 (Labrador). Tier S: CLN8. Tier A: TPO, RHO. Each has one dog with two copies in the survey. What to know about them:
  - **Four of the five rest on abstracts** (GUSB, TPO and HCRTR2 wholly, CLN8 for its first paper): the publishers' pages refused the headless browser. RHO was read whole on PubMed Central.
  - **HCRTR2**: neither abstract prints the letters. That this place is the Labrador's change rests on the survey and OMIA. The Doberman's change, a long piece of DNA put in, is not read.
  - **RHO is the one where a single copy is marked as risk.** The survey's two dogs with one copy were not yet judged ("Pending").
  - **GUSB**: the survey's one dog with two copies was ill and put to sleep young, and had no German Shepherd in its descent (Supplementary Table 4).
  - **No real dog shows them:** none of the 219 public dogs (ERZ483497) has a change at any of the five places.
  - **VWF 27:38868880 CT>C (Shetland Sheepdog) waits**: the papers found on the breed (26347307, 15368744) are case reports that name no change.

- **Nine more rows, 2026-12-29, the eighth batch**, which makes 79 rows. Tier F: PIGN. Tier S: MKLN1, RAB24. Tier A: BBS2, MOCOS, FNIP2, TECPR2, PTPRQ, SLC3A1's Newfoundland change. Each has one dog with
  two copies in the survey. What to know about them:
  - **L2HGDH waits, no row.** The change is two letters, 8:26723472 A>G and 8:26723470 G>A, always seen together; the paper says that both together do the harm, or the second alone (pmid-17475916#q4). It needs a result that
    reads both places at once, or evidence on the second alone. The survey's one-piece spelling, GAA>AAG, matches few files.
  - **PTPRQ rests on one puppy**, deaf in one ear only. **MOCOS**: the paper prints a place that is not this base on CanFam3.1. **FNIP2** does not speak for Chow Chows.
  - **SLC3A1 (Newfoundland)** is not marked for males alone: females with two copies leak cystine too, though only males were blocked by stones.
  - **Two real dogs carry two copies** in the public file ERZ483497: BT012 at MKLN1 and PE002 at TECPR2. The other places of this batch have no change in that file.

- **Seven more rows, 2026-12-29, the seventh batch**, which makes 70 rows. Tier F: LGI2, NME5. Tier S: MFSD8, SBF2. Tier A: SLC5A5, BEST1's second change, CNGB1. Each place gives the
  change its paper prints. SLC5A5's paper and two of MFSD8's three rest on abstracts; BEST1's was read whole on PMC through the headless browser.
  - SLC5A5 is one sick dog tested and eight healthy relatives.
  - LGI2 stays neutral for one copy, and the text says that now and then such a puppy has seizures too.
  - CNGB1 exchanges three letters for eight. A caller that writes it in two pieces will not match the row.
  - None of the seven is in the survey's follow-up table, so nothing is known of its dogs with two copies.
  - **RASGRP2 waits** (18:52417310 CCTT>C in the Basset Hound, 18:52417255 G>GA in the American Eskimo Dog): the abstract of pmid-17656327 gives no count and does not say which breed has which
    change; sciencedirect.com answered the headless browser with an error page, and pmid-27037855, on one bleeding puppy, is an abstract.
  - None of the seven has been run on a real dog.

- **Eight more rows, 2026-12-29, the sixth batch**, which makes 63 rows. Tier F: PFKM's Spaniel stop. Tier S: VPS13B, RAB3GAP1, GJA9, FAM83G. Tier A: SCARF2,
  PFKM's Wachtelhund change, MYO7A. Each place gives the change its paper prints when the gene is translated on CanFam3.1. RAB3GAP1's first paper and PFKM's rest on abstracts;
  MYO7A's was read whole on PMC through the headless browser.
  - GJA9 marks one copy as a risk: the illness needs only one, and 110 of 137 dogs with the change showed it. Half of the sick Leonbergers have neither known change.
  - PFKM's Wachtelhund change is not in the survey, so nothing counts it outside its breed. A woman with the same change in two copies has the same enzyme missing.
  - The survey followed up one dog with two copies of PFKM's Spaniel stop and marks it pending. That is unknown, not a well dog.
  - SCARF2 rests on six dogs of one breed. The paper counts on a shorter transcript (serine 289, here 625).
  - None of the eight has been run on a real dog.

- **Ten more rows, 2026-12-29, the fifth batch**, which makes 55 rows. Tier F: ITGA10, ADAMTSL2, RBP4, NDRG1. Tier S: CLN5, LOXHD1. Tier A: F8, ATP13A2,
  FAM20C, FERMT3. The first papers on F8 and CLN5 are held as abstracts.
  - Each place gives the change its paper prints when the gene is translated on CanFam3.1. F8's first paper counts from the finished protein (548 is 567),
    FAM20C's from a start 87 amino acids later (300 is 387), and CLN5's first abstract is one off (206 is 207). ADAMTSL2's paper writes c.660 where the letter is
    c.661. FERMT3's paper was read through the university library.
  - F8: every dog described was ill, but nobody counts well dogs, so tier A.
  - LOXHD1's second set is four owners' word on the hearing of their dogs.
  - RBP4: 17 of 18 puppies with two copies had small eyes when the mother had two copies, and none of nine when she had one.
  - NDRG1: the sick dogs of the 1970s come from the same breed and region, so they are not counted as an independent set.
  - None of the ten has been run on a real dog.

- **Eight more rows, 2026-12-29, the fourth batch**, which makes 45 rows. Tier F: CAT, ANO6, P2RY12, ADAMTS10, IQCB1, PDE6A, CHRNE (Jack
  Russell Terrier). Tier B: KLKB1, one dog. ANO6, P2RY12, IQCB1 and CHRNE rest on abstracts for the change itself, and none of those abstracts
  counts dogs by their copies.
  - Each place gives the change its paper prints when the gene is translated on CanFam3.1, but two: KLKB1's abstract names only the exon
    and the part of the protein, which fit, and ANO6's says only that a splice site is changed, which the place is.
  - The survey prints IQCB1's added letter as the gene reads it (C). The gene runs on the reverse strand, so the row is T>TG.
  - ADAMTS10's second study is of the same illness in dogs bred for research, so it is not counted as an independent set.
  - P2RY12 marks one copy as a risk: one dog with one copy bled after surgery, and her platelets failed the test. A sire with two
    copies was not known to bleed. The text says both.
  - CHRNE: the survey met no dog with two copies, so the text asks for a second test when a grown, strong dog reads so.

- **Eight more rows, 2026-12-29, the third batch**, which makes 37 rows. Tier F: GDNF. Tier S: KCNJ10. Tier A: SUV39H2, VPS11, TTC8, ADAMTS17's
  six-letter deletion, COL11A2, SLC3A1. ADAMTS17's paper is held as an abstract; the others were read whole.
  - Each place gives the change its paper prints when the gene is translated on CanFam3.1. GDNF lies in no gene that makes a
    protein, so there only the reference letter could be checked.
  - The survey's fourth table lists each followed-up dog. A dog marked pending is unknown, not well: GDNF is two clear dogs and one
    pending, SUV39H2 one pending. The proportions printed beside them (0 %) count pending dogs as if they were well.
  - GDNF: the two clear dogs are of other breeds than the four in the first paper, and one was 11 years old. The row's text says so. Its tier
    rests on GDNF being less active in two sick dogs and on what binds at the letter; a test in cultured cells showed no difference.
  - SLC3A1 marks one copy as a risk too, for males. A later family (pmid-41600767, found by the reviewer) had high cystine or a
    stone in three males with one copy and in none of five females. How many dogs with one copy form stones is not known.
  - COL11A2 is neutral at every genotype: it is a matter of build. A change in LTA travels with it.
  - TTC8 explains 22 of 29 sick Golden Retrievers, so no copies is not a clear result, and the text says so.
  - None of the eight has been run on a real dog.

- **Nine more illness rows, 2026-12-29**, which makes 29 rows. Tier F: SLC37A2, CUBN. Tier S: PNPLA1, NIPAL4. Tier A: VWF, SLC4A3,
  AMHR2, ENAM's P239L, TUBB1. PNPLA1, TUBB1 and the test paper on VWF are held as abstracts.
  - **NIPAL4's place is printed twice in its paper, 100 letters apart.** The abstract says 4:52737379 and the text 4:52737279. The
    deleted C of the gene is a G on the forward strand, which CanFam3.1 has at the second place and not at the first (a T).
    The row is 4:52737277 TG>T, the leftmost spelling. The survey and one line of the scout's table follow the abstract.
  - VWF marks one copy as a risk too, on one breed; other breeds are described as needing two.
  - CUBN travels with a second change, in MRC1, in the first study. A second study (pmid-23746554) found little of CUBN's own
    protein in sick dogs, which speaks for CUBN and raised the row from tier A to F on the reviewer's reading.
  - PNPLA1 exchanges three letters for eight. A caller that writes it in two pieces will not match the row.
  - TUBB1 is neutral at every genotype: all 20 dogs of its study were healthy.
  - AMHR2 matters only in males, and the row says so, because the module does not read a dog's sex.
  - Where the gene models count differently: AMHR2's stop is at letter 262, the paper's 241; CUBN's change at residue 2749, the
    paper's 2798; SLC4A3's at 859, the paper's 868, with the stop one residue further on than printed.
  - None of the nine has been run on a real dog.

- **Ten illness rows, 2026-12-29**, which makes twenty rows. Tier F: ABCA4, ADAMTS17, ARSG, F7. Tier S: SOD1, PRCD, BEST1.
  Tier A: DNM1, NECAP1, MTBP. Each count of dogs was read from the survey's own table, and each place gives the change its
  paper prints when the gene is translated on CanFam3.1. Four first papers that `curate fetch` served as abstracts were read
  whole on PMC through the headless browser. DNM1, ADAMTS17 and F7 rest on abstracts.
  - SOD1 is a risk and not a diagnosis: 148 of 437 dogs without the illness had two copies too.
  - MTBP marks one copy as a risk as well, and travels in step with a duplication that may be the real cause.
  - NECAP1 rests on one litter.
  - None of the ten has been run on a real dog.

- **Five coat rows, 2026-12-25**, which makes ten rows across six genes. Brown is three changes in TYRP1 (tier A),
  solid black is CBD103 (tier F) and red to yellow is MC1R (tier S). Each position was checked by translating the
  gene on CanFam3.1, and each gives the change its paper prints. The indel rows are all in the spelling a caller
  writes (`check indels`, exit 0). The three primary papers are held as abstracts only, so no breed is named for
  the brown rows and no number of dogs for the solid-black row; the rows say so to the reader.

- **The requirements are written, 2026-12-24**, against the ladder of `docs/NON_HUMAN_MODULES.md` rather than
  copied from a human module. They say what the module reports, that the breed and the number of dogs go in
  every row, that no frequency word and no score can be supported for this species, that positions come from the
  paper on CanFam3.1, and that the chromosome limit is a limit of the tool rather than a judgement about the
  evidence.
- **The module folder exists** with an empty seed, which is correct here: no dog module has been published by
  anyone, so there is no spec to pull and no panel to freeze.

- **Five rows across four genes, 2026-12-24.** Urate stones (SLC2A9, tier S), the drug-sensitivity deletion
  (ABCB1, tier F), and three changes in PDE6B: the Irish Setter blindness (tier F) and two more at tier B. Every
  position stands on bases the lead read from CanFam3.1, and every row names two papers, one for the evidence
  and one for the position.

  **The drug row is the one to read twice.** Its dose depends on the drug: one copy behaved like none for the
  wormer and the sedative, and one copy was already enough for the cancer drug, so the row says that rather than
  calling one copy a carrier. It was also keyed three bases wrong until the scout checked it against a real
  file; an indel row now takes the spelling a caller writes.

  **Two defaults in this module were human and are not any more:** the build it was scaffolded with, and the
  significance bars. A third, the European-ancestry check answering "unknown" for a dog, is the lead's to fix
  upstream.

- **Test genomes, and how to read them without downloading them (scout, 2026-12-24).**
  - **Dogs, CanFam3.1:** the public variant file of 219 dogs is EVA project PRJEB24066, analysis ERZ483497. It is
    53 GB with a tabix index. Its carriers at our sites: one copy at SLC2A9 in a Black Russian Terrier, a Weimaraner
    and a Chinese indigenous dog. None carries two copies, none carries ABCB1, none carries the PDE6B changes.
  - **Readers:** `tbi_range.py` reads chosen positions from that file by HTTP byte range, because a tabix seek
    fails through the cluster proxy. `bai_range.py` does the same for an indexed BAM, such as the Collie CL013
    (ERR2759436, no copies at ABCB1 or SLC2A9). Both scripts are in the scout's tools folder, outside the clone.
  - **Dogs that should test positive exist only as raw reads:** Dalmatians SRR5161902 and SRR7120157, and Collies
    SRR5190659 to SRR5190663.
  - **Cats, F.catus_Fca126_mat1.0 (the build D44 picks):** one VCF per Russian Blue cat in ENA project PRJEB87525,
    analysis ERZ25073591.

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported, never how large its effect is. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| F | The strongest: the change was shown to do something in the body, for example a protein that is missing or does not work, and it goes with the trait in the dogs studied. |
| S | The change goes with the trait in the dogs of one study, counted one by one, and again in a second, separate group of dogs. |
| A | One study counted how many dogs with and without the trait carry the change, and no second group has been studied. |
| B | The weakest that is shown: seen in one animal or one litter, or a link without counts of dogs, or a comparison between breeds, where the breed itself could be the reason. |
| D | Contradicted: a later study found the change in many dogs without the trait, or did not find it in dogs with the trait. No result in this module has this letter yet. |
