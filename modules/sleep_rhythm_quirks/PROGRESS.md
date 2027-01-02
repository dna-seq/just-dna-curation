# Sleep, rhythm and quirks: curation progress

The curator's order of work for this module, and why that order.

## Next

- Done 2026-12-26 (curator-scripts/sleep_review/which.py): 93 rows that said "the study does not say which" version is the
  less common one now name it, from the 1000 Genomes Europeans, where the study's own frequency for the less common
  version lies within ten points of it and neither is above 40 %; the text says where the letter comes from. Left as
  they were: 45 rows near one half, and rs17698630, where the study says 18 % and Europe 28 %.
- Done 2026-12-25 (curator-scripts/sleep_review/review_1_0_12.py), the curator's two points from the review of 1.0.12
  (module seat 655028909): in 309 texts of 103 rows the text named the version that raises the trait while the headline
  counted the study's effect version; the text now speaks of the effect version ("lower odds", "a slower pace", "less
  variable"), with the multiple the headline prints. The three beta units read after a figure and keep the shape
  "words, per copy of the effect allele", since the report prints the part before the first comma beside the figure.
- Done 2026-12-13 (curator-scripts/sleep/realvalues.py): **real values in the text** (Anton, lead 649713231, FORMATS 3a5b5a1): all 385 labels and conclusions drop "in between" for the per-copy effect (OR or beta with unit and comparator), P and N, generated from the row's own fields. Model-reviewer's preflight (649713726): all 385 anchors match; for the 40 handedness rows keep the 23andMe OR apart from the meta-analysis P and effective N; for Lane keep the OR model apart from the P analysis. Model-reviewer audits every revised text before the rebuild.
0. Done 2026-12-13 (wording only, no tier moved, so Akçimen's cohort and endpoint check was not needed): a wording check (model-reviewer 649646785, after 1.0.2): Zimmerman 2026 (PMID 42186847, cached) on
   rs113851554 and rs61192259. rs113851554: qualify the separate insomnia sentence (symptom overlap with restless legs may
   account for it); keep the restless legs result. rs72826719 not tested there: no change by gene alone. Akçimen 2026
   (PMID 43108143, cached) names rs113851554: check cohort overlap and exact endpoints before any tier change. No new sweep.
1. Ebbinghaus illusion, Zhu 2021 (PMID 32939015): paywalled (no PMC copy; the publisher's page asks for
   institutional access from this network, 2026-11-30); the supplement has no independence mark and Allele1 undefined.
   Left out on desk #117's default; reopened if Anton supplies the article.
2. Replication (A against B) from later GWAS: searched 2026-11-30 (PubMed: walking pace, handedness and reaction time
   GWAS since 2020). Walking pace: every later GWAS reuses UK Biobank (multi-trait sarcopenia analyses), not
   independent. Reaction time variability: Wootton 2023 is the only GWAS (its medRxiv preprint is the same study).
   Handedness: one independent GWAS, Song 2023 (Korean, 8,806 adults; `corpus/pmid-37337823.md`), only two of 48
   leads at P < 0.05 and none genome-wide significant, so no row moves to A. Search again when a new GWAS of these
   traits appears; nothing else is open here.

## Done

- The module seat's review of 1.0.0 on the two genomes (644827287), 2026-11-30: 78 unusable gene labels replaced by
  the nearest protein-coding gene with an Ensembl cite; "At this spot here" now names the nearest gene; the bare "Not
  a diagnosis." dropped from napping, walking pace and reaction time (insomnia and restless legs keep their doctor
  line); strand-ambiguous heterozygotes say one of each reads the same; the two chrX rows say a man has one copy;
  rs10081960 flagged strand_unconfirmed; vocab tiers carry priority. Finding 7 needs nothing: EFO_0009902 is
  handedness, ambidexterity in its definition. Script: curator-scripts/sleep/review_fix_1_0_0.py.
- REQUIREMENTS.md drafted (2026-11-30) from the scout's plan; decisions on the desk: #112 REM sleep behaviour
  disorder (default: left to brain_ageing), #113 bitter taste (default: the taste module); scale none by the Big
  Five precedent.
- vocab.yaml: eight traits; walking pace, beat synchronization and the Ebbinghaus illusion have no EFO term found
  (OLS4, 2026-11-30), written null; vocabulary unchecked until the first row exists.
- Insomnia (2026-11-30): 57 rows, Lane 2019 Supplementary Table 2, each on its smallest-P UK Biobank analysis
  (frequent or any symptoms); replication from HUNT (Table 7) and the Partners Biobank (Table 8), independent of UK
  Biobank: 14 at tier A (P < 0.05, same direction), 43 at B. Codex reviewed 10: numbers right; fixed: the anchor is
  never the meta-analysis (it pools HUNT and Partners), the models named from the tables' footnotes, headlines say
  odds not symptom counts, two-name gene labels said as regions, strand caveat wording. REQUIREMENTS: replication
  in a paper's own cohort means P < 0.05, same allele and direction. Generator: curator-scripts/sleep.
