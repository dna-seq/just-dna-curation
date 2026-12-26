# Module queue

Highest priority first. A curator session takes the first module with no holder, writes its seat
name (`curator`, `curator-2`) in `holder`, and clears it when it stops (done, blocked, or the person moved it). One module,
one curator at a time: two sessions writing one module's rows would overwrite each other.

| Priority | Module | Holder | State |
|---|---|---|---|
| 1 | coronary | | 2.4.11 in production (just-dna-seq, 26 Dec); the registry re-published it as 2.4.12 for format 0.14, same content |
| 2 | big_five_personality_snps | | 3.2.8 in production (20 Dec; re-published by the registry up to 3.2.11); 3.2.16 on the test registry, held in review 26 Dec, the next version waits on the curator |
| 3 | sleep_rhythm_quirks | | 1.0.17 in production (just-dna-seq, 26 Dec) |
| 4 | skin_looks | curator | 0.4.11 in production (just-dna-seq, 26 Dec); no wrinkles section: the paper that could have reopened it reports perceived facial age (1bee3752) |
| 5 | eyes_ears | curator | 0.3.4 in production (just-dna-seq, 26 Dec); the next version waits on the curator's points |
| 6 | gut_liver_teeth | curator | 0.3.3 in production (19 Dec; re-published by the registry up to 0.3.6); 0.3.10 on the test registry, held in review 26 Dec, the next version waits on the curator |
| 7 | bones_joints_pain | curator | 0.1.3 in production (25 Dec; re-published by the registry as 0.1.4); 0.1.6 on the test registry, held in review 26 Dec, the next version waits on the curator |
| 8 | heart_vessels | curator | 0.1.4 in production, its first public version (just-dna-seq, 26 Dec): blood pressure only; the other traits follow |
| 9 | brain_ageing | curator | 0.1.3 in production, its first public version (just-dna-seq, 26 Dec) |
| 10 | mood_mind_habits | curator | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 11 | immune_inflammation | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 12 | metabolism_kidneys | curator | 0.1.3 in production (just-dna-seq, 26 Dec): urate and kidney stones; the other traits follow |
| 13 | cancer_risk | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 14 | lipidmetabolism | | 3.0.12 in production (25 Dec; re-published by the registry as 3.0.13); the next version waits on the curator's points |
| 15 | thrombophilia | | 3.0.8 in production (25 Dec; re-published by the registry as 3.0.9) |
| 16 | vo2max | | 3.0.7 in production (just-dna-seq, 26 Dec), the three deletions written backwards corrected; 152 variants, weak evidence flagged |
| 17 | risk_impulsivity_snps | | not assessed: antonkulaga/risk_impulsivity_snps 2.0.4 on the main registry (474 variants); pull, check against the shared standard, re-curate |
| 18 | longevitymap | | 3.0.1 in production (just-dna-seq, 16 Dec), re-curated; reports on both genomes checked by the model-reviewer 14 Dec; open: the evidence-tier legend |
| 19 | cognitive_intelligence | | 3.0.2 in production (25 Dec; re-published by the registry as 3.0.3); 3.0.4 held (26 Dec) on the memory section's name and its heritability sentence, 3.0.5 after the curator's two lines |
| 20 | aggression_anger_snps | | not assessed: antonkulaga/aggression_anger_snps 2.0.4 (28 variants) |
| 21 | bodybuilding | | 2.0.6 in production, 244 variants (25 Dec; re-published by the registry as 2.0.7) |
| 22 | superhuman | | not assessed: just-dna-seq/superhuman 2.4.3 |
| 23 | smell | | not assessed: antonkulaga/smell 0.1.3 |
| 24 | statin_response | curator | 0.3.7 in production (just-dna-seq, 26 Dec) |
| 25 | drug_response | curator | 0.1.3 in production (25 Dec; re-published by the registry as 0.1.4), which repairs the missing CYP2C19 *2 result and adds *38; the other eleven panels are seeded and wait on vocab.yaml release_drugs |
| 26 | dog_traits | curator | ten rows, never published; the spec states its species since 26 Dec. It compiles on ROS_Cfam_1.0 in a rehearsal; the switch waits for two checks to read the rows' own assembly, and a publish for the run on a real dog |

States: `waits for REQUIREMENTS.md`, `ready`, `curating`, `blocked: <why>`, `done <version>`.
