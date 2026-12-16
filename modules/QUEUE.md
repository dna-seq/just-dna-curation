# Module queue

Highest priority first. A curator session takes the first module with no holder, writes its seat
name (`curator`, `curator-2`) in `holder`, and clears it when it stops (done, blocked, or the person moved it). One module,
one curator at a time: two sessions writing one module's rows would overwrite each other.

| Priority | Module | Holder | State |
|---|---|---|---|
| 1 | coronary | | 2.4.0 on the test registry (2026-12-14): headlines as the study's OR per copy (curator e457928, model-reviewer cleared 649804487); reports with model-reviewer privately; no production ask open |
| 2 | big_five_personality_snps | | 3.2.6 on the test registry (2026-12-14, direction words in headlines): headlines name the trait (curator b2edb9c, model-reviewer cleared 649791245); 1,568 variants in two sections (D14), tiers A/B/C/U, real per-copy values; 3.2.1 on the test registry, withdrawn from production |
| 3 | sleep_rhythm_quirks | | published to the test registry as test-just-dna-curation/sleep_rhythm_quirks 1.0.4 (2026-12-13), 385 rows, seven traits, real per-copy values, reviewed on two open genomes; production waits on Anton (desk 187) |
| 4 | skin_looks | curator | curating (taken 2026-12-13): eye colour pilot first, per its PROGRESS; requirements drafted 2026-12-13, Anton reads after, defaults in force; new; spec: 0.3.0 built strict 2026-12-14 (hair colour added, 188 variants); 0.2.3 production ask open; (eye colour 49, tanning 18, skin colour Europe 1, skin lightness East Asia 15; model-reviewer cleared 649808952); 0.1.0 a research preview on the polygon |
| 5 | eyes_ears | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 6 | gut_liver_teeth | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 7 | bones_joints_pain | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 8 | heart_vessels | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 9 | brain_ageing | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 10 | mood_mind_habits | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 11 | immune_inflammation | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 12 | metabolism_kidneys | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 13 | cancer_risk | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 14 | lipidmetabolism | | ready (requirements drafted db59942); spec valid strict (2026-11-29) |
| 15 | thrombophilia | | 3.0.0 on the test registry (2026-12-16, all 223 seed variants read, no weights); reports with model-reviewer privately; production as an update of just-dna-seq/thrombophilia 1.1.3 once both pass |
| 16 | vo2max | module | 3.0.0 building (2026-12-16): all 152 seed variants curated, weak evidence flagged; then both genomes, the test registry, the model-reviewer |
| 17 | risk_impulsivity_snps | | not assessed: antonkulaga/risk_impulsivity_snps 2.0.4 on the main registry (474 variants); pull, check against the shared standard, re-curate |
| 18 | longevitymap | | not assessed: just-dna-seq/longevitymap 1.2.3 (528 variants) |
| 19 | cognitive_intelligence | | not assessed: antonkulaga/cognitive_intelligence 2.0.4 (32 variants) |
| 20 | aggression_anger_snps | | not assessed: antonkulaga/aggression_anger_snps 2.0.4 (28 variants) |
| 21 | bodybuilding | module | not assessed: antonkulaga/bodybuilding 1.0.4 (13 variants); next after vo2max (lead 650656810): all 13 variants need re-curation, rs1044299 needs strand_unconfirmed |
| 22 | superhuman | | not assessed: just-dna-seq/superhuman 2.4.3 |
| 23 | smell | | not assessed: antonkulaga/smell 0.1.3 |

States: `waits for REQUIREMENTS.md`, `ready`, `curating`, `blocked: <why>`, `done <version>`.
