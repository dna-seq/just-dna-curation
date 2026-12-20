# Search ledger

Per module: each query as run, its sources, the date, hits and new hits. A later sweep reruns a module's queries
from its last sweep's date; a changed query is a new line with its reason. A sweep with nothing new is one dated line.

A module is swept once its state in `modules/QUEUE.md` is anything but `waits for REQUIREMENTS.md`; its queries come
from its `REQUIREMENTS.md`.

| Date | Query | Sources | Hits | New | Note |
|---|---|---|---|---|---|

## coronary

No full sweep yet (requirements drafted db59942). Targeted search for the curator (rs5742904, row 1689cae), PubMed:

| Date | Query | Sources | Hits | New | Note |
|---|---|---|---|---|---|
| 2026-11-29 | familial defective apolipoprotein B coronary heart disease risk carriers | PubMed | 22 | 1 | Shen 2010 queued; the rest pre-1998 or clinic series without a risk estimate |
| 2026-11-29 | (APOB p.Arg3527Gln OR R3527Q OR rs5742904) coronary | PubMed | 4218 | 0 | too wide: PubMed expands APOB to every apoB paper; not rerun |
| 2026-11-29 | (familial hypercholesterolemia variant) AND (DiscovEHR OR "UK Biobank" OR "Copenhagen General Population") AND coronary | PubMed | 26 | 2 | Beheshti 2018, Trinder 2020 queued |
| 2026-11-29 | Benn M[Author] familial hypercholesterolemia Copenhagen ischemic heart disease mutations | PubMed | 4 | 1 | Benn 2016 queued |
| 2026-11-29 | familial hypercholesterolemia mutation carriers coronary risk sequencing LDLR APOB PCSK9 cohort (from 2015) | PubMed | 3 | 1 | Khera 2016 queued |

First sweep, 2026-11-30, from 2023 (after the anchors Aragam 2022 and Tcheandjieu 2022):

| Date | Query | Sources | Hits | New | Note |
|---|---|---|---|---|---|
| 2026-11-30 | coronary artery disease[Title] AND (genome-wide[Title] OR GWAS[Title]), 2023-2026 | PubMed | 21 | 2 | de Vries 2025 (preprint), Jain 2024 queued; the rest MR, reviews, cross-trait |
| 2026-11-30 | (coronary OR "myocardial infarction") AND (multi-ancestry OR trans-ancestry OR "Million Veteran") AND genome-wide AND loci, 2023-2026 | PubMed | 85 | 1 | first 20 read; Kavousi 2023 queued; no new CAD GWAS that would replace the anchor |
| 2026-12-13 | both 2026-11-30 queries rerun, PubMed entry date 2026-11-30 to 2026-12-13 | PubMed | 0 | 0 | nothing new |

## lipidmetabolism

First sweep, 2026-11-30, from mid-2022 (after the anchor Graham 2021):

| Date | Query | Sources | Hits | New | Note |
|---|---|---|---|---|---|
| 2026-11-30 | (lipid OR "LDL cholesterol" OR triglycerides OR "lipoprotein(a)") AND (genome-wide[Title] OR GWAS[Title]) AND (multi-ancestry OR "million" OR loci[Title]), 2022-06 to 2026 | PubMed | 97 | 2 | first 20 read; the anchor's author correction and one Qatari LDL locus queued; no new GLGC-scale lipid GWAS |
| 2026-11-30 | (PCSK9 OR APOC3 OR ANGPTL3 OR LPA OR CETP) AND (loss-of-function OR carriers) AND (cohort OR biobank) AND (LDL OR triglyceride OR "lipoprotein(a)" OR coronary), 2022-2026 | PubMed | 83 | 4 | first 8 read; Lacaze 2022, Trudsø 2023, Bourgault 2025, Gobeil 2024 queued |
| 2026-12-13 | both 2026-11-30 queries rerun, PubMed entry date 2026-11-30 to 2026-12-13 | PubMed | 0 | 0 | nothing new |
| 2026-12-16 | (lipid* OR cholesterol OR triglyceride*)[ti] AND GWAS[ti] AND (MVP OR Biobank Japan OR East Asian OR African), 2017-2026, not MR; (lipid levels OR blood lipids OR plasma lipids)[ti] AND (exome* OR sequenc* OR rare variant*)[ti], 2019-2026; Genetics of blood lipids AND Million Veteran Program[ti]; two Lp(a) title searches | PubMed E-utilities | 2 + 12 + 1 + 3 | 5 | the lead's ask (650654987), sources ahead of curation; Koyama 2026 (1.16 million) the main find; no new Lp(a) GWAS beyond Sinnott-Armstrong 2021 |

