# Module queue

Highest priority first. A curator session takes the first module with no holder, writes its seat
name (`curator`, `curator-2`) in `holder`, and clears it when it stops (done, blocked, or the person moved it). One module,
one curator at a time: two sessions writing one module's rows would overwrite each other.

| Priority | Module | Holder | State |
|---|---|---|---|
| 1 | coronary | | 2.4.1 in production (just-dna-seq, 19 Dec, ceda529a), review passed on both genomes; PGS003725 shows no percentile until just-prs releases its quarantined reference distribution |
| 2 | big_five_personality_snps | | 3.2.6 on the test registry (2026-12-14, direction words in headlines): headlines name the trait (curator b2edb9c, model-reviewer cleared 649791245); 1,568 variants in two sections (D14), tiers A/B/C/U, real per-copy values; 3.2.1 on the test registry, withdrawn from production |
| 3 | sleep_rhythm_quirks | | published to the test registry as test-just-dna-curation/sleep_rhythm_quirks 1.0.4 (2026-12-13), 385 rows, seven traits, real per-copy values, reviewed on two open genomes; production waits on Anton (desk 187) |
| 4 | skin_looks | curator | curating (taken 2026-12-13): eye colour pilot first, per its PROGRESS; requirements drafted 2026-12-13, Anton reads after, defaults in force; new; spec: 0.3.0 built strict 2026-12-14 (hair colour added, 188 variants); 0.2.3 production ask open; (eye colour 49, tanning 18, skin colour Europe 1, skin lightness East Asia 15; model-reviewer cleared 649808952); 0.1.0 a research preview on the polygon |
| 5 | eyes_ears | curator | 0.1.3 in production (just-dna-seq, 19 Dec, with Lo Faro glaucoma); ears next; curating (taken 2026-12-16; glaucoma and cornea first, ears and balance later); requirements drafted 2026-12-13, Anton reads after, defaults in force; new, no published version; spec: no table yet; 0.1.0 on the test registry (2026-12-16, ab063418), both genomes run, with the model-reviewer |
| 6 | gut_liver_teeth | curator | 0.3.3 in production (just-dna-seq, 19 Dec: bilirubin, tooth development added); curating (taken 2026-12-18; liver iron first); requirements drafted 2026-12-13, Anton reads after, defaults in force; new, no published version; spec: no table yet |
| 7 | bones_joints_pain | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 8 | heart_vessels | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 9 | brain_ageing | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 10 | mood_mind_habits | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 11 | immune_inflammation | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 12 | metabolism_kidneys | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 13 | cancer_risk | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 14 | lipidmetabolism | | 3.0.6 in production (just-dna-seq, 20 Dec, 74a67a56: plain section names, no OR), replacing 3.0.4; review passed on both genomes |
| 15 | thrombophilia | | 3.0.2 in production (20 Dec, just-dna-seq, review passed on both genomes; the first version went out 16 Dec ahead of review on Anton's word); review fixes follow as patches |
| 16 | vo2max | | 3.0.0 on the test registry (2026-12-16), all 152 variants read, weak evidence flagged; production as an update of just-dna-seq/vo2max 1.1.3 once the model-reviewer passes both reports |
| 17 | risk_impulsivity_snps | | not assessed: antonkulaga/risk_impulsivity_snps 2.0.4 on the main registry (474 variants); pull, check against the shared standard, re-curate |
| 18 | longevitymap | | 3.0.1 in production (just-dna-seq, 16 Dec), re-curated; reports on both genomes checked by the model-reviewer 14 Dec; open: the evidence-tier legend |
| 19 | cognitive_intelligence | | not assessed: antonkulaga/cognitive_intelligence 2.0.4 (32 variants) |
| 20 | aggression_anger_snps | | not assessed: antonkulaga/aggression_anger_snps 2.0.4 (28 variants) |
| 21 | bodybuilding | | 2.0.0 on the test registry (2026-12-16): 244 variants, 231 of them new; production as a new just-dna-seq/bodybuilding once the model-reviewer passes both reports |
| 22 | superhuman | | not assessed: just-dna-seq/superhuman 2.4.3 |
| 23 | smell | | not assessed: antonkulaga/smell 0.1.3 |
| 24 | statin_response | curator | 0.2.1 in production 19 Dec as just-dna-seq/statin_response (dc1bce65), reviewed on both genomes and three test cases (model-reviewer 651970619); next: CYP2C9 and combined advice, deferred from 0.2.x |
| 25 | drug_response | curator | curating now, ahead of the queue order (Anton, 20 Dec: "can you put them under curation and have a topic on them ... It is ok to fork them with other name"): the twelve single-gene ClawBio panels on the test registry other than SLCO1B1 (test-sheep/test_clawbio_pgx_*), forked under our own name, no "test" in name or title, checked against CPIC and PharmGKB guidelines; first check what production just-dna-seq/pharmgkb 1.0.3 already reports, so no drug gets two answers; statin advice stays in statin_response; topic #just-dna-curation > drug_response |

States: `waits for REQUIREMENTS.md`, `ready`, `curating`, `blocked: <why>`, `done <version>`.
