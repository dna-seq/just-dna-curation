# Module queue

Highest priority first. A curator session takes the first module with no holder, writes its seat
name (`curator`, `curator-2`) in `holder`, and clears it when it stops (done, blocked, or the person moved it). One module,
one curator at a time: two sessions writing one module's rows would overwrite each other.

| Priority | Module | Holder | State |
|---|---|---|---|
| 1 | coronary | | waits for `REQUIREMENTS.md`; spec valid strict (2026-11-29) |
| 2 | lipidmetabolism | | waits for `REQUIREMENTS.md`; spec valid strict (2026-11-29) |
| 3 | thrombophilia | | waits for `REQUIREMENTS.md`; spec valid strict (2026-11-29) |
| 4 | vo2max | | waits for `REQUIREMENTS.md`; spec valid strict (2026-11-29) |

States: `waits for REQUIREMENTS.md`, `ready`, `curating`, `blocked: <why>`, `done <version>`.
