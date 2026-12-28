# Cat traits: curation progress

The curator's order of work for this module, and why that order.

## Next

- **The pilot's seven rows are written and held back from main (2026-12-28)**, because `curate check rows` refuses every
  file name with a lettered cat chromosome (`POSITION_NAME` in `src/just_dna_curation/check.py` accepts 1 to 22, X, Y
  and MT only); asked of the lead, whose code it is. Everything else passes: quotes (61 located), indels (both
  deletions in a caller's spelling), alleles (no base disagrees on Felis_catus_9.0), reader (one word flagged, "vets",
  a real word), and every other row rule. The rows, illness first, on the model-reviewer's advice (655596504):
  - PKD1 kidney cysts, tier S (Lyons 2004, with Shitamori 2023's 1,281 Tokyo cats as the second set);
  - MYBPC3 heart muscle in Maine Coons (A31P), tier A (Godiksen 2011's 332 cats; two copies 21.6 times the odds);
  - MYBPC3 heart muscle in Ragdolls (R820W), tier A (Borgeat 2014's 236 cats); codon 819 in Felis_catus_9.0's numbering;
  - ABCB1 poisoning by parasite medicines, tier S (Mealey 2021 and 2024);
  - F11 bleeding from low factor XI in Maine Coons, tier F (the 2022 paper's family and protein test);
  - LPAR6 Cornish Rex curl, tier A, the visible contrast.
  - SLC7A9 cystine bladder stones (V294E), tier A (Mizukami 2016: three affected cats with two copies, none of 150
    healthy cats), added the same night; its two single-cat changes, D236N and T392M, are placed and not yet written.
- **Next round:** PKLR anaemia (an intronic change; many healthy two-copy cats in the 2022 survey, so dose needs a
  careful reading), SLC3A1's cystine change, then the rest of `scout/leads/rm48-cat-candidates.tsv`,
  illness first. Deferred on the reviewer's advice: FGF5 and the places with disputed coordinates.
- **Positions:** the 2022 survey's S2 Table (pmid-35709088, cached as `supp-s002`) places most surveyed changes on FelCat9;
  for a gene on the reverse strand it prints the gene's letters. `curator-scripts/cat/codon.py` translates a gene from
  the assembly's own annotation to confirm a codon's place. Counts from the survey's S3 Table are our arithmetic, never
  quoted as the paper's.

## Done

- **Vocabulary and twelve corpus notes, 2026-12-28.** Five sections, all unweighted; the non-human ladder of tiers;
  `rows_genome_build` Felis_catus_9.0.
