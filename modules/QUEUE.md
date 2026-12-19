# Module queue

Highest priority first. A curator session takes the first module with no holder, writes its seat
name (`curator`, `curator-2`) in `holder`, and clears it when it stops (done, blocked, or the person moved it). One module,
one curator at a time: two sessions writing one module's rows would overwrite each other.

| Priority | Module | Holder | State |
|---|---|---|---|
| 1 | coronary | module | 2.4.1 on the test registry (2026-12-16, ebaa4710): three polygenic scores added, both genomes rendered, with the model-reviewer; PGS003725 shows no percentile until just-prs releases its quarantined reference distribution; production after the pass |
| 2 | big_five_personality_snps | | 3.2.6 on the test registry (2026-12-14, direction words in headlines): headlines name the trait (curator b2edb9c, model-reviewer cleared 649791245); 1,568 variants in two sections (D14), tiers A/B/C/U, real per-copy values; 3.2.1 on the test registry, withdrawn from production |
| 3 | sleep_rhythm_quirks | | published to the test registry as test-just-dna-curation/sleep_rhythm_quirks 1.0.4 (2026-12-13), 385 rows, seven traits, real per-copy values, reviewed on two open genomes; production waits on Anton (desk 187) |
| 4 | skin_looks | curator | curating (taken 2026-12-13): eye colour pilot first, per its PROGRESS; requirements drafted 2026-12-13, Anton reads after, defaults in force; new; spec: 0.3.0 built strict 2026-12-14 (hair colour added, 188 variants); 0.2.3 production ask open; (eye colour 49, tanning 18, skin colour Europe 1, skin lightness East Asia 15; model-reviewer cleared 649808952); 0.1.0 a research preview on the polygon |
| 5 | eyes_ears | curator | curating (taken 2026-12-16; glaucoma and cornea first, ears and balance later); requirements drafted 2026-12-13, Anton reads after, defaults in force; new, no published version; spec: no table yet; 0.1.0 on the test registry (2026-12-16, ab063418), both genomes run, with the model-reviewer |
| 6 | gut_liver_teeth | curator | curating (taken 2026-12-18; liver iron first); requirements drafted 2026-12-13, Anton reads after, defaults in force; new, no published version; spec: no table yet |
| 7 | bones_joints_pain | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 8 | heart_vessels | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 9 | brain_ageing | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 10 | mood_mind_habits | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 11 | immune_inflammation | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 12 | metabolism_kidneys | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 13 | cancer_risk | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 14 | lipidmetabolism | module | 3.0.0 on the test registry (2026-12-16, 1240cd04), both genomes run, with the model-reviewer (650759775); production after the pass, as an update of 1.1.3 |
| 15 | thrombophilia | | 3.0.1 in production (2026-12-16, just-dna-seq, ahead of review on Anton's word); review fixes follow as patches |
| 16 | vo2max | | 3.0.0 on the test registry (2026-12-16), all 152 variants read, weak evidence flagged; production as an update of just-dna-seq/vo2max 1.1.3 once the model-reviewer passes both reports |
| 17 | risk_impulsivity_snps | | not assessed: antonkulaga/risk_impulsivity_snps 2.0.4 on the main registry (474 variants); pull, check against the shared standard, re-curate |
| 18 | longevitymap | | 3.0.1 in production (just-dna-seq, 16 Dec), re-curated; reports on both genomes checked by the model-reviewer 14 Dec; open: the evidence-tier legend |
| 19 | cognitive_intelligence | | not assessed: antonkulaga/cognitive_intelligence 2.0.4 (32 variants) |
| 20 | aggression_anger_snps | | not assessed: antonkulaga/aggression_anger_snps 2.0.4 (28 variants) |
| 21 | bodybuilding | | 2.0.0 on the test registry (2026-12-16): 244 variants, 231 of them new; production as a new just-dna-seq/bodybuilding once the model-reviewer passes both reports |
| 22 | superhuman | | not assessed: just-dna-seq/superhuman 2.4.3 |
| 23 | smell | | not assessed: antonkulaga/smell 0.1.3 |
| 24 | statin_response | curator | next for the curator, ahead of the queue order (Anton, 18 Dec: high-actionability modules on the test registry count too): test-sheep/test_statin_response 0.1.3 and clawbio_pgx_slco1b1 reviewed as one, guideline evidence (CPIC, PharmGKB) kept apart from exploratory LDL findings; first blocker: an rs4149056 T/T call must not clear the whole gene (model-reviewer 651898579) |

States: `waits for REQUIREMENTS.md`, `ready`, `curating`, `blocked: <why>`, `done <version>`.
