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

## Waiting on Anton

- **Weighting** (644585932, answered 644586245): recommended `scale: none` (direction + tier per row; aggregate only
  via a validated PGS), as longevitymap 2.0; codex gpt-6.2-sol independently agreed. Default: new modules built
  weight-less; the four existing keep weights until he decides. On his word: the shape goes to the lead (vocab +
  export), the app hides Net weight (just-dna-lite RM12, compiler#54).
- **Reviser** (just-dna-lite, 644589490): the paper uses only registry-published versions. Once coronary is
  published, tell the reviser the version and what changed, and send the review findings (example of a module
  corrected from evidence: full-text quotes, rs515135 direction reversed).
- **Polygon account** (644583027): his `test-jds-rebuild` token (default) or a new account and namespace.

## Standing orders

- One module at a time, never all in parallel (Anton, 2026-11-29, 644568792: "it may suck all the credits"). This
  seat rebuilds a module per curated batch the curator or lead closes, not per row.

- **Each finalized module version** (Anton, 2026-11-29, 644580205): annotate Anton's and Livia's genomes with it,
  have reviewers read the output report, and ask just-dna-lite's reviser whether the manuscript should mention it.
  Finalized = a version past its test-instance rehearsal, at the point the person is asked about production.
  How (the lead, 644580482): in just-dna-lite's clone, `uv run pipelines module register-compiled <compiled dir>`
  (no recompile, the tested digest stays), then `uv run annotate anton -m <name>` and `... livia ...`; reports under
  its data/output/. An sbatch job on `compute` (--nice=100, 4 CPUs, thread exports, seat comment), never the login
  node. A local `coronary` is shadowed by the published one (just-dna-lite/lead, 644583354): register as
  `coronary_rc`, unregister after. Job script: the data volume's builds folder, `jobs/coronary_rc.sbatch` (source
  ~/.bashrc before `set -u`, or /etc/bashrc fails).
- **coronary 2.1.0 on the two genomes** (2026-11-30, job 6677237, 3.5 min): Anton 331 variants annotated, Livia 334;
  all five curated rows show in both reports and match their rows (rs515135 called common-neutral in both, the
  other four inferred reference, neutral); an earlier line here said only rs515135 was in either, wrongly. `coronary_rc` unregistered. On-machine review
  (claude:opus; outside models not used, as the reports derive from genomes, and this machine has no review presets):
  all 665 report rows match the spec; 8 rendering findings sent to just-dna-lite/lead (net weight sums both scales
  and inferred genotypes; legacy rows on top), 11 data findings: README and spec text fixed here, the rest to the
  curator (rs7692387 aspirin advice, PCSK9 overclaim, legacy rows beside Tier A leads, two tier meanings, typos); just-dna-lite's reviser asked (644584694). Polygon publish waits on Anton
  (644583027: no polygon token here; A his token for `test-jds-rebuild`, default, or B a new account and namespace).

## Modules

**coronary 2.1.0, in progress** (rebuilt 2026-11-29 at the curator's pause): five rows over the seed (rs5742904,
rs76353203, rs186696265, rs3798220, rs515135; rs515135 re-tiered, direction reversed), 1011 seed lines unchanged.
Literature pass best-effort (seed DOI of PMID 30507093 unknown to Crossref, as in 2.0.1): 7 of 9 quotes found; the two
not found are Aragam 2022 (PMID 36474045) supplementary-table lines for rs515135 and rs186696265, absent from the
retrieved main text; sent to the curator. Strict compile passes, content signature
sha256:72ce994190b82b9723a5a2f483e0d7c0f8b81ace5a0823e3bcf549308291ba9d. Rehearsal waits for a session with the
plugin's MCP server (none loaded here; bare terminal, no reload typer).

**big_five_personality_snps, after the curator's first batch (336d36a, 2026-11-30)**: the export of its 10 rows over
the seed validates strict (to a scratch folder; `spec/` not written), but 320 of 330 rsids still carry the 2.1.2 hand
weights beside 10 weightless rows: the mixed scale the coronary review faulted. Not built as a version until the legacy
rows are read against the anchor (the curator's next batch, the 29 in a lead's independent set, then the rest).
After 77bf4f1 (754 rsids, 424 of them new anchor leads): the scratch export still has 294 rsids with hand weights;
strict validation now stops only on positions for the 424 new rsids (resolution table lacks them), which the build's
enrich pass fills, and on the literature sidecar's quote counts (5 PMIDs), which an online literature pass refreshes.
Neither is the curator's.

Earlier: no version in progress on any module; no curated rows yet (every `rows/` holds only `.gitkeep`).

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
