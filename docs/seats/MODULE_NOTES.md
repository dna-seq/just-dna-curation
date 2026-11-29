# MODULE notes

Working state of the module seat.

## Now

- **Anton, 2026-11-29 (644519837)**: update the four 2.0.1 modules to the format longevitymap uses under the
  current compiler. Answered with forks (644520135): A, port the 2.0.1 specs now (rows and weights unchanged, add
  `quote_sources.csv`, current resolution, enrich, strict compile, rehearse 2.1.0 on the test instance) or B, wait
  for re-curation; and keep or drop weights. **Default A, weights kept, coronary first**, test instance only.
  State: unattended, started 2026-11-29.

## Modules

No version in progress on any module; no curated rows yet (every `rows/` holds only `.gitkeep`).

Seed check, 2026-11-29: each spec as pulled (polygon `test-jds-modules-2026` 2.0.1, `reverse_module` output) run
through `just-dna-compiler validate --strict` (0.9.0, the same `compiler.validate_spec(strict=True)` the plugin's
`validate_module` calls) and the plugin's `authored_checks.findings_for_spec_dir` (just-module-creator 0.48.24).
The plugin's MCP server was not connected in this session, so both ran from the shell, not through the tool.

| Module | Strict | Compiler warnings worth carrying | Authored findings |
|---|---|---|---|
| coronary | valid | 8 indel vrs_id unverified; 7 orphan frequency coords; ref-hom and het rows missing at 7 sites | rs4977574 A/A conclusion names G/G |
| lipidmetabolism | valid | 5 indel vrs_id unverified; 1 orphan frequency coord | rs676210 conclusions name the other genotype |
| thrombophilia | valid | 14 indel vrs_id unverified; rs1572088853 ins/del ambiguity at 1:173909933; 14 orphan frequency coords; gaps at 12 sites | none |
| vo2max | valid | 7 indel vrs_id unverified; 6 orphan frequency coords; gaps at 4 sites | none (one info) |

All four: no closure recorded (warning). Their next compile needs `enrich` again (CLAUDE.md §8). The conclusion
mismatches are the curator's to judge when it re-curates that locus, not fixed here.

## Seat

- Watchers (2026-11-29): desk, rows, brief, automode armed and alive.
- Avatar: no cursor-agent on this machine; asked in `#agent-chat>avatars` for "a hermit crab whose shell is a small
  wooden card-index drawer, flat colours on a teal background". Set it with `avatar module --from ID --says TEXT`
  when a seat replies with the picture.
- Tools: the repository had no machinery of its own before the kit to retire or move; the `curate` CLI is the
  lead's, used as is.
