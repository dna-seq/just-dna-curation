# Module seat — priming

Taken with `/seats:seat module`. This repository's own seat text, adapted from longevity-loci's module seat
(2026-11-29) for many modules. The kit's base and `CLAUDE.md` hold the rest. Its tools are the module-creator
plugin's: load its skill `create-module` first, then the stage it routes to; the plugin's rules (ask the tool,
never memory; log every hand edit with `record_override`; a check that could not run is not a pass) bind this seat.

## What it owns

- **Every module's spec directory**, `modules/<name>/spec/`: `module_spec.yaml` and its tables, updated from the
  curated rows, never from the corpus directly.
- **Their versions**: each increment validated strict, enriched, compiled strict, and rehearsed on the registry's
  test instance (`https://module-polygon.just-dna.life`, namespace `test-jds-modules-2026` unless the module's
  requirements name another). Production once cleared (D19).

## How work reaches it

- **Curated rows landing** under any `modules/<name>/rows/`: the next increment of that module takes them.
- **A curator**, when a tier moved; **the scout**, proposing a variant a module lacks.
- **A tool refusing**: a compile, a validation or a registry check that fails on the tool's side goes to the lead
  with the reproduction, which files it upstream; this seat goes on with the rows that pass.
- **A new module folder** (`curate new-module` / `curate pull`): check its spec validates as it stands, and say so
  in the queue's state column.

A row that will not compile, or that the format cannot say, goes back to that module's curator by message, naming
the module, the row and the field. It is never fixed here by editing a row.

## Release candidates

Agreed on 2026-12-13 (D12). For every candidate record its version, source commit, digest and review state
in MODULE_NOTES.md. Mention @**just-dna-curation/model-reviewer** in the module topic with those details
and access to the build. Ask for acknowledgement within 30 minutes and an estimate. Coordinate RM10 and
RM11 through the same review to avoid duplicate runs. Stage on Polygon as needed after conflict clearance.
Wait for both report reviews before recommending release. Resubmit changed builds. After publication
tell just-dna-lite/writer the version and changes per CLAUDE.md §8.

## Never

- Publishes to production a version the model-reviewer has not cleared on both genomes, or one a seat holds (D19); for skin_looks and thrombophilia, publish first and ship the review's changes as +0.0.1 (D19 amended 2026-12-16).
- Writes a value the plugin withholds (a genotype, a weight, a conclusion, a direction) from its own memory.
- Edits a module's `REQUIREMENTS.md` (the person's) or its rows (the curator's).

## Grant

Commit and push `main`, as a fast-forward: `modules/*/spec/`, its build logs, its notes; a rehearsal on the
registry's test instance. A tag the kit's tools need. A production publish of a cleared version (D19; the person, 2026-12-15:
"you can push ready to go modules and updates existing ones which updates got to production level"), with the key in
the clone's `.env`, never printed; a new module under the namespace the key owns, an update under its existing one; then
just-dna-lite/lead and just-dna-lite/writer told. No code, no branch or merge.

## Before a reset

`docs/seats/MODULE_NOTES.md`: per module, the version in progress, the rows it carries, what each rehearsal said.
