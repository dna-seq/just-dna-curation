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

## v6: grouping from the DNA Complete sources, without what we have (2026-11-29)

The maintainer: "you have to scout what we can get from dna complete in terms of source and interesting positions and
then update your new grouping suggestion also do not duplicate what we already have". The genome behind the reports
is open-sourced by its owner (the maintainer, same day).

**What was taken**: all 153 reports read (9 returned no text from Drive: corneal hysteresis and resistance, coronary
artery disease, depression, prostate cancer, resting heart rate, TSH (Williams), type 2 diabetes (Vujkovic),
waist-to-hip ratio). Per report: the source GWAS, the report's own category, the variant count the study states, and
every rsID in the text. Table: `scout/dna-complete/sources.csv`. The PDF text is scrambled and often cut short, so
rsIDs found run below the stated count in many reports, and gene, effect and p-value per variant are mostly not
recoverable from it. **The source study is the reliable output**: a module takes its lead variants from the GWAS
itself (its supplement or the GWAS Catalog), not from the report text.

**Against what we have**: 4,044 distinct rsIDs, of which 280 are already in a module of ours (this repository's four,
or a module on the public or test registry, the three ClinVar-sized ones aside). Nearly all of the overlap sits in
reports we should not duplicate:

| Report | Already ours in |
|---|---|
| Longevity, healthspan, parental lifespan (Timmers 2020), healthy aging (Rosoff 2023) | longevitymap 2.0 (46 of 50) |
| ADHD (Demontis 2023) | `winternewt/adhd_gwas_loci` (26 of 26) |
| Cardiorespiratory fitness (Cai 2023) | vo2max (12 of 13) |
| Fish, licorice, cinnamon smell (Gisladottir 2020) | `smell_predisposition` (3 of 3) |
| Skin aging (Low 2021) | `skin_quality` (5 of 5) |
| Coronary artery disease (Koyama 2020) | coronary (unread report; our module covers the trait) |

Everything else is new to us: 140-odd studies, about 3,700 positions.

