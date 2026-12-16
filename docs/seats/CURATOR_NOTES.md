# CURATOR notes

Working state of the curator seat. History lives in git and docs/CHANGELOG.md; this file says where things stand.

## State (2026-12-16)

- **Module held: skin_looks**, 280 rows; 0.3.2 (red hair, `dosage_model_poor` on the seven MC1R red hair rows,
  d47de440) is in production under just-dna-seq. Atopic dermatitis (Budu-Aggrey 2023, 81 rows, 77 A / 4 B, 87c9f06d)
  waits for the model-reviewer (asked 650560629, after coronary). Wrinkles: no row; Hamer 2018 has one unreplicated
  spot, the scout found nothing larger (bf5493ed); default (b), no section, asked in skin_looks with a reply-by of
  2026-12-16 12:00 CET; the alternative is Liu 2016's MC1R facial-age result (PMID 27133870), unread. Next: acne
  (Teder-Laving 2024 with its correction PMID 37076744), then hand eczema, melanoma. Generators in order:
  skin/lightness.py, eye.py, tan.py, liu.py, hysi_check.py, hysi.py, red.py, red2.py, ad.py. Held: MSX2 rs6876712,
  HERC2 rs1129038, V60L, I182Hfs, D294H; X-chromosome leads wait on how a man's single copy is shown.
- **Coronary** (not held), Anton's priority 2026-12-16: units then production. Mine done: 43 rows' unit cites moved to
  effect.cites (9ef44ade); trait_efo_id already on every export line; the module seat wrote study_units (5ca046db).
  Next: the model-reviewer, then the module seat's 2.4.1. The scout's 20 Aragam leads still wait for a holder.
- **Unit cites:** the export strips them (lead d4d90ca6); leave Big Five's and Sleep's rows as they are (the lead).
  The curator's unit_cites.py did coronary and skin_looks only.
- **Code goes to the lead:** the grant covers no code and no branch push. A fix is committed on a local branch in a
  worktree and the lead lands it from the same clone.
- **Report standard** (FORMATS "The report every module shares"): headline at most six words, the checker's limit, so
  odds read `Higher eczema odds: 1 C (×1.66/copy)`; zero copies `<Trait>: 0 E copies`; "/copy" only where the paper
  states a per-allele model; carrier rows `carrier (OR x)`.
- **Desk:** https://github.com/longevity-genie/desk/issues/110 closed 2026-12-12 (D14); nothing of mine open there.
- Every number the reviewer reads must equal a field: P strings as the table prints them, OR inverses at the
  printed decimals; wrap texts with `break_on_hyphens=False` (a hyphen at a line end folds to "- ").
- Hand-fetched texts go in the cache as `<key>.txt` with a `.source.json` naming where they came from; supplements as
  `<key>.supp-<name>.txt` (pmid-37794016's methods and cohort table); raw files under `manual/<paper>/`.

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

- Before writing "the paper does not say", search its Methods and supplement for the thing itself (additive, dosage,
  per allele): Morgan 2018's red hair model was stated and missed. Hysi 2018 checked again 2026-12-15: not stated for
  its discovery analyses, so its rows stand.
- A table's allele letter is checked against the minor allele's frequency in a matching population, not only against
  the record's pair: Morgan's Supplementary Table 1 mixes strands.
- Before taking an item from a task list, grep PROGRESS for it: it may be done.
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
