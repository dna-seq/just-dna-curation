# CURATOR notes

Working state of the curator seat. History lives in git and docs/CHANGELOG.md; this file says where things stand.

## State (2026-12-14, late)

- **Module held: skin_looks.** 0.2.3 🟢 (production ask with Anton). Hair colour (Hysi 2018, 106 rows,
  effect_model unknown) ready for 0.3.0. Generators in order: skin/lightness.py, eye.py, tan.py, liu.py,
  hysi_check.py, hysi.py. Next per PROGRESS: MC1R red hair (Morgan 2018); X leads wait on male ploidy.
- **Open (lead 649827185, my plan 649827962):** coronary's 24 legacy rows with per-copy wording and no effect block.
  Stated-model papers (Aragam q1, CARDIoGRAMplusC4D 2015 q5, Schunkert 2008 q2) get effect_unit on the headline study
  (the lead's check to read it); CARDIoGRAM 2011 (11 rows) per allele by default (main text line "per allele (Table 2)"
  and supplement "OR = per allele odds ratio", quotes to add to corpus/pmid-21378990.md); rs181100621 and rs2943634
  lose "/copy" (rs2943634 to its Aragam proxy). Sleep and skin per-copy warnings are 0 (5d4562d).
- **Report standard** (FORMATS "The report every module shares"): headline `<Trait>: k E (value unit/copy)`, zero
  copies `<Trait>: 0 E copies`, never "(reference)", six words at most; "/copy" only where the paper states a
  per-allele model (else `(OR x)` and the text says it could not be verified); carrier rows `carrier (OR x)`, two
  copies `effect unknown`. OR/HR effect_unit where the paper states its model, vocab `study_units` per paper.
- **Coronary 2.4.x:** rows and the export's `seed_values` (mine, in src/) done; units pass c0f851c / earlier;
  waits for the reviewer's clearance and the module seat's build. **Big Five 3.2.5** and **Sleep** headline passes
  done (categories per trait; score/copy; Sleep's 121 unknown-model rows c0f851c). Sleep's effect_model waits on the
  lead's explicit "unknown" value.
- **Desk:** 111-119 and 188 withdrawn 2026-12-14. Desk https://github.com/longevity-genie/desk/issues/110 still
  labelled `taken`; check daily.
- Every number the reviewer reads must equal a field: P strings as the table prints them, OR inverses at the
  printed decimals; wrap texts with `break_on_hyphens=False` (a hyphen at a line end folds to "- ").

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