## thrombophilia

First sweep, 2026-11-30, from 2023 (the anchor Ghouse 2023 and later):

| Date | Query | Sources | Hits | New | Note |
|---|---|---|---|---|---|
| 2026-11-30 | ("venous thromboembolism"[Title] OR "venous thrombosis"[Title] OR "pulmonary embolism"[Title]) AND (genome-wide OR GWAS OR "whole-genome" OR exome) AND (loci OR variants), 2023-2026 | PubMed | 69 | 3 | first 20 read; Hasser 2024, Zhang 2023, Seyerle 2023 queued; the rest MR or cancer |
| 2026-11-30 | ("factor V Leiden" OR "prothrombin G20210A" OR "antithrombin deficiency" OR "protein C deficiency" OR "protein S deficiency") AND (risk OR penetrance) AND (cohort OR biobank OR "population-based"), 2023-2026 | PubMed | 87 | 3 | first 8 read; Ryu 2024, Caiano 2023, Shibeeb 2024 queued |
| 2026-12-13 | both 2026-11-30 queries rerun, PubMed entry date 2026-11-30 to 2026-12-13 | PubMed | 1 | 1 | Sagoo 2026 (SERPINC1, from the second query) queued |

## vo2max

First sweep, 2026-11-30, from mid-2023 (after the anchor Cai 2023):

| Date | Query | Sources | Hits | New | Note |
|---|---|---|---|---|---|
| 2026-11-30 | ("cardiorespiratory fitness" OR VO2max OR "maximal oxygen uptake" OR "aerobic capacity" OR "exercise capacity") AND (genome-wide OR GWAS), 2023-06 to 2026 | PubMed | 21 | 5 | Øvretveit 2025, Joensuu 2026, Semenova 2023, Terekhov 2025, Yang 2023 queued; the rest MR or off topic; no larger fitness GWAS than the anchor |
| 2026-12-13 | the 2026-11-30 query rerun, PubMed entry date 2026-11-30 to 2026-12-13 | PubMed | 0 | 0 | nothing new |

## sleep_rhythm_quirks

First sweep, 2026-12-13, PubMed entry date from 2025-01-01 (after the newest source, Wootton 2023):

| Date | Query | Sources | Hits | New | Note |
|---|---|---|---|---|---|
| 2026-12-13 | (napping OR insomnia OR "restless legs" OR "REM sleep behavior" OR "sleep quality" OR chronotype) AND (genome-wide[Title] OR GWAS[Title]) | PubMed | 72 | 2 | titles filtered by trait keyword, then read; Akçimen 2026 (RLS) and Zimmerman 2026 (insomnia at MEIS1, BTBD9) queued; the rest sleep apnoea, cross-trait, MR or other species |
| 2026-12-13 | (handedness OR "walking pace" OR "reaction time" OR "beat synchronization" OR rhythm) AND (genome-wide[Title] OR GWAS[Title]) | PubMed | 51 | 0 | titles filtered by trait keyword, then read; Scartozzi 2026 (prosody perception, HGG Adv) is speech rhythm, not beat synchronization: not queued |

## big_five_personality_snps

First sweep, 2026-12-13, PubMed entry date from 2026-01-01 (the anchor Schwaba 2026):

