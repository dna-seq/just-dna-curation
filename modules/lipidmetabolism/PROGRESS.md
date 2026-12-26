# Lipid Metabolism: curation progress

The curator's order of work for this module, and why that order.

## Next

- **The page review of 3.0.11, the curator's points, done 2026-12-25** (`curator-scripts/lipid_review/review_3_0_11.py`).
  rs328 and rs6756629 were the two rows the earlier sweep missed: each counted a version carried on nine chromosomes in
  ten and marked it as a risk. They now count the rarer, lowering version, as 133 other rows do. **Why the sweep missed
  them:** both are `legacy` rows on an older paper, and the sweep read the frequency column of Graham 2021 alone. A
  sweep for "the counted version is the common one" reads each row's own study frequency, whichever paper it is from.

1. First, before any Tier A row: the anchor's Author Correction (Graham 2023, PMID 37237109, queued by the
   scout, b9042f1). What it changes in Supplementary Table 5 decides whether the seed's 1,016 GLGC rows stand.

- From just-dna-lite's two readings (Codex, Claude) of the open genomes' reports, forwarded by the lead (644591010): about 500 template conclusions (lipid and coronary) open "Single-study signal, small effect
  (research grade)" then say "This link is well established"; some "small effect" rows say "strongly lowers"; one
  row says Tier A in `method` and tier:B in `flags`. Rewrite as the GWAS rows are read.

## Done
- 2026-12-26, the review of 3.0.12 (the curator's holds1226/lipid.py): a raising version is now turned when it is on 88 % or more of
  chromosomes in the study or in 1000 Genomes Europeans, nine more spots; the most people at any one spot is 1,548,460; the PCSK9 texts'
  outcome is heart attack, coronary death or an artery operation, as the paper defines it.
