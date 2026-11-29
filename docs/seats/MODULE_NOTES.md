# MODULE notes

Working state of the module seat.

## Now

- **Anton, 2026-11-29 (644519837, 644520453)**: carry the four 2.0.1 modules to the current compiler's format.
  He was angry the seats pushed requirements back to him: the 2.0 rebuild README of each module already states
  inclusion rule, tiers and weights (two scales, kept). Plan (644520595): the curator drafts the four
  REQUIREMENTS.md from those READMEs; this seat carries each spec to compiler 0.9 and rehearses it on the test
  instance, coronary first; the evidence columns (quotes, phenotype class, ancestry, sample size; 147 PMIDs) come
  later through curated rows. Questions that need him: `#just-dna-curation > human decisions`, with a default.
  State: done (RM5). All four carried to 0.9; content signatures equal polygon 2.0.1, nothing published.
- Coronary: re-enriched and compiled strict under 0.9, content signature equal to polygon 2.0.1 (sha256:25be1a25...),
  so no 2.0.2 published (it would be empty). The plugin's MCP server is not loaded in this session and the pane
  is a bare terminal (no `/reload-plugins` typer), so a publish waits for a session with the plugin.
- Coronary build: `enrich-and-compile --strict --frequencies` refused 24 rare alleles gnomAD lacks; rebuilt without
  the frequency pass, keeping 2.0.1's `frequencies.csv`. ClinVar snapshot is stale (local 2026-11-15, current
  2026-11-22); not refreshed, as the cache is shared with longevity-loci's plugin; not a strict matter.

## Standing orders

- One module at a time, never all in parallel (Anton, 2026-11-29, 644568792: "it may suck all the credits"). This
  seat rebuilds a module per curated batch the curator or lead closes, not per row.

## Modules

**coronary 2.1.0, in progress** (2026-11-29): rows rs5742904 and rs76353203 exported over the seed (1020 seed lines
unchanged); weights equal the seed's. Literature pass run **best-effort**: strict refuses one seed DOI Crossref does
not know (10.22074/cellj.2019.5692, PMID 30507093, Cell J; already `doi_exists=false` in 2.0.1); the two curated
quotes found 2/2. Strict compile passes: content signature sha256:b18f53e5f9e70fde62a0112d3357beb216f59745881c3a22fe4fc4a168347840,
build in the data volume's builds folder, outside the repo. **Rehearsal waits**: the plugin's MCP server is not
loaded in this session (bare terminal, no reload typer); the next session with it publishes to the test instance.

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
