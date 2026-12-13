# CURATOR notes

Working state of the curator seat. History lives in git and docs/CHANGELOG.md; this file says where things stand.

## State (2026-12-13)

- **Module held: coronary** (QUEUE.md). Weights were dropped from the older modules on desk
  https://github.com/longevity-genie/desk/issues/121 (D9, 4603716); legacy verdicts saying "weights kept" stay as
  history. Desk 122 and 123 were withdrawn by the lead (e656f8a). Packages are now 0.11 (6057acf).
- The seat sat on the client's usage-limit menu 2026-12-02 to 12-13 (Anton: "they just have to wait when I switch
  the account"; no restart). Resumed 2026-12-13.
- **Next, in order** (2026-12-13, late):
  0. **Real values in row texts** (Anton 649712820, 649712907; lead 649713231; rule in docs/FORMATS.md 3a5b5a1;
     model-reviewer 649713129), in this order: sleep_rhythm_quirks (385 labels and conclusions say "in between"),
     then Big Five (spec in its PROGRESS), then coronary's one IRS1 headline. Per-allele beta or OR with unit and
     comparator where the study prints one, direction only otherwise; never a Z as an effect; the two-copy value is
     2 x beta and said so. Every number in a label or conclusion must equal the row's effect/p/N fields (lead 649713379);
     model-reviewer checks all mechanically, sign per allele included; `curate check rows` now fails a printed P, signed
     per-copy beta or OR no row field gives (lead 8159e68): run it before each hand-off. Both production asks withdrawn.
  1. **Big Five D14, change 2 done** (dfdda33): all 24 reconciled (12 C, 12 U). Waiting: module builds 3.1.0 and reconciles both reports; model-reviewer reviews. Then tell just-dna-lite/writer at publish (module does).
  1b. Sleep: Zimmerman wording check done (1db6efc), sent to module and model-reviewer.
  2. Coronary text fixes done (e4fe891); coronary waits for new papers.
  3. RM13 done: all ten drafted and plan-reviewed; decisions posted to Anton (649710130). Next: the first queue module
     with no holder and state ready (modules/QUEUE.md), read whole first; its pilot as REQUIREMENTS says.
  - Existing modules review answered (2026-12-13, summary to Anton in general chat): keep all, delete none; merge the
    two ksuha-dna placebo modules only with that owner; aggression and cognition rows retired one by one, scoped ones into
    mood_mind_habits when curated.
  - Coronary text fixes done (e4fe891); model-reviewer's plan review of the four drafts recorded in their PROGRESS.
  - RM12 coronary curation otherwise done: scout queue read, the three B leads searched (all stay B), Klarin read and
    its quotes check (d73a640).
  - Lead, 649630762: when I next touch thrombophilia, its report text names ClinVar's ancestry skew (Pathak 2026).
- New in the priming (db4ba8d, 9d01829; D12, D13): model-reviewer findings are acknowledged with an estimate, queued
  in PROGRESS, answered with the fix commit or a reasoned disagreement; plans and disputed evidence go to it first.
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
