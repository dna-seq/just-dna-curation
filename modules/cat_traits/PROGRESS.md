# Cat traits: curation progress

The curator's order of work for this module, and why that order.

## Next

- **The pilot's seven rows are on main (702e17bc4, 2026-12-28)**; the lead's export fix (3a6a8d627) writes 21 variant
  lines from them, so the module seat builds the first version for a run on real cats. All checks passed: quotes, indels, alleles,
  reader and every other row rule. The rows, illness first, on the model-reviewer's advice (655596504):
  - PKD1 kidney cysts, tier S (Lyons 2004, with Shitamori 2023's 1,281 Tokyo cats as the second set);
  - MYBPC3 heart muscle in Maine Coons (A31P), tier A (Godiksen 2011's 332 cats; two copies 21.6 times the odds);
  - MYBPC3 heart muscle in Ragdolls (R820W), tier A (Borgeat 2014's 236 cats); codon 819 in Felis_catus_9.0's numbering;
  - ABCB1 poisoning by parasite medicines, tier S (Mealey 2021 and 2024);
  - F11 bleeding from low factor XI in Maine Coons, tier F (the 2022 paper's family and protein test);
  - LPAR6 Cornish Rex curl, tier A, the visible contrast.
  - SLC7A9 cystine bladder stones (V294E), tier A (Mizukami 2016: three affected cats with two copies, none of 150
    healthy cats), added the same night; its two single-cat changes, D236N and T392M, written 2026-12-28 at tier A, one
    cat each, which their conclusions say; both codons confirmed on XM_003997953.4.
- **Long hair, FGF5, four rows written 2026-12-28** from Kehler 2007's full text (the PMC author manuscript, through the
  headless browser): Mutations 2, 3 and 4 tier S, Mutation 1 (Ragdolls only) tier A. All four places confirmed by
  translating FGF5 on Felis_catus_9.0 (NM_001114546.1). The survey's S2 place for Mutation 3 is in the intron; the row
  takes c.474 from the codon. Mutation 3 must come out on Fca126 as `GA>T` (the lead's export check). Known limit: a cat
  with Mutation 3 on one copy and Mutation 4 on the other has two alternative versions at one place, which the Mutation 3
  row's pair does not name, so it may read unknown there; the Mutation 4 row reads it as one copy. The README needs a
  heritability line for the new section (the module seat's).
- **Anaemia from pyruvate kinase deficiency, PKLR, one row written 2026-12-28, tier S.** The change (c.693+304G>A, the
  survey's c.707-53, F1:70310110) is Grahn 2012's, which shows the broken RNA in carriers but genotypes no sick cats; the
  counted cats are Barrs 2009 (60 Australian Abyssinians and Somalis, blood counts by genotype) and Kohn 2008 (25
  European cats with two copies followed). Both used the Pennsylvania laboratory's test, named by the 13-letter loss; the
  tie to the intronic letter is Grahn's naming of the Australian frequencies. Dose read carefully: two copies is the risk,
  illness varies a great deal (11 of 25 showed nothing), and outside the Abyssinian and Somali no vet has confirmed it, so
  the row is breed-limited and the conclusion says so. The place was counted on XM_023247386.1 from both ends of the intron.
- **SLC3A1 R448W, one row written 2026-12-28, tier A** (Mizukami 2015: one kitten with two copies, no other cat tested
  carrying it; the same change causes cystinuria in people). No survey line; the place comes from codon 448 on
  XM_003983937.5 (the other transcript numbers differently).
- **Late blindness, CEP290, one row written 2026-12-28, tier S** (Menotti-Raymond 2007, abstract only, with the masked eye
  examinations of Menotti-Raymond 2010: 27 of 27 matched). Felis_catus_9.0 carries the blindness letter itself, so the
  row's reference C is the risk version (C/C risk); counted on NM_001101658.1, intron 50 +9.
- **Five more illness rows written 2026-12-28**, all recessive, all counted on Felis_catus_9.0's own annotation:
  - COLQ C397Y, tier F: weak muscles from kittenhood in Sphynx and Devon Rex (Abitbol 2015);
  - CLCN1 c.1930+1G>T, tier F: stiff muscles that relax slowly, in cats of no breed (Gandolfi 2014; the 2022 survey's one
    cat with two copies had the same signs);
  - WNK4 Q967*, tier A: attacks of weakness from low potassium in Burmese, treatable (Gandolfi 2012);
  - AIPL1 R193*, tier A: early blindness in Persians (Lyons 2016);
  - KIF3B A334T, tier A: early blindness in Bengals (Cogné 2020, its article through the headless browser and its counts from
    the supplement). Of 195 cats read, only two had two copies, both blind, which the text says; the course comes from Ofri
    2015.
- **Three more the same night:**
  - TRPV4 V342F, tier F: folded ears and joint disease in Scottish Folds (Gandolfi 2016). One copy is marked risk; three
    later sets of one-copy cats say how much it varies. The 2022 survey's place for it is wrong, so the place is the codon's.
  - F12 c.1631G>C, tier F, and F12 c.1321delC, tier B: low clotting factor XII. Every result is neutral, because no cat bled;
    the rows exist so that a long clotting test before surgery is not misread.
- **Blood type, four CMAH rows written the same night**, to be read together:
  - c.268T>A, tier S: the common type B change (Kehl 2018; Omi 2016 is the independent set). The newest assembly carries it.
  - c.179G>T, tier A: type B in Turkish breeds. No independent set has a cat with two copies; one later cat typed unclearly.
  - c.1322delT, tier A: type B in Ragdolls.
  - c.364C>T, tier S: type AB in Ragdolls (Gandolfi 2016). One copy is not settled, and the text says so.
  - Every result is neutral, since a blood type is no illness; the text and the section title name the transfusion and the
    kittens (the model-reviewer, 655921338). One copy each of two changes could give type B or AB, if they sit on different
    copies of the gene, which a genotype does not show.
- The README needs a heritability line for each of the seven new sections (the module seat's; wording sent). Done in 0.1.3.
- **Storage diseases of kittens, ten rows written 2026-12-29**, in three sections:
  - Fatal brain disease: GLB1 R483P, tier F, read in full on PMC (377 cats counted); HEXB Burmese deletion, F; HEXB Japanese stop,
    S; HEXB Korat deletion, A; GM2A deletion, B and neutral, since the abstract gives no count and no test of the protein.
  - Niemann-Pick disease: NPC1 C955S, A (52 colony cats counted in a later paper, read in full); NPC2 c.82+5G>A, F (one litter).
  - Bones, joints and eyes: ARSB L476P, F; GUSB E351K, F; IDUA deletion, F.
  - Eight of the ten primary papers are held as abstracts: seven publishers' pages refused the headless browser, and
    PMC's scan of the Korat paper gave no PDF (each note says which).
  - **The 2022 survey never tested the Korat deletion.** The scout's table gives it 11,001/0/0, which is GM2A's count.
  - The survey's S2 Table prints the two ARSB places under each other's names; its S3 Table and main text agree with each other.
  - No row, each resting on one sick cat or one line of cats: NPC1 H441P (28233346), NPC2 V126M (37458497), GUSB S475A with
    R476W (26118695), SMPD1 W339* (32347185), HEXB 25-letter inversion (15081585). The last is the best of them for a later round.
  - The model-reviewer cleared the texts for a test build (655950005); GM2A and ARSB reworded on their points.
  - The README needs a heritability line for each of the three sections (the module seat's; wording sent).
- **ABCB1 labels** now read "ABCB1 deletion: N copies", the heading carrying the medicine context (the reviewer, 655774505).
- **Order of work from 2026-12-28 (Anton through the lead, 655721183):** cats and dogs up to a build on real animals,
  one module at a time. **Next cat round:** what is left of
  `scout/leads/rm48-cat-candidates.tsv` after the storage diseases, illness first. UROS c.140C>T and ARSB D520N get no row alone: the 2022 survey found both
  harmless by themselves. Deferred on the reviewer's advice: the places with disputed coordinates.
- **Dogs after this round** (the scout, 655723604): `scout/leads/rm48-dog-candidates.tsv`, 416 ready; start with the 84
  where the large survey found a dog with two copies (SOD1, PRCD, SLC2A9, DNM1, ABCB1 first). A row resting on OMIA
  alone needs its paper's abstract read first. The dog module's own PROGRESS.md takes this line when work starts.
- **Positions:** the 2022 survey's S2 Table (pmid-35709088, cached as `supp-s002`) places most surveyed changes on FelCat9;
  for a gene on the reverse strand it prints the gene's letters. `curator-scripts/cat/codon.py` translates a gene from
  the assembly's own annotation to confirm a codon's place. Counts from the survey's S3 Table are our arithmetic, never
  quoted as the paper's.

## Done

- **Vocabulary and twelve corpus notes, 2026-12-28.** Five sections, all unweighted; the non-human ladder of tiers;
  `rows_genome_build` Felis_catus_9.0.

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported, never how large its effect is. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| F | The strongest: the change was shown to do something in the body, for example a protein that is missing or does not work, and it goes with the trait in the cats studied. |
| S | The change goes with the trait in the cats of one study, counted one by one, and again in a second, separate group of cats. |
| A | One study counted how many cats with and without the trait carry the change, and no second group has been studied. |
| B | The weakest that is shown: seen in one animal or one litter, or a link without counts of cats, or a comparison between breeds, where the breed itself could be the reason. |
| D | Contradicted: a later study found the change in many cats without the trait, or did not find it in cats with the trait. No result in this module has this letter yet. |
