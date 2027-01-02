# Gut, liver and teeth: curation progress

The curator's order of work for this module, and why that order.

## Next

- Plan review. First scope: one module; IBS and stool frequency as separate outcomes, IBS needing direct support beyond MTAG; bilirubin held for a larger study; liver iron kept apart from disease claims; rs855791 is seed-only in lipidmetabolism; dental development later.
- All four (model-reviewer's plan review, 649633018, 2026-12-13, accepted): the displayed trait follows the release question, never the smaller P across traits, and no tier passes between traits; D only on convincing contrary evidence, inconclusive findings recorded apart; first release: direct genome-wide leads only, C and MTAG-only findings in a research queue; A upgrades wait while independence is unknown. These amend REQUIREMENTS.md's rules where they differ (rows follow them).
- Next: the research queue; every first-release trait and both deferred ones (bilirubin, dental maturation) are written.
- Research queue: Chang 2022's five low-frequency EoE loci (nominal only under exact logistic regression).
## Done

- 2026-12-19, dental maturation in children (Decision 4; gut/den.py): Grgic 2023's Table, three rows. IRX5 rs12444195 tier B (Generation R X-rays,
  P 3.0e-8; the infant tooth-count cohorts agree, a proxy); IGF2BP3 rs6967145 (C/G, strand_unconfirmed) and PAX9 rs7156439 tier C, group dental_proxy
  (D21). Dosage model not stated, never per copy. Full text read from PMC's page.
- 2026-12-19, bilirubin (Decision 3; gut/bil.py): one row, UGT1A1 rs6742078, tier A: Coltell 2019's UGT1A1 signal (beta 0.148 mg/dL per T, additive), named
  in both studies, replicated in Johnson 2009 (9,464 people, P < 5.0 × 10−324). Johnson's full text read from PMC's page (Europe PMC answered 500). Not S: no effect
  in SD. Coltell's other loci left out (430 people).
- 2026-12-19, liver fat estimated from blood tests, lower confidence (D21; the curator's gut/mia.py): 82 tier C rows in group
  fatty_liver_proxy from Miao 2022's Table S3 (BOLT-LMM on imputed NAFLD status; BETA read as percentage points of the chance of being
  classed a case; no dosage model stated); rs11727676 keeps its diverticular row and gains the study. Held: 10 insertions, deletions or
  leads with no rs number, and rs1926736 (Ensembl record not read).

- 2026-12-19, tooth decay or dentures, lower confidence (D21, Anton): 41 tier C rows in group caries_proxy from Shungin 2019's
  combined analysis, each with its DMFS-alone result as a second study; 3 insertions or deletions and the X variant held.

