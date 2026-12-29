# Module queue

Highest priority first. A curator session takes the first module with no holder, writes its seat
name (`curator`, `curator-2`) in `holder`, and clears it when it stops (done, blocked, or the person moved it). One module,
one curator at a time: two sessions writing one module's rows would overwrite each other.

| Priority | Module | Holder | State |
|---|---|---|---|
| 1 | coronary | | 2.4.17 in production, 351 spots (27 Dec); 2.4.19 with three next steps marked is on the test registry and waits for its page and review |
| 2 | big_five_personality_snps | | 3.2.20 in production (27 Dec) |
| 3 | sleep_rhythm_quirks | | 1.0.18 in production (just-dna-seq, 27 Dec) |
| 4 | skin_looks | curator | 0.4.12 in production (just-dna-seq, 26 Dec); no wrinkles section: the paper that could have reopened it reports perceived facial age (1bee3752); 0.4.14 on the test registry (29 Dec), with per-copy wording settled, waits for its page and review |
| 5 | eyes_ears | curator | 0.3.11 in production, 642 spots (27 Dec); 0.3.14 on the test registry (29 Dec), with thirteen headlines corrected, waits for its page and review |
| 6 | gut_liver_teeth | curator | 0.3.16 in production (29 Dec), with two next steps marked; 0.3.17 on the test registry, where 209 results say that their figure is per copy, waits for its page and review |
| 7 | bones_joints_pain | curator | 0.1.9 in production (27 Dec) |
| 8 | heart_vessels | curator | 0.1.6 in production (just-dna-seq, 28 Dec): blood pressure and atrial fibrillation; the other traits follow |
| 9 | brain_ageing | curator | 0.1.4 in production (26 Dec) |
| 10 | mood_mind_habits | curator | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 11 | immune_inflammation | curator | on hold on Anton's word (28 Dec: the chart's figures and the cat and dog reports come first); was ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 12 | metabolism_kidneys | curator | 0.1.5 in production (just-dna-seq, 28 Dec): urate, kidney stones and type 2 diabetes; the other traits follow |
| 13 | cancer_risk | curator | 0.1.1 in production, its first public version (just-dna-seq, 28 Dec), a research report: prostate cancer only, each result a study's estimate; the other cancers follow |
| 14 | lipidmetabolism | | 3.0.17 in production (29 Dec), with the step marked at two results |
| 15 | thrombophilia | | 3.0.15 in production (just-dna-seq, 29 Dec): two results with their next step marked; published before its page review, as decided for this module |
| 16 | vo2max | | 3.0.7 in production (just-dna-seq, 26 Dec), the three deletions written backwards corrected; 152 variants, weak evidence flagged |
| 17 | risk_impulsivity_snps | | not assessed: antonkulaga/risk_impulsivity_snps 2.0.4 on the main registry (474 variants); pull, check against the shared standard, re-curate |
| 18 | longevitymap | | 3.0.1 in production (just-dna-seq, 16 Dec), re-curated; reports on both genomes checked by the model-reviewer 14 Dec; open: the evidence-tier legend |
| 19 | cognitive_intelligence | | 3.0.6 in production (26 Dec) |
| 20 | aggression_anger_snps | | not assessed: antonkulaga/aggression_anger_snps 2.0.4 (28 variants) |
| 21 | bodybuilding | | 2.0.9 in production, 244 variants (26 Dec) |
| 22 | superhuman | | not assessed: just-dna-seq/superhuman 2.4.3 |
| 23 | smell | | not assessed: antonkulaga/smell 0.1.3 |
| 24 | statin_response | curator | 0.3.8 in production (just-dna-seq, 26 Dec); next: the direction of the SLCO1B1 medicine rows |
| 25 | drug_response | curator | seven medicines through CYP2C19 in production (0.2.1 of 27 Dec, republished by the registry as 0.2.2); no new release: on seven real genomes CYP2D6 cannot be read and TPMT gives no called pair, so their thirteen medicines wait (0.3.3 on the test registry is the record) |
| 26 | dog_traits | curator | 55 places written; 0.1.2 on the test registry (45 places) passed its review on eight real dogs 29 Dec; 0.1.3 with all 55 and the males-only marks is on the test registry since 29 Dec, waits for its run on real dogs and the review, and is meant as the first public version; the rest of 87 candidates follow |
| 27 | cat_traits | curator | 0.1.4 in production 29 Dec (38 places, 26 genes; 0.1.3 was the first release the same day), cleared on a run of six real cats |
| 28 | reproductive_health | | on hold on Anton's word (28 Dec: the chart's figures and the cat and dog reports come first); then waits for REQUIREMENTS.md: endometriosis, uterine fibroids, polycystic ovary syndrome, heavy periods, prolapse and enlarged prostate fit no module (the scout, 28 Dec); studies in `scout/leads/largest-study-per-illness.tsv`; the name is a working one |

States: `waits for REQUIREMENTS.md`, `ready`, `curating`, `blocked: <why>`, `done <version>`.
