# Module queue

Highest priority first. A curator session takes the first module with no holder, writes its seat
name (`curator`, `curator-2`) in `holder`, and clears it when it stops (done, blocked, or the person moved it). One module,
one curator at a time: two sessions writing one module's rows would overwrite each other.

| Priority | Module | Holder | State |
|---|---|---|---|
| 1 | coronary | curator | curating (requirements drafted db59942) |
| 2 | sleep_rhythm_quirks | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec invalid strict: no `report_title`, no table yet (2026-11-29) |
| 3 | skin_looks | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec invalid strict: no `report_title`, no table yet (2026-11-29) |
| 4 | eyes_ears | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec invalid strict: no `report_title`, no table yet (2026-11-29) |
| 5 | gut_liver_teeth | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec invalid strict: no `report_title`, no table yet (2026-11-29) |
| 6 | bones_joints_pain | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec invalid strict: no `report_title`, no table yet (2026-11-29) |
| 7 | heart_vessels | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec invalid strict: no `report_title`, no table yet (2026-11-29) |
| 8 | brain_ageing | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec invalid strict: no `report_title`, no table yet (2026-11-29) |
| 9 | mood_mind_habits | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec invalid strict: no `report_title`, no table yet (2026-11-29) |
| 10 | immune_inflammation | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec invalid strict: no `report_title`, no table yet (2026-11-29) |
| 11 | metabolism_kidneys | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec invalid strict: no `report_title`, no table yet (2026-11-29) |
| 12 | cancer_risk | | waits for `REQUIREMENTS.md`; new, no published version; sources: scout v6; spec invalid strict: no `report_title`, no table yet (2026-11-29) |
| 13 | lipidmetabolism | | ready (requirements drafted db59942); spec valid strict (2026-11-29) |
| 14 | thrombophilia | | ready (requirements drafted db59942); spec valid strict (2026-11-29) |
| 15 | vo2max | | ready (requirements drafted db59942); spec valid strict (2026-11-29) |

States: `waits for REQUIREMENTS.md`, `ready`, `curating`, `blocked: <why>`, `done <version>`.