- 2026-12-18, alcohol-related cirrhosis, Schwantes-An 2021 (the curator's gut/cir.py; corpus/pmid-32853455.md): 4 rows, Table 1's meta-analysis
  leads (GenomALC, UK Biobank, Buch et al.; 2,071 cases, 10,444 heavy-drinking controls), OR per copy, all B (every sample in the meta-analysis;
  Whitfield 2022 tests only risk scores). SERPINA1 rs28929474 keeps its gallstones row, gaining this study and a flag. PNPLA3 rs2294915 and
  SUGP1/TM6SF2 rs10401969 mark the fatty-liver signals of rs738408 and rs58542926 but are this trait's own rows. Not open access at the
  publisher: read from the accepted manuscript on HAL (the Nottingham copy is behind a Cloudflare check).

- 2026-12-18, eosinophilic oesophagitis, Chang 2022 (the curator's gut/eoe.py; corpus/pmid-34506852.md): 10 rows, Table II's common
  loci (four European cohorts, 1,930 cases), OR per copy (additive), all B (no independent replication; the earlier EoE GWAS share these
  cohorts). TSLP rs1438673 is written for T, the less common allele in the controls. The five low-frequency loci (MAF below 1%, OR 4 to 7)
  were only nominal under exact logistic regression: tier C, research queue. Sex-specific loci: subgroup results, no rows.

- 2026-12-18, stool frequency, Bonfiglio 2021 (the curator's gut/sto.py; corpus/pmid-34957435.md, pmid-41558814.md): Table 1's 14 leads
  (UK Biobank and four European cohorts, 167,875 people; inverse-normal transformed, beta in SD; the dosage model is not stated, so never
  per copy). 12 new rows, 1 A (CDK18 rs11240503, replicated for the same variant in Díaz-Muñoz 2026's East Asian biobank, P 0.0044), 11 B;
  MUC12 rs4556017 and HMGA2 rs11176001 keep their haemorrhoids rows, gaining this study and a flag. Five other leads have an East Asian
  result in Díaz-Muñoz 2026 that did not replicate or was a proxy's. Genes for three leads Table 1 leaves unnamed: nearest in Ensembl.

- 2026-12-18, tooth decay, Shungin 2019 (the curator's gut/car.py; corpus/pmid-31235808.md): 2 rows, C5orf66 rs1122171 and CA12
  rs72748935, the only two of Supplementary Data 3's 47 loci genome-wide for dentist-counted decay (DMFS) alone; beta in SD per copy,
  tier B. The other 45 are genome-wide only with UK Biobank's self-reported dentures: tier C, research queue (Decision 7).

- 2026-12-18, Barrett's oesophagus, Schröder 2023 (the curator's gut/bar.py; corpus/pmid-35882562.md): 17 rows from Table 1's 24 loci of
  the combined Barrett's and oesophageal adenocarcinoma meta-analysis (six European cohorts, 16,790 cases), OR per copy (additive). All B:
  every cohort is in the discovery and four in the earlier GWAS, so no independent replication; the three heterogeneous loci say they
  were not genome-wide under random effects. TBX5 rs1247942 (C/G at 0.40) carries strand_unconfirmed. Held: 7 insertions or deletions,
  the Barrett's-only lead rs42202 (its alleles are only in the supplement, not read) and the two adenocarcinoma-only leads. Not open
  access: read in headless Chromium on the university's access, Table 1 from the page's table markup.

- 2026-12-18, primary biliary cholangitis, Cordell 2021 (the curator's gut/pbc.py; corpus/pmid-34033851.md): 38 rows, the European lead at
  each of the 46 loci where the five European panels (8,021 cases) reached P < 5e-8, OR per copy (genotype coded 0, 1, 2). 8 A (the same
  variant in the Japanese and Chinese panels, same direction, P < 0.00217, the paper's own bar), 30 B; 1 palindromic rows carry
  strand_unconfirmed. Held: 7 insertions or deletions and the 17q21.31 lead with no rs number; the 10 loci genome-wide only with the
  Asian panels have no row. The corrigendum (PMID 34895949) republishes the article with its consortium author lists; no result changed.
  Supplementary Table 1 came from PMC's open-data copy (mmc5.xlsx). Genes are the paper's most plausible candidate gene.

- 2026-12-18, inguinal hernia, Fadista 2022 (the curator's gut/her.py; corpus/pmid-35680855.md): 71 rows from Supplementary Data 3's
  84 variants genome-wide in the meta-analysis of UK Biobank with FinnGen, Estonia and two Danish cohorts; 29 A (genome-wide in UK
  Biobank alone and the four follow-up groups together under the paper's strict 3.76e-4, same sign), 42 B. CRISPLD2 rs17111 keeps
  its diverticular row, gaining this study and a flag. Held: the X variant, 11 insertions or deletions, and the two UK Biobank leads not
  genome-wide in the meta-analysis. Umbilical, femoral, ventral and diaphragmatic hernia had no follow-up: no rows yet. Genes are the
  nearest protein-coding gene in Ensembl GRCh37 (the supplement names none).

- 2026-12-18, irritable bowel syndrome, Eijsbouts 2021 (the curator's gut/ibs.py; corpus/pmid-34741163.md): 5 rows from Table 2's six
  loci, all A (replicated in 23andMe at P < 0.0083, same direction). BAG6 rs2736155 (G/C at 0.48) carries strand_unconfirmed. No dosage
  model stated, so never per copy. Held: rs5803650 (CT/C). Alemany 2023's multi-trait loci are in the research queue (plan review).

- 2026-12-18, gallstones, Fairfield 2022 (the curator's gut/gal.py, run after fl.py; corpus/pmid-34651315.md): 56 rows from
  Table 1's 75 loci, 1 S (ABCG8 D19H rs11887534, OR 2.01 per copy, 2.29 in FinnGen), 28 A (genome-wide in UK Biobank and under
  the paper's replication threshold, P 0.00091, in FinnGen, same direction), 27 B (20 of them genome-wide only in the meta-analysis,
  which used FinnGen). GCKR rs1260326 keeps its fatty liver row, gaining this study and a flag. SERPINA1 rs28929474 (the Z form)
  says two copies cause alpha-1 antitrypsin deficiency. Held: 2 without an rs number, 6 insertions or deletions, 6 with no 1000
  Genomes European frequency, 4 rare variants seen in UK Biobank only. The paper prints no allele frequencies, so rows read the
  1000 Genomes European one. The published article (CC BY) was read with headless Chromium after curl got 403 from the publisher.

- 2026-12-18, fatty liver, Chen 2023 (the curator's gut/fl.py; corpus/pmid-37709864.md): the 17 multi-ancestry leads of Table 1
  (CT, MRI and diagnosis-code fatty liver, about 690,000 people), all B: every dataset was in the discovery meta-analysis.
  Table 1 prints only Z, so the effect is Supplementary Table 3's UK Biobank MRI liver fat beta (SD per copy, additive).
  Ten genes the paper calls previously reported say so in their text; whether those earlier samples are independent is not
  checked (an A upgrade waits on that). MBOAT7 rs626283 (C/G at 0.44) carries strand_unconfirmed. PPP1R3B rs4841132,
  removed by the authors, has no row. Miao 2022 (the REQUIREMENTS source) is held for the research queue: its cases were
  imputed from blood tests and body measures, not diagnosed (REQUIREMENTS, Decision 6).

- 2026-12-18, liver iron, Wilman 2019 (the curator's gut/iron.py; corpus/pmid-31226389.md): 3 rows, all A (replicated in IMI
  DIRECT): HFE C282Y rs1800562 (+0.41 SD per copy, under the 0.5 SD bar for S), HFE H63D rs1799945, TMPRSS6 rs855791 (also
  a lipidmetabolism seed variant). Two copies of C282Y: the text says a doctor can test iron levels (Decision 5).
- 2026-12-18, haemorrhoids, Zheng 2021 (the curator's gut/hem.py; corpus/pmid-33888516.md): the 100 autosomal loci of online
  Supplementary Table S2, all B (five discovery cohorts, no separate replication; each row says in how many the direction
  agreed). Per copy, from the supplementary methods (additive models). Printed odds ratios 0.87 to 1.12. Held: the two X loci.
- 2026-12-18, diverticular disease, Wu 2023 (the curator's gut/div.py, run after hem.py; corpus/pmid-37492107.md): 133 rows from
  Table S6, 2 A (P < 0.05, same sign, in both UK Biobank's South Asian and African participants), 131 B; ACHE rs4556017 is
  also a haemorrhoid lead and keeps that row, gaining this study and a flag. Odds ratios are exp of the printed b (the text
  gives them as 1.02 to 1.17); no dosage model is stated, so never per copy. Held: 8 leads significant only conditionally
  (own P above 5e-8; the plan review's direct-leads rule), 4 indels coded I or D, 4 printed without an rs number, the X lead.
  Supplements came from PMC's open data store (pmc-oa-opendata.s3.amazonaws.com/<PMCID>.<version>/mmcN.xlsx), where the
  literature tools found no host.
- 2026-12-25, the review of 0.3.6 (the curator's gut/review_0_3_6.py): Miao 2022 names BOLT-LMM and no dosage model, so its unit says so and
  claims nothing per copy. rs11601860, rs12419634 and rs2912053 carry strand_unconfirmed: gnomAD's European frequency is 0.48, 0.41 and 0.40
  where 1000 Genomes has 0.37, 0.38 and 0.38, and the 0.4 to 0.6 rule is read on either.
- 2026-12-25, the review of 0.3.7 (the curator's gut_review/review_0_3_7.py): the 83 study lines on liver fat estimated from blood
  tests say what the model was run on, a score's class and no diagnosis. The 37 diverticular study lines with 651,548 people name UK
  Biobank and FinnGen alone, 70,712 with the disease and 580,836 without (Table S6 prints two directions there; the counts are
  pmid-37492107#q3's, and they sum to the table's figure). rs2186797 no longer counts agreeing groups: its line's signs contradict its
  own odds ratio. The 19 hernia rows where a follow-up group printed no result say so. Gallstone headlines say "/copy". Units say
  "the study does not say whether this is per copy" and "steps in the usual spread". Vocabulary notes in plain words.
- 2026-12-26, the hold of 0.3.10 (the curator's holds1226/gut.py): FinnGen's result in seven gallstone rows, Díaz-Muñoz 2026's East Asian
  result in four stool rows, the follow-up groups in 42 hernia rows. rs12700026 points the other way in East Asia, where the review had it
  pointing the same way. The twin figure for tooth development (pmid-9207765) is from its abstract.

## For the README: how common is it (written 2026-12-26, for the module seat)

Every figure is quoted in its paper's note in `corpus/`. Tooth decay or dentures is left out: the figure found counts people with no teeth left, another thing. No row for: Alcohol-related cirrhosis; Blood bilirubin; Liver fat estimated from blood tests, lower confidence; Liver iron; Stool frequency; Tooth decay or dentures (self-reported), lower confidence; Tooth development in children; Tooth development with baby-tooth counts, lower confidence.
Nothing may multiply a percentage by an odds ratio (docs/ROADMAP.md, the item on this table).

| Report section | How common | Population | Source |
|---|---|---|---|
| Haemorrhoids | about 1 in 4 have had them | 150 studies worldwide; clinic patients and pregnant women are among them, so probably fewer in people at large | PMID 41450176 |
| Diverticular disease | over 5 in 100 are in hospital with an inflamed pouch once in their lifetime | New Zealand, aged 30 and over; many more have pouches without knowing | PMID 31396759 |
| Fatty liver | about 30 in 100 adults have it now; 37 in 100 men and 26 in 100 women over all ages | worldwide, not caused by alcohol | PMID 39094335 |
| Gallstones | 8 in 100 women and 5 in 100 men have them now; at 60, 25 and 15 have or had them | worldwide; at 60, 556 people in Stockholm | PMID 38382725, PMID 8578175 |
| Irritable bowel syndrome | 12 in 100 women and 9 in 100 men by one definition; 4 in 100 overall by a stricter, newer one | adults, more than 30 countries | PMID 32702295 |
| Inguinal hernia | 27 to 43 in 100 men and 3 to 6 in 100 women have an operation for it in their lifetime | Oxford, England, 1976 to 1986, and one county in Minnesota, 1989 to 2008 | PMID 8921464, PMID 23388353 |
| Primary biliary cholangitis | about 2 in 10,000 | 25 countries | PMID 40398833 |
| Barrett's oesophagus or gullet cancer | about 1 in 100 without risk signs and 6 in 100 over 50 have Barrett's | worldwide, seen through a camera; the cancer is not counted here | PMID 31152737 |
| Tooth decay | about 28 in 100 have untreated decay in their adult teeth now | worldwide, 2021, all ages | PMID 40024264 |
| Eosinophilic oesophagitis | about 4 in 10,000 | 15 countries; found more often in recent years | PMID 37331411 |

## For the README: heritability figures that replace "not yet found" (written 2026-12-26, for the module seat)

The entries are in `vocab.yaml`; the README table follows at the next build, and `check rows` fails on these lines until it does.
Each figure is quoted in its paper's note in `corpus/`.

| Report section | Genes overall | Who was studied | Source |
|---|---|---|---|
| Haemorrhoids | 56 to 61 % | 2,060 pairs of women twins, United Kingdom | PMID 15744037 |
| Eosinophilic oesophagitis | about 14.5 %; what the family shared explained 81 % | 63 affected twins and triplets | PMID 25258143 |

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported. Only S also says that the effect is large. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| S | A strong effect that matters by itself, at least double the odds for each copy, and well confirmed. |
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. |
| B | Found in one very large study at the strict standard such studies use; a check in a separate group of people was not made, or did not confirm it. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. The report shows these results in a group of their own, marked lower confidence. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |
