# Module queue

Highest priority first. A curator session takes the first module with no holder, writes its seat
instance in `holder`, and clears it when it stops (done, blocked, or the person moved it). One module,
one curator at a time: two sessions writing one module's rows would overwrite each other.

| Priority | Module | Holder | State |
|---|---|---|---|
| 1 | coronary | | waits for `REQUIREMENTS.md` |
| 2 | lipidmetabolism | | waits for `REQUIREMENTS.md` |
| 3 | thrombophilia | | waits for `REQUIREMENTS.md` |
| 4 | vo2max | | waits for `REQUIREMENTS.md` |

States: `waits for REQUIREMENTS.md`, `ready`, `curating`, `blocked: <why>`, `done <version>`.
