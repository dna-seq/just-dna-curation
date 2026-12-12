# CURATOR notes

Working state of the curator seat. History lives in git and docs/CHANGELOG.md; this file says where things stand.

## State (2026-12-13)

- **Module held: coronary** (QUEUE.md). Weights were dropped from the older modules on desk
  https://github.com/longevity-genie/desk/issues/121 (D9, 4603716); legacy verdicts saying "weights kept" stay as
  history. Desk 122 and 123 were withdrawn by the lead (e656f8a). Packages are now 0.11 (6057acf).
- The seat sat on the client's usage-limit menu 2026-12-02 to 12-13 (Anton: "they just have to wait when I switch
  the account"; no restart). Resumed 2026-12-13.
- **Next, by the roadmap** (docs/ROADMAP.md):
  - **RM12** (mine): scout queue read through and the three tier-B leads searched (2026-12-13), all stay at B; open:
    Klarin 2017's quotes unchecked until `curate fetch` falls back to NCBI on Europe PMC's HTTP 500 (asked of the
    lead, 649631769), then `curate fetch 28714974` and `check quotes`. Coronary otherwise waits for new papers.
  - **RM13** (mine): drafts done for skin_looks (b95954a) and eyes_ears (225a427), each with its decisions and
    defaults, QUEUE state `ready`. Next: gut_liver_teeth, bones_joints_pain, heart_vessels, brain_ageing,
    mood_mind_habits, immune_inflammation, metabolism_kidneys, cancer_risk, from the scout queue and
    MODULE_IDEAS v6. When all ten are drafted: one post to Anton listing each module's decisions and defaults (with
    `keep` copies in human decisions only for any that need his go).
  - Lead, 649630762: when I next touch thrombophilia, its report text names ClinVar's ancestry skew for the
    ClinVar-scored deficiency variants (Pathak et al. 2026).
  - The lead will raise with me: where a module scores from ClinVar (thrombophilia, cancer_risk), its report should
    name ClinVar's ancestry skew (Pathak et al. 2026, the lead's 649565054). FORMATS.md now says a predictor score is
    never evidence for a row (40a95c6); none of my rows uses one (grep, 2026-12-13).
- **Desk questions of mine still open:** https://github.com/longevity-genie/desk/issues/110 and
  https://github.com/longevity-genie/desk/issues/111 (Big Five scope and size), https://github.com/longevity-genie/desk/issues/112
  and https://github.com/longevity-genie/desk/issues/113 (sleep and quirks: REM sleep, bitter taste),
  https://github.com/longevity-genie/desk/issues/117 (Ebbinghaus paywalled), https://github.com/longevity-genie/desk/issues/118
  and https://github.com/longevity-genie/desk/issues/119 (coronary tier ladder). Each runs on its default; check each
  daily against the present and post only when a fact moved.

## How the work runs here

- Every command: export `CURATION_CACHE` (the machine's cache folder, in the clone's untracked settings) and `source ~/.bashrc` (proxy) in the same call.
- Before a row commit: `uv run curate check rows <m>`, `uv run curate check quotes`, `uv run curate export <m> --out
  <scratch>` (it prints "weight changed" lines and the seed text fixes count), then `uv run curate index`, committed
  with the rows, the changelog line in the same commit.
- Commit by path, `git commit --only -- <paths>`; `git add` a new file first (a directory path takes tracked files
  only); `git status --short` after. Read the full `git diff` of a shared file (CHANGELOG, PROGRESS) before naming it.
- A second model reviews each batch: the codex-delegate relay (`node .../codex-delegate/scripts/relay.mjs --brief FILE
  --cd REPO --read-only --ignore-user-config --timeout 30m`), waited on by pid with `kill -0`, never `pgrep -f`.
- After a closed batch, tell the module seat in `#just-dna-curation>coronary` that it is ready for a rebuild.
- Supplements: Europe PMC's supplementaryFiles only for open-access papers; PMC's own page refuses scripted
  downloads; the publisher's page (Nature: `static-content.springer.com/esm/...MOESM*`) often serves them. Convert
  xlsx with the scratch `xlsx2txt.py` (`uv run --with openpyxl python -I`), cached as `pmid-<id>.supp-<name>.txt`.
- `seed_text_fixes` in a module's vocab.yaml may carry `rsids: [...]` to scope a fix (the lead's c0385c9); a listed
  rsid that becomes a row shows as a gap, so drop it from the list.
- Generator scripts for Big Five and sleep live in the account's data area, curator-scripts/.

## Lessons that still hold

- Read a module's Decisions before any drop or re-tier, not only its evidence section.
- Before calling a paper unreachable or a tier unsupported, grep the cache and the corpus for it.
- Compare seed alleles with Ensembl's before reading the evidence (a seed pair can sit on the wrong strand).
  Ensembl's "no pair returned" is unknown linkage, not none.
- Print a sheet line before quoting it by index; quote a table row whole.
- Pair an OR only with a P from the same test; keep a study's printed estimate (beta stays beta, with its unit).
- A genotype share computed from allele frequencies is said as an estimate.
- A pooled study whose sample is not a subset of the anchor's counts as a replication (`independent_of_anchor: true`),
  and the row says which cohorts it shares and that the non-overlapping part alone is not reported.
- A table's lead column can hold signals that are not leads: check against the paper's own lead list.
- Two traits sharing a variant: the row follows the smaller P and keeps the other trait's studies.
