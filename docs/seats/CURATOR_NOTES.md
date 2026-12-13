# CURATOR notes

Working state of the curator seat. History lives in git and docs/CHANGELOG.md; this file says where things stand.

## State (2026-12-14)

- **Module held: skin_looks** (QUEUE.md). Coronary is also open for RM16 (urgent, mine) until 2.4.0 passes review.
- Weights were dropped from the older modules (desk https://github.com/longevity-genie/desk/issues/121, D9).
- **Headlines carry values (Anton 649789926, 649790144; FORMATS: trait named, plain unit, plain-word conclusions;
  no report reaches Anton before the model-reviewer passes it as a lay reader):**
  - Coronary RM16: rows f8d962d (`Coronary disease: k E (OR x/copy)`, proxy-only rows `(proxy rsN)`), 894 seed lines
    by the export's `vocab.yaml seed_values` (d398e4a, my code with tests, lead-approved 649790621). With module for
    2.4.0 (649794242), then model-reviewer. The bar is just-dna-lite/lead's (ETA ~4 h from 2026-12-14 00:00).
  - Big Five: trait-named headlines b2edb9c, built 3.2.3 by module, held by the reviewer for sharing.
- **skin_looks 0.2.0**: eye colour, 50 autosomal Simcoe 2021 leads at B (ea52bde), with the model-reviewer
  (649794894). Next per PROGRESS: tanning (Visconti 2018) as its own section, then Liu 2015, Hysi 2018, MC1R. The
  East Asian rows stay as a labelled research preview (lead 649792531).
- **Desk questions of mine:** 111-119 and 188 withdrawn 2026-12-14 (defaults applied, or moot). Desk
  https://github.com/longevity-genie/desk/issues/110 still has the `taken` label; check it daily.
- The seat sat on the client's usage-limit menu 2026-12-02 to 12-13 (Anton: "they just have to wait when I switch
  the account"; no restart).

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
