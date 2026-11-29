# Module queue

Highest priority first. A curator session takes the first module with no holder, writes its seat
name (`curator`, `curator-2`) in `holder`, and clears it when it stops (done, blocked, or the person moved it). One module,
one curator at a time: two sessions writing one module's rows would overwrite each other.

| Priority | Module | Holder | State |
|---|---|---|---|
| 1 | coronary | | paused: large-effect rows done (5 of 342), the rest after big_five_personality_snps |
| 2 | big_five_personality_snps | curator | curating, REQUIREMENTS.md to draft from the paper; pulled from the public registry 2.1.2 (antonkulaga); the 2026 Nature Big Five GWAS to read; spec valid strict as pulled (2026-11-29) |
| 3 | sleep_rhythm_quirks | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec: no table yet, valid otherwise (2026-11-29) |
| 4 | skin_looks | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec: no table yet, valid otherwise (2026-11-29) |
| 5 | eyes_ears | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec: no table yet, valid otherwise (2026-11-29) |
| 6 | gut_liver_teeth | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec: no table yet, valid otherwise (2026-11-29) |
| 7 | bones_joints_pain | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec: no table yet, valid otherwise (2026-11-29) |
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
