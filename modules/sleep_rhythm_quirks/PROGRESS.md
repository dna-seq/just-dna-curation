# Sleep, rhythm and quirks: curation progress

The curator's order of work for this module, and why that order.

## Next

1. Beat synchronization, Niarchou 2022 (PMID 35710621).
2. Then restless legs, reaction time variability, the
   Ebbinghaus illusion, in that order (REQUIREMENTS, order of curation).
3. Replication (A against B), trait by trait.

## Done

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