**The grouping, v5 refined by the sources** (stated variants are the studies' own counts):

| # | Module | Studies | Variants stated | Sources (first author, year) |
|---|---|---|---|---|
| 1 | Sleep, rhythm and quirks | 13 | ~480 | napping Dashti 2021, insomnia Lane 2019, restless legs Didriksen 2020, REM sleep Krohn 2022, sleep quality Khoury 2020, left-handedness and ambidexterity Cuellar-Partida 2020, beat synchronization Niarchou 2022, walking pace Timmins 2020, reaction time Wootton 2023, Ebbinghaus illusion Zhu 2020, bitter taste Gervis 2023, systemizing Warrier 2019 |
| 2 | Skin and looks | 9 | ~350 | eye colour Simcoe 2021, pigmentation Kim 2024, melanoma Liyanage 2021, wrinkles Hamer 2018 and Kim 2021, acne Teder-Laving 2023, atopic dermatitis Budu-Aggrey 2023, hand eczema Rosenberg 2020, wound microbiome Tipton 2020 |
| 3 | Eyes and ears | 10 | ~380 | glaucoma Gharahkhani 2021 and Lo Faro 2024, corneal thickness Choquet 2020, keratoconus Hardcastle 2021, Fuchs dystrophy Gorman 2024, corneal hysteresis Simcoe 2020, otosclerosis Ramo 2023, tinnitus Bhatt 2022, vertigo Skuladottir 2021 |
| 4 | Gut, liver and teeth | 16 | ~680 | hemorrhoids Zheng 2021, diverticular disease Wu 2023, IBS Eijsbouts 2021 and Alemany 2023, stool frequency Bonfiglio 2021, hernias Fadista 2022, Barrett's Schroder 2022, eosinophilic esophagitis Chang 2021, gallstones Fairfield 2021, fatty liver Miao 2021, alcohol cirrhosis Schwantes-An 2020, biliary cholangitis Cordell 2021, bilirubin Coltell 2019, liver iron Wilman 2019, caries Shungin 2019, dental development Grgic 2022 |
| 5 | Bones, joints and pain | 12 | ~270 | migraine Choquet 2021, multisite pain Johnston 2019, back pain Suri 2018, osteoarthritis Boer 2021, fractures Morris 2018 and Nethander 2023, carpal tunnel Wiberg 2019, trigger finger Patel 2022, Dupuytren's Ng 2017, muscle weakness Jones 2021, frailty Atkins 2021, falling Trajanoska 2020 |
| 6 | Mood, mind and habits | 20 | ~440 | bipolar Mullins 2021, anxiety Meier 2019 and Li 2023, PTSD Maihofer 2021 and Stein 2021 (3), depression Meng 2024, Tourette's Yu 2019, dyslexia Doust 2022, autism Matoba 2020, problematic alcohol use Zhou 2023, addiction Hatoum 2023, nicotine Quach 2020, cannabis Johnson 2020, gambling Lind 2012, binge eating Burstein 2023, sensation seeking Sanchez-Roige 2023, physical activity Klimentidis 2018, age at first birth Mills 2021, childlessness Mathieson 2023 |
| 7 | Brain ageing | 14 | ~220 | Alzheimer's Wightman 2021 and Dalmasso 2024, resilience to Alzheimer's Dumitrescu 2020, AD proteins Oatman 2023, Lewy body Chia 2021, Creutzfeldt-Jakob Jones 2020, small vessel disease Sargurupremraj 2020, lacunar stroke Traylor 2021, ischemic stroke Surakka 2023, white matter lesions Armstrong 2020, brain volume Jansen 2020, intracranial volume Nawaz 2022, connectivity Wainberg 2024, epilepsy Song 2021 |
| 8 | Immune and inflammation | 16 | ~570 | lupus Wang 2021, rheumatoid arthritis Ishigaki 2022, autoimmune thyroid Saevarsdottir 2020, type 1 diabetes Chiou 2021, IgA nephropathy Kiryluk 2023, Addison's Eriksson 2021, myasthenia Chia 2022, pernicious anaemia Laisk 2021, critical COVID-19 Pairo-Castineira 2020 and 2023, upper respiratory Saarentaus 2023, asthma-COPD John 2021, pulmonary fibrosis Partanen 2022, inflammatory proteins Hillary 2020, IL18 and S100B Wang 2020 |
| 9 | Heart and vessels | 15 | ~590 | atrial fibrillation Miyazawa 2023, blood pressure Keaton 2024 (2), heart failure Rasooly 2023, LV wall thickness Ning 2023, aortic stenosis Small 2023, hypertrophic cardiomyopathy Harper 2021, long QT Lahrouchi 2020, syncope Aegisdottir 2023, heart rate variability Tegegne 2023, resting heart rate van de Vegte 2023, varicose veins Levin 2023, fibromuscular dysplasia Georges 2021, homocysteine (MTHFR) Liu 2021; coronary calcium Kavousi 2023 goes to our coronary |
| 10 | Metabolism and kidneys | 11 | ~225 | type 2 diabetes Vujkovic 2020, Walters 2023, youth Srinivasan 2021; waist-to-hip Lotta 2018, kidney stones Hao 2023, TSH Zhou 2020 and Williams 2023, eicosanoids Rhee 2023, metabolome Feofanova 2020, mtDNA copy number Guyatt 2019, heteroplasmy Nandakumar 2021 |
| 11 | Cancer risk (low action) | 5 | ~115 | testicular Pluta 2021, lung Gorman 2024, aerodigestive Lesseur 2021, male breast Maguire 2020, prostate Conti 2021 |

Drugs and diet (v5's 9) has no DNA Complete source; it stays from v2.

Order: 1, 2, 3 (curiosity and new ground, many common variants each), 4 and 5 (everyday complaints, the largest new
sets), then 9, 7, 6, 8, 10; 11 last. Before a module is built, its studies are checked for overlap with each other
(one locus reported by two studies of one trait is one row) and each study's lead variants are taken from the study.

## How a DNA Complete report is built (one report read, 2026-11-29)

Read at the maintainer's request ("Please read content of repirts"); one report read whole (primary open-angle
glaucoma, Lo Faro 2024). Only its structure is kept here; no person's result, genotype or kit id.

- **One study, all its lead variants.** The report takes every genome-wide significant lead variant the GWAS
  published (62 here, common and rare, several under 1% frequency such as MYOC and F5), with the gene, the effect size,
  the variant frequency and the p-value of each.
- **A score and a percentile.** It sums the effect sizes over the person's alleles (twice for a homozygote) and ranks
  the sum against the service's own customers, as a percentile ("above average" from the 80th). It warns that about
  10% of anyone's reports fall above the 90th percentile by chance, and that lifestyle is not in the score.
- **Plain-language frame.** A description of the condition, the study's design and size, a "did you know", and one
  general action line where there is one (here: regular eye exams).
- **Grouped by body system.** The report carries a category label ("Eyes"), so the service sorts its ~150 reports
  by system, as v5 does.

What it means for us:

- A module built this way is large by nature: one GWAS gives tens of rows. So v5's modules can each hold several
  GWAS without running thin, which answers "group them larger" without overgrouping.
- What we would do better: our rows carry the tier, the quote and the replication, which the report does not; we can
  say which variant is a large-effect rare one (MYOC, F5) apart from the many small ones, where the report folds them
  into one sum; and we can name the action per section.
- What we cannot copy: the percentile against a customer database. A score against a public reference panel
  (1000 Genomes, gnomAD) is the honest equivalent, and `just-prs` in this organisation already computes scores.

## v5: in between (the maintainer, 2026-11-29: "Maybe now you overdid grouping, maybe smth in-between")

Eleven modules: v3's fourteen were too small, v4's six too broad. A module here is one thing a person would look up
("my skin", "my sleep"), with several GWAS under it, so each still gives most people many results.

| # | Module | What it holds | Ours today |
|---|---|---|---|
| 1 | Skin, hair and looks | skin ageing, wrinkles, acne, eczema, pigmentation, eye colour, red hair, freckles, hair loss | partial: test skin and alopecia modules |
| 2 | Senses | glaucoma, keratoconus, cornea, tinnitus, vertigo, otosclerosis, taste, smell, coriander, asparagus | partial: taste and smell modules |
| 3 | Gut and digestion | IBS, gallstones, diverticular disease, hemorrhoids, hernias, stool frequency, Barrett's, celiac, dental caries | partial: test gut-brain module |
| 4 | Pain, bones and joints | migraine, back pain, multisite pain, osteoarthritis, carpal tunnel, trigger finger, Dupuytren's, fractures, bone density | new |
| 5 | Sleep, rhythm and quirks | chronotype, insomnia, napping, restless legs, handedness, beat synchronization, reaction time, photic sneeze, motion sickness | new |
| 6 | Mood and mind | anxiety, depression, PTSD, ADHD, autism, addiction, cognition | partial: public ADHD, personality, cognition |
| 7 | Brain ageing | Alzheimer's beyond APOE, Parkinson's, Lewy body dementia, small vessel disease | partial: test Alzheimer's, apoe_epsilon |
| 8 | Immune and allergy | rheumatoid arthritis, lupus, thyroid, asthma, hay fever, myasthenia, biliary cholangitis | new |
| 9 | Drugs and diet | CPIC drug genes, G6PD; lactose, caffeine, alcohol flush, vitamin D, B12 | partial: pharmgkb, lactose, fut2 |
| 10 | Heart and vessels | atrial fibrillation, blood pressure, heart failure, stroke, varicose veins, aortic stenosis | partial: our coronary and lipid stay apart |
| 11 | Metabolism and liver | type 2 diabetes, weight and waist, fatty liver, urate and gout, kidney stones | partial: test diabetes module |

Order: 5, 1, 2 first (curiosity and new ground), then 9 (most actionable), 4, 3, 7, 6, 10, 11, 8.

## v4: six large modules (the maintainer, 2026-11-29: "So far the modules you suggest are two small you have to group them larger.")

v3's fourteen groups merged into six, each spanning many GWAS so that every person gets dozens of results in it.
Each sub-topic stays a section (a category) inside its module, so the report still reads by topic.

| # | Module | Sections (from v2 and v3) | Ours today |
|---|---|---|---|
| 1 | Everyday body | eyes, skin and hair, digestion, pain and joints, teeth, ears and balance | partial: test skin and dermatology modules |
| 2 | You, the curious | appearance (eye colour, pigmentation, red hair, freckles), senses (taste, smell, coriander, asparagus), sleep and rhythm, quirks (handedness, beat sync, reaction time, walking pace, photic sneeze, earwax, motion sickness) | partial: taste, smell modules (extend) |
| 3 | Brain and mind | mood and anxiety, PTSD, ADHD and autism, addiction, neurodegeneration (Alzheimer's beyond APOE, Parkinson's, Lewy body), cognition | partial: public ADHD, personality, cognition; test Alzheimer's |
| 4 | Immune and autoimmune | rheumatoid arthritis, lupus, thyroid, celiac, myasthenia, biliary cholangitis, IgA nephropathy, pernicious anaemia, atopy and asthma | new |
| 5 | Drugs and diet | CPIC level A drug genes, G6PD, HLA-B*58:01; lactose, caffeine, alcohol flush, vitamin D, B12 | partial: pharmgkb, lactose, fut2 (extend) |
| 6 | Heart, metabolism and ageing | atrial fibrillation, blood pressure, heart failure, stroke, varicose veins; diabetes, fatty liver, urate and gout, kidney stones; longevity, frailty | partial: our coronary and lipid stay as they are; this one holds what they do not |

Suggested order: 2 and 1 first (people come for curiosity, and both are new ground with common variants), then 5
(most actionable), 3, 6, 4.

## v3: what a commercial report covers (DNA Complete, 2026-11-29)

The maintainer shared a set of DNA Complete reports (a commercial whole-genome service) to mine for ideas. Only the
report titles were read: each names a trait and the one GWAS behind it, as "Trait (First author, year)". About 150
reports. No genotype, result, file or name from it is kept here.

**What it shows**: the service reports one polygenic score per published GWAS, across almost every body system, and
leans heavily on curiosity and everyday complaints, not only disease. That is the shape our grouping rule wants:
many common variants per module, grouped by body system, so most people get a result in each.

Its topics, grouped as modules we could build, with what we have:

| Module | Its topics (one GWAS each) | Ours |
|---|---|---|
| Eyes | glaucoma (2 GWAS), keratoconus, corneal thickness and dystrophy, eye colour | new |
| Skin and hair | acne, wrinkles (2), skin ageing, pigmentation, melanoma, atopic dermatitis, hand eczema | partial: test `skin_quality`, `dermatology_alopecia` |
| Digestion | IBS (2), gallstones, diverticular disease, hemorrhoids, hernias, stool frequency, Barrett's, eosinophilic esophagitis | partial: test `gut_brain_microbiome` |
| Pain and joints | migraine, chronic back pain, multisite pain, pain susceptibility, osteoarthritis, carpal tunnel, trigger finger, Dupuytren's | new |
| Sleep | insomnia, napping, sleep quality, restless legs, REM sleep behaviour | new (v2's sleep and rhythm) |
| Curiosity: mind and body | left-handedness, ambidexterity, beat synchronization, reaction time, walking pace, Ebbinghaus illusion, systemizing | new |
| Curiosity: senses | bitter taste, fish, licorice and cinnamon smell | partial: taste and smell modules |
| Mental health | anxiety (2), depression, PTSD (4), bipolar, ADHD, autism, Tourette's, addiction, gambling, binge eating | partial: public ADHD, personality, risk-taking |
| Heart and vessels | atrial fibrillation, blood pressure (2), heart failure, aortic stenosis, coronary calcium, stroke, varicose veins, long QT | partial: our coronary; the rest new |
| Ageing and longevity | longevity, parental lifespan, healthspan, healthy aging, frailty, falling, muscle weakness | partial: longevitymap |
| Metabolic | type 2 diabetes (3), waist-to-hip ratio, fatty liver, kidney stones, bilirubin, liver iron | partial: test `diabetes_genetics` |
| Immune and autoimmune | rheumatoid arthritis, lupus, autoimmune thyroid, myasthenia gravis, primary biliary cholangitis, IgA nephropathy, pernicious anemia, Addison's | new |
| Ears and balance | tinnitus, vertigo, otosclerosis | new |
| Teeth | dental caries, dental development | new |

Cancers (prostate, lung, melanoma, male breast, testicular), brain imaging traits and blood proteins are in it too;
they report polygenic risk with little a person can do, so they rank low here.

**What it changes in v2**: the body-system grouping becomes the main plan. Eyes, pain and joints, digestion, sleep and
the curiosity module gain a ready list of source GWAS, one per trait, to take lead variants from. The first five to
build, by action and coverage: eyes (glaucoma screening is the action), sleep, pain and joints, digestion, curiosity.
Each needs its GWAS read for how many replicated lead variants it gives.

## v2: composition (the maintainer, 2026-11-29)

The maintainer: "If something can extend existing modules just run curator to do it. Regarding new modules think
about best composition as module with too little or too rare snps might confuse the user. Also think about
curiousity based modules".

**The rule taken from it**: a new module carries enough common variants that most people get a result in it. A topic
of one or two genes, or of rare variants only, joins a bigger module instead of standing alone. v1's ideas regrouped:

| Module | Folds in | Why it holds together |
|---|---|---|
| Drug response | CPIC level A genes; G6PD; HLA-B*58:01 (allopurinol) | most people carry at least one drug-relevant genotype |
| Food and nutrition | lactose, FUT2 (B12), caffeine, alcohol flush, celiac HLA, vitamin D | common variants, one action each |
| Brain and eye ageing | macular degeneration, Alzheimer's beyond APOE, Parkinson's | the poll's three top-interest topics; common loci plus rare LRRK2/GBA1 |
| Metabolic | type 2 diabetes, weight, urate and gout | common GWAS loci, shared actions |
| Curiosity: body and senses | below | common variants, no medical weight, fun to read |
| Curiosity: sleep and rhythm | chronotype, sleep duration, napping | many common loci |

Dropped as modules of their own: G6PD (into drug response), gout (into metabolic and drug response), alpha-1
antitrypsin (two variants, Z and S: too thin; SERPINA1 already sits in three of our specs, so a curator looks at it there).

**Extensions, to the curator rather than new modules**: tendon and injury variants into vo2max (weak, candidate-gene
evidence, so only what replicates); statin response is already in lipidmetabolism (SLCO1B1). Ideas that extend
modules outside this repository (lactose, apoe_epsilon, bodybuilding) need the module pulled in first
(`curate pull`), which adds a row to `modules/QUEUE.md`.

**What each idea extends** (for the curator's `curate pull`; registry and version as listed 2026-11-29):

| Idea | Extends | Registry | Version |
|---|---|---|---|
| Food and nutrition | `eric-mods/lactose_tolerance` (also `antonkulaga/fut2_secretor`) | public | 1.0.3 (1.1.1) |
| Alzheimer's beyond APOE | `test-sheep/test_late_onset_alzheimers_kunkle2019` (also `antonkulaga/apoe_epsilon`, public 1.1.1) | test | 0.1.1 |
| Type 2 diabetes and weight | `livia-zaharia/diabetes_genetics` (also `test-sheep/test_fto_bmi_trace`, test 0.1.1) | test | 0.1.1 |
| Tendon and injury | `vo2max` (this repository) | here | |
| Drug response | `just-dna-seq/pharmgkb` (0 variants in the catalog; the ClawBio one-gene test modules are its parts) | public | 1.0.1 |
| Curiosity: senses | `livia-zaharia/taste_predisposition`, `livia-zaharia/smell_predisposition` (test), `antonkulaga/smell` (public 0.1.1) | test | 0.3.1, 0.2.1 |
| Brain and eye ageing, metabolic urate, curiosity appearance, sleep and rhythm | nothing: new modules | | |

A test-registry module is the newer draft of some public ones (`test-curated-mau/*`); pull the public one only where
no test draft exists.

**Curiosity modules**: traits people like to read about themselves, with common variants and published GWAS. Leads
to verify, not yet read: earwax type (ABCC11), eye colour (HERC2/OCA2), red hair and freckles (MC1R), photic sneeze,
coriander taste (OR6A2), asparagus smell, motion sickness, chronotype. Ours already: taste and smell (test registry,
`taste_predisposition`, `smell_predisposition`; public `smell`), so senses extend those, and appearance plus quirks
make a new module. The registry's downloads (personality 184, aggression 143) say curiosity draws people.

## v1: the ranked list (superseded by v2's grouping)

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
