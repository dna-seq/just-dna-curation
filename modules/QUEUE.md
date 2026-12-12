# Module queue

Highest priority first. A curator session takes the first module with no holder, writes its seat
name (`curator`, `curator-2`) in `holder`, and clears it when it stops (done, blocked, or the person moved it). One module,
one curator at a time: two sessions writing one module's rows would overwrite each other.

| Priority | Module | Holder | State |
|---|---|---|---|
| 1 | coronary | curator | curating: 47 curated rows beside the seed; scout queue read and the tier-B leads searched (2026-12-13); waits for new papers |
| 2 | big_five_personality_snps | | curated to a stopping point (1,545 rows; 24 legacy seed lines wait for unreachable tables); 3.0.0 compiled strict by the module seat (2026-11-30), on the two open genomes next, then reviewers and reviser; scope and size on desk #110, #111 (2026-11-30) |
| 3 | sleep_rhythm_quirks | | curated to a stopping point (385 rows, seven traits; later-GWAS replication searched, none found); Ebbinghaus illusion left out on desk #117's default; 1.0.1 compiled strict by the module seat, run on the two open genomes and reviewed (2026-11-30); test instance next |
| 4 | skin_looks | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 5 | eyes_ears | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 6 | gut_liver_teeth | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 7 | bones_joints_pain | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 8 | heart_vessels | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec: no table yet, valid otherwise (2026-11-29) |
| 9 | brain_ageing | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec: no table yet, valid otherwise (2026-11-29) |
| 10 | mood_mind_habits | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec: no table yet, valid otherwise (2026-11-29) |
| 11 | immune_inflammation | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec: no table yet, valid otherwise (2026-11-29) |
| 12 | metabolism_kidneys | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec: no table yet, valid otherwise (2026-11-29) |
| 13 | cancer_risk | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec: no table yet, valid otherwise (2026-11-29) |
| 14 | lipidmetabolism | | ready (requirements drafted db59942); spec valid strict (2026-11-29) |
| 15 | thrombophilia | | ready (requirements drafted db59942); spec valid strict (2026-11-29) |
| 16 | vo2max | | ready (requirements drafted db59942); spec valid strict (2026-11-29) |

States: `waits for REQUIREMENTS.md`, `ready`, `curating`, `blocked: <why>`, `done <version>`.
