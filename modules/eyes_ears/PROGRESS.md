# Eyes and ears: curation progress

The curator's order of work for this module, and why that order.

## Next

- Plan review. First scope: glaucoma and an explained cornea section, overlapping cohorts counted once; Fuchs: verify the TCF4 marker itself, never infer repeat status; biomechanics list and ear traits deferred.
- All four (model-reviewer's plan review, 649633018, 2026-12-13, accepted): the displayed trait follows the release question, never the smaller P across traits, and no tier passes between traits; D only on convincing contrary evidence, inconclusive findings recorded apart; first release: direct genome-wide leads only, C and MTAG-only findings in a research queue; A upgrades wait while independence is unknown. Folded into REQUIREMENTS.md 2026-12-16.
- Next: corneal thickness' 24 conditional signals (Choquet's Supplementary Data 5), first of all WNT10A rs121908120 (12.8 µm, the largest effect), and its four insertions or deletions printed without an rs number (FNDC3B 3:171992317, RABGEF1 7:66262284, FOXO1 13:41112152, ETS2 21:40195541, GRCh37), each once its rs number is found. rs1200114 (Fuchs, ATP1B1) and rs1200108 (keratoconus) are near-proxies (r2 0.93) and stand as two rows, one per trait. Lo Faro 2024 (PMID 38382466, cached): its ancestry-specific glaucoma loci, after checking its cohorts against Gharahkhani's.
- Held: glaucoma's four X-chromosome loci (rs12846405, rs66819623, rs17146835, rs12013156), until a man's single copy can be shown (men were coded 0 or 2).
- Held: two glaucoma indels, rs200621439 (study frequency 0.32, Ensembl 0.125: maybe another variant) and rs59101260 (a run of 18 A with 17 recorded lengths, often misread).
- Held: keratoconus region 33 (20q13.31): Table 1 prints a chromosome 21 rs number for it, Supplementary Data 4 gives 20:55336460 (GRCh37); a row once its rs number and effect are sure.
- Wanted from the scout: a heritability figure for open-angle glaucoma and for keratoconus; neither source prints one for glaucoma.

## Done

- 2026-12-16, 237 rows (the curator's eyes/first.py, cct.py and kc.py, run in that order), all waiting for the model-reviewer:
  - Fuchs dystrophy, Gorman 2024 (corpus/pmid-38582945.md), 12 loci: 1 S (TCF4 rs11659764, OR 7.15, genome-wide
    significant in four separate samples), 6 A (genome-wide significant in the Million Veteran Program alone, replicated in
    Afshari 2017), 5 B (only with both combined). No per-copy model stated but for TCF4, so `(×1.61)`, never per copy.
  - Open-angle glaucoma, Gharahkhani 2021 (corpus/pmid-33627673.md), 121 autosomal loci: 1 S (MYOC rs74315329, OR 5.47),
    113 A (replicated in 23andMe), 7 B (five not replicated there, two not available). Per copy, as stated.
  - Central corneal thickness, Choquet 2020 (corpus/pmid-32528159.md), 70 loci: 36 A (genome-wide significant in GERA or
    IGGC alone and seen in the other), 34 B. Micrometres per copy; the effect allele is proved from the supplement's A1
    column, since the table does not name it.
  - Keratoconus, Hardcastle 2021 (corpus/pmid-33649486.md), 35 of 36 regions: 34 rows (6 A, 28 B) and SMAD3's rs12912010,
    which keeps its corneal thickness row and gains the study. Odds ratios computed as exp of the printed log odds.
    Many are B because the replication tested a neighbouring variant, not the final lead.
