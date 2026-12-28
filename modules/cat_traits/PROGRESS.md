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
    healthy cats), added the same night; its two single-cat changes, D236N and T392M, are placed and not yet written.
- **Long hair, FGF5, four rows written 2026-12-28** from Kehler 2007's full text (the PMC author manuscript, through the
  headless browser): Mutations 2, 3 and 4 tier S, Mutation 1 (Ragdolls only) tier A. All four places confirmed by
  translating FGF5 on Felis_catus_9.0 (NM_001114546.1). The survey's S2 place for Mutation 3 is in the intron; the row
  takes c.474 from the codon. Mutation 3 must come out on Fca126 as `GA>T` (the lead's export check). Known limit: a cat
  with Mutation 3 on one copy and Mutation 4 on the other has two alternative versions at one place, which the Mutation 3
  row's pair does not name, so it may read unknown there; the Mutation 4 row reads it as one copy. The README needs a
  heritability line for the new section (the module seat's).
- **Order of work from 2026-12-28 (Anton through the lead, 655721183):** cats and dogs up to a build on real animals,
  one module at a time. **Next cat round:** PKLR anaemia (an intronic change; many healthy two-copy cats in the 2022 survey, so dose needs a
  careful reading), SLC3A1's cystine change, then the rest of `scout/leads/rm48-cat-candidates.tsv`,
  illness first. Deferred on the reviewer's advice: the places with disputed coordinates.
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