- Napping (2026-11-30): 114 rows, Dashti 2021 Supplementary Data 1 (UK Biobank, 123 leads), replication from 23andMe
  (Supplementary Data 2, independent; a proxy not counted): 87 at A, 27 at B. Held 9 whose pair is not the GRCh38
  record's or that have no single record (mostly indels). Codex reviewed 10: numbers right; fixed: "never/rarely",
  the 23andMe unit and model quoted from the Methods.
- Walking pace (2026-11-30): 75 rows, Timmins 2020 Supplementary Data 2 (75 independent leads in 70 loci), all tier
  B (no replication cohort); its author correction fixes an author's initial only. Codex reviewed 8: numbers right;
  REQUIREMENTS now say one row per independent lead. The vocab keeps a null trait id (no EFO term); the export
  writes it empty (lead, a51ebb2).
- Handedness (2026-11-30): 40 rows, Cuellar-Partida 2021 Supplementary Tables 2 (left-handedness, 41 leads) and 12
  (ambidexterity, 7), all tier B (every cohort is in the meta-analysis); the OR is 23andMe's (footnote), direction the
  meta-analysis Z; Table 13's ambidexterity lookup kept as a further study. Held 8 insertions or deletions (D/I).
  rs13107325 leads walking pace and left-handedness: the handedness results joined its walking-pace row
  (`locus_overlap:handedness`). Codex reviewed 7: numbers right; fixed: the effective sample size is not a headcount,
  the OR said as 23andMe's, the comparison named, the closing sentence no longer ranks causes.
- Restless legs (2026-11-30): 25 rows, Didriksen 2020 Table 1 (main text): 5 new variants (3 at A on the paper's
  independent follow-up, 2 at B, said as unconfirmed first findings), 20 known (B where this study is genome-wide
  significant, else C; the earlier literature shares the INTERVAL cohort, so it is no replication). Genes from VEP 116
  where the table gives none. rs113851554 (MEIS1) now leads on restless legs (smaller P) with the insomnia studies kept
  (`locus_overlap:insomnia`). Codex reviewed 9: numbers right; the fixes above came from it.
- Reaction time variability (2026-11-30): 5 rows, Wootton 2023 Table S3, one lead per locus (its smallest-P independent
  significant SNP: the paper's seven leads), two indels held; tier B (replication per variant is in the paper's Table 1,
  not cached; the review read it as P > 0.05 for each). Only the abstract is cached: the unit is unread. Codex reviewed
  all: numbers right; the first lead rule took four extra locus-2 signals, fixed.
- Beat synchronization (2026-11-30): 70 rows, Niarchou 2022 Supplementary Table 2 with the paper's Table 2 (A1 is the
  effect allele; cases answered yes to the clapping question), all tier B (no replication GWAS). Codex reviewed 9:
  numbers right; fixed: headlines say yes answers, not ability; the gene is Table 2's; the closing sentence narrowed;
  cases counted. Gene labels from Ensembl where the table has none now cite a db-ensembl-116 line (also the 13 such
  restless-legs rows).
- After just-dna-lite's report began showing each genotype's headline (via the module seat, 644909791; 2026-12-01):
  the 385 heterozygote headlines name their trait ("A/G: napping in between"; six words at most), and each trait has
  its own group in the vocabulary, so `category` exports the trait's name and a report can group rows by it. Walking
  pace and beat synchronization still have no EFO term (OLS searched again 2026-12-01: none).
- 2026-12-25, the review of 1.0.14 (the curator's sleep_review/turn.py): 23 rows counted a version on 88 % or more of European
  chromosomes, so nearly everyone read their headline. They count the other version now (oriented_from, sign changed or odds
  turned over), and each text says that most people carry two copies of the common one. Which version is the less common one
  comes from the 1000 Genomes' European frequencies (Ensembl) where the study's table gave only the smaller frequency. The
  insomnia note quotes that people answering "sometimes" were left out of the frequent-symptoms scan (pmid-30804566#q186).
  Not done: the walking-pace rows that were not turned still say "the study does not say which".

## For the README: how common is it (written 2026-12-26, for the module seat)

Every figure is quoted in its paper's note in `corpus/`. Keeping time is left out: the only figure found is for trouble with pitch. No row for: Keeping time: whether people said they can keep a beat; Reaction time: how steady a person was on a short timed test; Using both hands equally well, as people described it; Walking pace: how fast people said they usually walk.
Nothing may multiply a percentage by an odds ratio (docs/ROADMAP.md, the item on this table).

| Report section | How common | Population | Source |
|---|---|---|---|
| Insomnia: trouble sleeping, as people described it themselves | about 12 in 100 by interview, 16 in 100 by their own answers | adults, 47 studies | PMID 40369835 |
| Left-handedness: which hand people said they write with | about 11 in 100 | worldwide | PMID 32237881 |
| Restless legs: an urge to move the legs, from a diagnosis or a questionnaire | about 5 in 100 women and 3 in 100 men | adults, 33 countries | PMID 36600470 |
| Napping: how often people said they nap during the day | about 5 in 100 nap usually and 38 in 100 sometimes | 452,633 British adults of European ancestry, aged 40 to 69 when asked | PMID 33568662 |

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported, never how large its effect is. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. |
| B | Found in one very large study, at the strict standard such studies use, and not yet confirmed in a separate group of people. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |
