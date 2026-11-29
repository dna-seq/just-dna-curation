# New module ideas

The scout's ranked list of modules we could add, asked by the maintainer on 2026-11-29: "think about new modules
ideas by researching what is actionable and draws most of the people interest. You also check if it is new for us or
we already have it fully or partially". Discussed in `#just-dna-curation > new module ideas`.

## How it is ranked

- **Action**: a genotype changes what a person can do (a drug, a dose, a screening, a diet, a habit). High, medium or low.
- **Interest**: what is measured, never guessed. Two signals so far: downloads on the public registry (2026-11-29),
  and the 2018 University of Michigan poll of 993 adults aged 50 to 64 ("70% reported being interested ... in getting
  a genetic test for Alzheimer's disease, with slightly fewer showing interest in a genetic test for Parkinson's disease
  (66%) or macular degeneration (65%)";
  https://www.healthyagingpoll.org/sites/default/files/2018-10/NPHA_Genetic-Testing-Report_092518-FINAL.pdf).
  A topic neither signal covers says `unknown`. No survey found yet ranks consumer report categories.
- **Coverage**: `new` (nothing of ours), `partial` (some of it exists), `covered`. Checked against the public registry
  (24 modules), the test registry (48) and this repository's four specs, 2026-11-29.
- **Evidence**: named here as the source a curator would start from; each is a lead, not yet read for a row.

## The ranked list

| # | Module | Action | Interest | Coverage | Starting evidence |
|---|---|---|---|---|---|
| 1 | Drug response, CPIC level A genes | high | unknown | partial | CPIC guidelines |
| 2 | Food and drink | medium | lactose 113 downloads | partial | per gene, below |
| 3 | Macular degeneration | medium | 65% (poll) | new | AMD GWAS loci |
| 4 | Parkinson's risk | low to medium | 66% (poll) | partial | LRRK2, GBA1 |
| 5 | Alzheimer's beyond APOE | low to medium | 70% (poll) | partial | Kunkle 2019 test module |
| 6 | Gout and urate | high | unknown | new | ABCG2, SLC2A9 |
| 7 | Alpha-1 antitrypsin | high | unknown | partial | SERPINA1 Z and S |
| 8 | G6PD deficiency | high | unknown | partial | G6PD variants |
| 9 | Type 2 diabetes and weight | medium | unknown | partial | TCF7L2, FTO |
| 10 | Sleep and chronotype | low | unknown | new | chronotype GWAS |
| 11 | Bone density, tendon and injury | low to medium | unknown | new | BMD GWAS |

## Each idea

1. **Drug response (CPIC level A)**: CYP2C19 for clopidogrel, CYP2C9 and VKORC1 for warfarin, SLCO1B1 for statins,
   DPYD for fluoropyrimidines, TPMT and NUDT15 for thiopurines, HLA-B alleles where a genome call supports them. The
   most actionable topic: a known genotype changes a dose or a drug choice. Ours: public `just-dna-seq/pharmgkb`
   (the catalog shows 0 variants, so what it reports is unknown until it is opened), one-gene ClawBio test modules on
   the test registry, SLCO1B1 inside lipidmetabolism. Interest is unknown: the downloads of `pharmgkb` (47) are low,
   which may say more about the module than about the topic.
2. **Food and drink**: caffeine (CYP1A2), alcohol flush (ALDH2, ADH1B), celiac risk (HLA-DQ2/DQ8), vitamin D (GC,
   CYP2R1). Cheap actions a person takes alone. Ours: `lactose_tolerance` (public, 113 downloads, fifth of 24) and
   `fut2_secretor`; caffeine, alcohol, celiac and vitamin D are new. MTHFR is in thrombophilia, not as a diet report.
3. **Age-related macular degeneration**: CFH, ARMS2/HTRA1. Actions: no smoking, eye checks. Interest 65% in the poll.
   New.
4. **Parkinson's risk**: LRRK2 G2019S, GBA1. Interest 66% in the poll. Little to act on beyond trials, so it ranks
   below eyes. Ours: only what ClinVar's `pathogenic` catches.
5. **Alzheimer's beyond APOE**: interest the highest in the poll (70%). Ours: `apoe_epsilon` (public) and
   `test_late_onset_alzheimers_kunkle2019` (test registry). The work is finishing and publishing, not starting.
6. **Gout and urate**: ABCG2, SLC2A9; HLA-B*58:01 for allopurinol. Clear actions. New.
7. **Alpha-1 antitrypsin**: SERPINA1 Z and S: never smoke, lung and liver checks. SERPINA1 is in our coronary,
   lipidmetabolism and thrombophilia specs, but not as a lung or liver report.
8. **G6PD deficiency**: drugs and fava beans to avoid. X-linked, so the report needs sex. Only ClinVar's
   `pathogenic` today.
9. **Type 2 diabetes and weight**: TCF7L2, FTO. Ours on the test registry: `diabetes_genetics` (Sami 2025 review)
   and an FTO trace module. Finishing, not starting.
10. **Sleep and chronotype**: interest unknown, action low. New.
11. **Bone density, tendon and injury**: injury risk touches vo2max and bodybuilding. New.

## What the registry says people install

Public registry downloads, 2026-11-29: Big Five personality 184, aggression 143, risk-taking 142, cognition 128,
lactose 113, then lipidmetabolism 92 and the rest. People come for traits about themselves; the actionable topics
above are where a result changes what they do. A trait module that also says what to do may get both. The counts
include our own installs and tests, so they are a weak signal.

## Open

- An outside measure of interest for the topics marked `unknown` (search volume, consumer report menus).
- Each idea's evidence base read for size: how many replicated loci a first version would carry.
