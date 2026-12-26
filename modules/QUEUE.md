# Module queue

Highest priority first. A curator session takes the first module with no holder, writes its seat
name (`curator`, `curator-2`) in `holder`, and clears it when it stops (done, blocked, or the person moved it). One module,
one curator at a time: two sessions writing one module's rows would overwrite each other.

| Priority | Module | Holder | State |
|---|---|---|---|
| 1 | coronary | | 2.4.12 in production (the registry's own copy of 2.4.11, misleads at rs527052); 2.4.14 on the test registry (26 Dec) leaves rs527052 out, 351 spots; waits for its page and review |
| 2 | big_five_personality_snps | | 3.2.17 in production; 3.2.19 on the test registry (26 Dec): four X-chromosome results say what they mean for men; waits for its page and review |
| 3 | sleep_rhythm_quirks | | 1.0.17 in production (just-dna-seq, 26 Dec) |
| 4 | skin_looks | curator | 0.4.12 in production (just-dna-seq, 26 Dec); no wrinkles section: the paper that could have reopened it reports perceived facial age (1bee3752) |
| 5 | eyes_ears | curator | 0.3.9 in production, 642 spots; 0.3.10 on the test registry (26 Dec): X-chromosome results for men; waits for its page and review |
| 6 | gut_liver_teeth | curator | 0.3.12 in production; 0.3.13 on the test registry has guideline steps in five results but goes no further: six hernia results on the X chromosome say nothing of men's one copy; 0.3.14 waits for the curator's rows |
| 7 | bones_joints_pain | curator | 0.1.8 in production (26 Dec) |
| 8 | heart_vessels | curator | 0.1.4 in production, its first public version (just-dna-seq, 26 Dec): blood pressure only; the other traits follow |
| 9 | brain_ageing | curator | 0.1.4 in production (26 Dec) |
| 10 | mood_mind_habits | curator | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 11 | immune_inflammation | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 12 | metabolism_kidneys | curator | 0.1.3 in production (just-dna-seq, 26 Dec): urate and kidney stones; the other traits follow |
| 13 | cancer_risk | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 14 | lipidmetabolism | | 3.0.14 in production; 3.0.15 on the test registry (26 Dec), waits for its page and review |
| 15 | thrombophilia | | 3.0.10 in production; 3.0.11 on the test registry is held (27 Dec): the contraception guidance gives two results an ancestry label that no study supports; 3.0.12 waits for the curator's rows |
| 16 | vo2max | | 3.0.7 in production (just-dna-seq, 26 Dec), the three deletions written backwards corrected; 152 variants, weak evidence flagged |
| 17 | risk_impulsivity_snps | | not assessed: antonkulaga/risk_impulsivity_snps 2.0.4 on the main registry (474 variants); pull, check against the shared standard, re-curate |
| 18 | longevitymap | | 3.0.1 in production (just-dna-seq, 16 Dec), re-curated; reports on both genomes checked by the model-reviewer 14 Dec; open: the evidence-tier legend |
| 19 | cognitive_intelligence | | 3.0.6 in production (26 Dec) |
| 20 | aggression_anger_snps | | not assessed: antonkulaga/aggression_anger_snps 2.0.4 (28 variants) |
| 21 | bodybuilding | | 2.0.9 in production, 244 variants (26 Dec) |
| 22 | superhuman | | not assessed: just-dna-seq/superhuman 2.4.3 |
| 23 | smell | | not assessed: antonkulaga/smell 0.1.3 |
| 24 | statin_response | curator | 0.3.8 in production (just-dna-seq, 26 Dec); next: the direction of the SLCO1B1 medicine rows |
| 25 | drug_response | curator | 0.1.3 in production (25 Dec; re-published by the registry as 0.1.4), which repairs the missing CYP2C19 *2 result and adds *38; the other eleven panels are seeded and wait on vocab.yaml release_drugs |
| 26 | dog_traits | curator | ten rows, never published; the spec states its species since 26 Dec. It compiles on ROS_Cfam_1.0 in a rehearsal; the switch waits for two checks to read the rows' own assembly, and a publish for the run on a real dog |

States: `waits for REQUIREMENTS.md`, `ready`, `curating`, `blocked: <why>`, `done <version>`.
