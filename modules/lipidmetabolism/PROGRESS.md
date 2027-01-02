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

## For the README: how common is it (written 2026-12-26, for the module seat)

Every figure is quoted in its paper's note in `corpus/`. A blood level is something everyone has. Raised lipoprotein(a) has its row since 2027-01-02, from the experts' statement that names the Copenhagen measurements (PMID 20965889). No row for: Bad cholesterol, the LDL on a blood test; Blood fats, the triglycerides on a blood test; Good cholesterol, the HDL on a blood test; More spots for cholesterol and blood fats.
Nothing may multiply a percentage by an odds ratio (docs/ROADMAP.md, the item on this table).

| Report section | How common | Population | Source |
|---|---|---|---|
| Rare strong changes to cholesterol and heart risk | about 1 in 300 carry inherited very high cholesterol, one of the conditions in this section | 42 studies of the general population | PMID 32468833 |
| Lipoprotein(a), a fat particle you inherit | about 20 in 100 have a raised level, over about 50 mg/dL | about 6,000 Danish adults of the general population, 2003 to 2004 | PMID 20965889 |

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported. Only S also says that the effect is large. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| S | A strong effect that matters by itself: it moves a blood fat a good deal, or changes the odds of heart disease at least one and a half times, and is well confirmed. |
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. No result in this module has this letter yet. |
| B | Found in one very large study, at the strict standard such studies use, and not yet confirmed in a separate group of people. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |
