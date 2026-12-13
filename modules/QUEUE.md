# Module queue

Highest priority first. A curator session takes the first module with no holder, writes its seat
name (`curator`, `curator-2`) in `holder`, and clears it when it stops (done, blocked, or the person moved it). One module,
one curator at a time: two sessions writing one module's rows would overwrite each other.

| Priority | Module | Holder | State |
|---|---|---|---|
| 1 | coronary | | waits for new papers (curator released it 2026-12-13); 2.3.7 published to the test registry as test-just-dna-curation/coronary (2026-12-13), no weights, cleared by model-reviewer |
| 2 | big_five_personality_snps | | published to the test registry as test-just-dna-curation/big_five_personality_snps 3.1.0 (2026-12-13): 1,568 variants in two sections (D14), tiers A/B/C/U; cleared by model-reviewer; production waits on Anton |
| 3 | sleep_rhythm_quirks | | published to the test registry as test-just-dna-curation/sleep_rhythm_quirks 1.0.3 (2026-12-13; 1.0.2 before it), 385 rows, seven traits, reviewed on two open genomes; production waits on Anton |
| 4 | skin_looks | curator | curating (taken 2026-12-13): eye colour pilot first, per its PROGRESS; requirements drafted 2026-12-13, Anton reads after, defaults in force; new, no published version; spec: no table yet |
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
| 15 | thrombophilia | | ready (requirements drafted db59942); spec valid strict (2026-11-29) |
| 16 | vo2max | | ready (requirements drafted db59942); spec valid strict (2026-11-29) |

States: `waits for REQUIREMENTS.md`, `ready`, `curating`, `blocked: <why>`, `done <version>`.