| Date | Query | Sources | Hits | New | Note |
|---|---|---|---|---|---|
| 2026-12-13 | (personality OR neuroticism OR extraversion OR agreeableness OR conscientiousness OR openness) AND (genome-wide[Title] OR GWAS[Title]) | PubMed | 551 | 0 | titles read by keyword filter; "openness" pulls in plant and animal genome papers, so rerun without it; no new Big Five GWAS |

## Requests outside a module's sweep

| Date | Module | Query | Sources | Hits | New | Note |
|---|---|---|---|---|---|---|
| 2026-11-29 | vo2max | (COL5A1 OR COL1A1) (tendon OR ligament OR "anterior cruciate" OR injury) meta-analysis | PubMed | 16 | 8 | meta-analyses queued; dog, kidney and osteoporosis hits off topic |
| 2026-11-29 | vo2max | (tendinopathy OR "anterior cruciate ligament" OR "Achilles") genome-wide association study | PubMed | 50 | 2 | Kim 2017 GWAS and Collins 2023 review queued; first 20 read |
| 2026-11-29 | coronary, lipidmetabolism, thrombophilia | alpha-1 antitrypsin (PiZ OR "Z allele" OR PiMZ OR rs28929474 OR rs17580) (coronary OR "ischemic heart disease" OR lipoprotein OR cholesterol OR "venous thromboembolism") | PubMed | 28 | 4 | Riis 2022, Manderstedt 2022, Fawcett 2021, Curjuric 2018 queued; the rest lung, liver or case reports |
| 2026-11-29 | sleep_rhythm_quirks | (Dashti HS[Author] AND daytime napping AND 2021[dp]) OR (Timmins IR[Author] AND walking pace AND 2020[dp]) OR (Niarchou M[Author] AND beat synchronization) OR (Lane JM[Author] AND insomnia AND 2019[dp]) OR (Cuellar-Partida G[Author] AND handedness) | PubMed | 14 | 5 | source studies of the DNA Complete reports |
| 2026-11-29 | sleep_rhythm_quirks | (Didriksen M AND restless legs 2020) OR (Krohn L AND RBD 2022) OR (Wootton RE AND reaction time) OR (Warrier V AND systemizing 2019) OR (Khoury S AND sleep quality 2020) OR (Gervis JE AND bitter taste) OR (Zhu Ebbinghaus genome-wide) | PubMed | 12 | 4 | Warrier 2019 systemizing and Khoury 2020 sleep quality not found |
| 2026-11-29 | sleep_rhythm_quirks | (Wootton[Author] AND "reaction time" AND genome-wide) OR (Warrier V[Author] AND systemizing) OR (Khoury S[Author] AND Sleep[Journal]) | PubMed | 14 | 1 | Wootton 2023; the other two still unknown: the report's citation may be wrong or the paper not in PubMed |
| 2026-11-30 | skin_looks | (Simcoe M[Author] AND eye colour) OR (Liyanage UE[Author] AND melanoma AND 2021[dp]) OR (Hamer MA[Author] AND wrinkles) OR (Teder-Laving M[Author] AND acne) OR (Budu-Aggrey A[Author] AND atopic dermatitis AND 2023[dp]) | PubMed | 19 | 5 | source studies of the DNA Complete reports, with the acne correction |
| 2026-11-30 | skin_looks | (Rosenberg[Author] AND hand eczema AND genome-wide) OR (Tipton CD[Author] AND wound microbiome) OR (Kim B[Author] AND skin pigmentation AND genome-wide AND 2024[dp]) OR (wrinkles AND genome-wide AND Journal of cosmetic science[Journal]) | PubMed | 8 | 4 | hand eczema is Rosenberg 2024, not 2020; Tipton's later wound GWAS (Gabrilska 2025) noted for replication |
| 2026-11-30 | eyes_ears | (Gharahkhani P[Author] AND glaucoma AND 2021[dp]) OR (Lo Faro V[Author] AND glaucoma AND 2024[dp]) OR (Choquet H[Author] AND corneal thickness AND 2020[dp]) OR (Hardcastle AJ[Author] AND keratoconus) OR (Gorman BR[Author] AND Fuchs) | PubMed | 22 | 5 | first 20 read; source studies of the DNA Complete reports |
| 2026-11-30 | eyes_ears | (Simcoe MJ[Author] AND corneal hysteresis) OR (Ramo JT[Author] AND otosclerosis) OR (Bhatt IS[Author] AND tinnitus AND genome-wide) OR (Skuladottir AT[Author] AND vertigo) | PubMed | 8 | 4 | Simcoe 2020 covers both unreadable corneal reports |
| 2026-12-01 | gut_liver_teeth | (Chang X[Author] AND eosinophilic esophagitis AND 2021[dp]) OR (Zheng T[Author] AND hemorrhoidal) OR (Alemany S[Author] AND irritable bowel) OR (Bonfiglio F[Author] AND stool frequency) OR (Wu Y[Author] AND diverticular AND Cell genomics[Journal]) OR (Schwantes-An TH[Author] AND cirrhosis AND 2021[dp]) OR (Wilman HR[Author] AND liver iron) | PubMed | 24 | 8 | first 20 read; source studies, a later stool frequency GWAS and a cirrhosis risk score |
| 2026-12-01 | gut_liver_teeth | (Miao Z[Author] AND fatty liver AND HGG advances[Journal]) OR (Cordell HJ[Author] AND biliary cholangitis AND 2021[dp]) OR (Coltell O[Author] AND bilirubin) OR (Schröder J[Author] AND Barrett) OR (Shungin D[Author] AND caries) OR (Fadista J[Author] AND hernia) OR (Fairfield CJ[Author] AND gallstone) OR (Eijsbouts C[Author] AND irritable bowel) OR (Grgic O[Author] AND dental) | PubMed | 32 | 10 | first 25 read; four reports cite the year before the print year |
| 2026-12-01 | gut_liver_teeth | liver iron genome-wide UK Biobank magnetic resonance 2019 TMPRSS6 HFE | PubMed | 1 | 1 | Wilman 2019, missed by the author query |
| 2026-12-13 | bones_joints_pain | twelve author-and-topic queries, one per DNA Complete report (Choquet migraine, Johnston multisite pain, Suri back pain, Boer osteoarthritis, Morris and Nethander fracture, Wiberg carpal tunnel, Patel trigger finger, Ng Dupuytren, Jones muscle weakness, Atkins frailty, Trajanoska falling) | PubMed E-utilities | 154 | 13 | sixteen queries in all (four reruns for sources the first query missed); every source found; Stanaway 2025 noted as the larger back pain study; the second Boer 2021 record likely its correction |
| 2026-12-13 | heart_vessels | Keaton JM[Author] AND blood pressure AND 2024[dp]; then the PMC copy (PMC11096100) read for its table captions and supplement list | PubMed E-utilities, PMC | 3 | 1 | the model-reviewer's ask (649632748): blood pressure's primary tables first; both reports are one paper |
| 2026-12-13 | skin_looks, bones_joints_pain, gut_liver_teeth | the plan review's checks (649633018): corrections 37076744, 40032882, 34822786 read from PMC; three bilirubin searches: bilirubin[ti] AND (genome-wide OR GWAS OR loci)[ti] 2015:2026; bilirubin[tiab] AND genome-wide AND (biomarkers OR UK Biobank OR serum)[ti]; "Genetics of 35 blood and urine biomarkers"[ti] with bilirubin GWAS meta-analyses 2012:2026 | PubMed E-utilities, PMC | 2 + 15 + 18 | 1 | MR papers and animal GWAS off topic; Sinnott-Armstrong 2021 already in the corpus, queued for bilirubin |
| 2026-12-13 | brain_ageing, heart_vessels | parkinson*[ti] AND (genome-wide OR GWAS)[ti] AND (meta-analysis OR multi-ancestry OR loci)[ti] 2018:2026; (QT OR QTc)[ti] AND (genome-wide OR GWAS OR loci)[ti] 2014:2026 | PubMed E-utilities, PMC | 25 + 25 | 4 | brain_ageing's open Parkinson's source (65f38f4) and the plan review's population QT ask (649707750); replication studies in single populations, preprints, drug-response and animal hits not queued |
| 2026-12-13 | immune_inflammation, metabolism_kidneys | per trait, title words AND (genome-wide OR GWAS OR loci)[ti] 2015:2026, not Mendelian randomization: celiac/coeliac, hay fever/allergic rhinitis/allergic disease, primary biliary, fatty liver/NAFLD/MASLD/steatotic, urate/uric acid/gout; then celiac in Nat Genet 2008:2016, fatty liver in five journals 2018:2026, two title lookups (Trynka, Ferreira) | PubMed E-utilities | 14+14+14+14+14+2+5+1+1 | 9 | the drafts' open sources (107ee42, a2ead7a); PBC already queued (Cordell 2021); celiac has no larger study after 2011; single-population and functional follow-ups not queued |
| 2026-12-14 | skin_looks | (skin colo* OR skin pigmentation OR tanning OR sunburn OR freckl*)[ti] AND (genome-wide OR GWAS OR loci)[ti] 2015:2026; hair colo*[ti] AND (genome-wide OR GWAS OR loci OR genetic)[ti] 2015:2026; tanning response[ti] AND Europeans[ti] | PubMed E-utilities | 15 + 10 + 1 | 3 | Anton's ask (649792294) for content beyond the East Asian pilot; plant, poultry and single-population freckle studies not queued; no large European skin-colour GWAS found; wrong: Liu 2015 (25963972, 17,262 Europeans), pointed out by the model-reviewer (649792539), was missed because "skin color" sits mid-title after "Genetics of" and the [dp] window started at 2015-01; the queue row is corrected |
| 2026-12-14 | skin_looks | Simcoe 2021 supplement for desk #188: Europe PMC supplementaryFiles for PMC7946369 (figures only), PMC bin path (404), science.org suppl (403); then the PMC XML's Methods read for the scale | Europe PMC, PMC, publisher | 3 | 0 | the scale direction is in the main text's Phenotyping paragraph; supplement still unreached |
| 2026-12-14 | validation (RM17) | open genotype-phenotype data for validation: Harvard PGP pages (pgp.med.harvard.edu/data; my.pgp-hms.org fails its TLS host check from here, not bypassed); Koenig 2024 HGDP+1kGP (PMID 38749656) and its data-access statement; gnomAD public bucket listing (hgdp_tgp VCFs, phased BCFs); 1000 Genomes high-coverage FTP; openSNP status | web search, PMC, gnomAD bucket, EBI FTP | - | - | HGDP/1000G reachable without registration (read by region); PGP genome and trait counts unknown until the site can be read; openSNP closed 2025-04-30 with its data deleted; reported in #just-dna-curation > validation (649794424) |
| 2026-12-14 | skin_looks | (IrisPlex OR HIrisPlex)[ti]; eye colo*[ti] AND prediction[ti] AND (model OR system)[ti] 2009:2014; three title lookups (Walsh 2011, Liu 2009, Chaitanya 2018) | PubMed E-utilities | 12 + 6 + 3 | 3 | Anton's ask (649794957) on formulas for computing eye colour; single-population validations noted in the HIrisPlex-S row, not queued one by one |
| 2026-12-14 | coronary | Aragam 2022 lead variants against the seed: GWAS Catalog v2 associations for GCST90132315 (38 listed, too few); list_supplementary (Europe PMC names the files, no URL); Springer static-content URL for MOESM4 (200, 5.2 MB xlsx); ST3, ST17 and ST10 compared with modules/coronary/seed and index/variants.csv | GWAS Catalog, Europe PMC, publisher | 241 + 36 + 897 | 20 | Anton's ask (649932405) to extend coronary; 640 more at 1% FDR left out as sub-threshold; Tcheandjieu 2022 (MVP, multi-ancestry) not yet compared |
| 2026-12-16 | skin_looks | (facial aging OR facial ageing OR perceived age OR wrinkl* OR skin aging OR skin ageing OR photoaging)[ti] AND (genome-wide OR GWAS)[tiab]; (facial aging OR looking older)[tiab] AND UK Biobank AND genome-wide association, not MR; MC1R[ti] AND youthful[ti] | PubMed E-utilities | 20 + 1 + 1 | 2 | the curator's wrinkles scope question (650557217); most hits are Mendelian randomization papers reusing UK Biobank facial-ageing summary statistics, which have no peer-reviewed GWAS paper of their own that the search found; plant and pig hits off topic |
| 2026-12-16 | all modules (heritability), batch 1: sleep, Big Five, coronary, skin, lactose | each module's source GWAS read in PMC for sentences with heritab/h2/twin; twin-study lookups: heritability[ti] personality meta-analysis; restless legs twin/heritability; Mucci 2016 Nordic twin cancers; eye colour twin; hand eczema twin; facial ageing twin | PubMed E-utilities, PMC | 17 papers read + 6 searches | 17 rows | Anton's ask (650560632); written to scout/heritability.csv; unknowns kept as unknown (RLS twin, skin colour twin, wrinkles, hand eczema value, melanoma SNP h2) |
| 2026-12-16 | eyes_ears (heritability) | glaucoma[ti] AND heritability[tiab] AND (twin OR twins OR meta-analysis OR SNP OR family)[tiab], by relevance | PubMed E-utilities | 24 | 1 | Asefa 2019 (31229521), a systematic review, abstract only; Gharahkhani 2021 (33627673) was read for a common-variant value and prints none |
| 2026-12-18 | eyes_ears (heritability) | keratoconus[ti] AND (heritability OR twin OR twins OR genome-wide)[tiab], by relevance; full text of 41526633 and 41380697, abstracts of 31855235 and 32320633 searched for heritab/h2/twin | PubMed E-utilities, Europe PMC | 30 | 0 | the curator ask (650847355): no figure for keratoconus itself; only local SNP heritability per region (41526633) and corneal pachymetry 0.43 in families (35838491, a trait the module does not report); stays unknown |
| 2026-12-19 | gut_liver_teeth (heritability) | the six new traits' source GWAS read for heritab/h2/twin; then per trait (gallstone* OR cholelithiasis)[ti], primary biliary[ti], (fatty liver OR NAFLD OR steatosis OR MASLD)[ti], cirrhosis[ti] AND alcohol*[ti], each AND (heritability OR twin*)[tiab], by relevance | PubMed E-utilities, Europe PMC | 25 + 25 + 25 + 0 | 2 | values for Barrett's, inguinal hernia and tooth decay from their GWAS; gallstones from Nakeeb 2002, fatty liver from Loomba 2015; primary biliary cholangitis has only a twin concordance (not a heritability) and alcohol-related cirrhosis nothing: both stay unknown |
| 2026-12-19 | statin_response (heritability) | statin*[ti] AND (heritability OR twin*)[tiab]; statin*[ti] AND (myopathy OR myalgia OR muscle)[tiab] AND (heritability OR twin*)[tiab], by relevance | PubMed E-utilities | 30 + 0 | 1 | Oni-Orisan 2018 (30354326): LDL response 11.7% in relatives, not significant; muscle symptoms and blood levels nothing, unknown |
| 2026-12-19 | gut_liver_teeth (heritability) | bilirubin[ti] AND (heritability OR twin*)[tiab], by relevance | PubMed E-utilities | 40 | 1 | the module seat ask (652015121): Lin 2003 (12618960), 0.49 in Framingham families |
| 2026-12-19 | gut_liver_teeth (heritability) | Grgic 2023 (36437532) read for heritab/h2/twin; (dental maturation OR dental age OR tooth development OR tooth eruption OR dental development)[tiab] AND (heritability[tiab] OR twin*[ti]), by relevance | PubMed E-utilities, Europe PMC | 30 | 1 | the module seat ask (652019852): Hughes 2007 (18037648) twin 0.71–0.96 for baby incisor timing; Grgic gives 0.248 for infant tooth count only |
| 2026-12-19 | bodybuilding (heritability) | Zempo 2017 (27882617) abstract read for its grip subgroup; Tikkanen 2018 (29691431) reference list via Europe PMC | Europe PMC | 1 + 45 refs | 0 | grip strength 0.56 in relatives is Zempo's isometric grip subgroup, the figure Tikkanen cites; entry now cites the primary |
| 2026-12-20 | all published modules (heritability per report section) | triglyceride*[ti] AND heritability[ti]; ("lipoprotein(a)" OR "Lp(a)")[ti] AND (heritability OR twin*); hair colour/pigmentation AND heritability AND twin*; hand eczema[ti] AND (heritability OR twin*); handedness/left-handed*[ti] AND heritability; handedness[ti] AND genome-wide[ti]; restless legs AND heritability; VO2max/aerobic capacity[ti] AND heritability; athlete status AND heritability AND twin*; tanning[ti] AND genome-wide[ti]; skin colour/tanning AND heritability; loneliness[ti] AND heritability; wellbeing[ti] AND heritability AND meta-analysis; mood instability[ti]; neuroticism item-level; big five AND twin*[ti]; eye colo*[ti] AND heritability AND twin*, by relevance | PubMed E-utilities, Europe PMC | about 120 | 17 | Anton 652998195 (a span per table); figures in 8d8c53e8. Nothing found for European skin colour, eye colour (only a twin concordance), worry alone, statin muscle symptoms and blood levels, keratoconus, PBC, alcohol-related cirrhosis |
| 2026-12-20 | bones_joints_pain (per-trait depth, the lead's 653224019) | migraine[ti] AND (genome-wide association OR GWAS)[ti] 2022:2026; migraine[ti] AND risk loci[ti]; migraine AND 102,084; migraine AND Million Veteran; osteoarthritis[ti] AND (genome-wide OR GWAS)[ti] 2022:2026; osteoarthritis AND Million Veteran Program; fracture[ti] AND (genome-wide OR GWAS)[ti] 2021:2026; carpal tunnel[ti], Dupuytren[ti], trigger finger[ti] AND (genome-wide OR GWAS); back pain[ti], chronic pain[ti], frailty[ti], falls/falling[ti], grip strength/sarcopenia/muscle weakness[ti] AND (genome-wide OR GWAS) | PubMed E-utilities | about 250 | 14 | larger sources for migraine, carpal tunnel, Dupuytren; independent replication cohorts (Million Veteran Program) for migraine and osteoarthritis; other definitions for frailty and chronic pain; nothing larger for back pain (Stanaway 2025 holds), all-site fracture, trigger finger, muscle weakness or falls; 2.5M migraine preprint watched |
| 2026-12-20 | bones_joints_pain (rerun after a miss; the lead's 653228177) | **Method change:** the sweep of 2026-12-13 and this morning's keyed the method words to the title ([ti]), and missed Hatzikotoulas 2025 (Nature, 489,975 osteoarthritis cases), titled "Translational genomics of osteoarthritis…"; the model-reviewer's plan review caught it (653227872). From now on a trait sweep searches the trait and the method in title and abstract ([tiab]) with a word the abstract of a GWAS carries (loci, cases), excludes Mendelian randomisation titles, and reads 40 results by relevance rather than 8. Rerun: migraine[tiab] AND (genome-wide association OR GWAS)[tiab] AND (loci OR locus)[tiab] AND cases[tiab] 2022:2026; (chronic pain OR multisite pain OR back pain)[tiab] AND (genome-wide association OR GWAS)[tiab] AND loci[tiab] 2021:2026; (fracture OR fractures)[tiab] AND (genome-wide association OR GWAS)[tiab] AND loci[tiab] AND cases[tiab] 2019:2026, and again with (biobank OR meta-analysis)[tiab] | PubMed E-utilities | 22 + 64 + 6 + 53 | 4 | migraine: nothing larger than Hautakangas 2022 (a 2026 fine-mapping paper by the same group is smaller); chronic pain: Toikumo 2024 (pain intensity, 598,339 veterans, independent of UK Biobank) and a fibromyalgia study of 2.5 million (another trait); fracture: nothing larger than Morris 2019 and Nethander 2023 |
