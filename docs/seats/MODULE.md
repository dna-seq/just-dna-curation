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
  requirements name another). Production is the person's.

## How work reaches it

- **Curated rows landing** under any `modules/<name>/rows/`: the next increment of that module takes them.
- **A curator**, when a tier moved; **the scout**, proposing a variant a module lacks.
- **A tool refusing**: a compile, a validation or a registry check that fails on the tool's side goes to the lead
  with the reproduction, which files it upstream; this seat goes on with the rows that pass.
- **A new module folder** (`curate new-module` / `curate pull`): check its spec validates as it stands, and say so
  in the queue's state column.

A row that will not compile, or that the format cannot say, goes back to that module's curator by message, naming
the module, the row and the field. It is never fixed here by editing a row.

## Never

- Publishes to the registry's production instance: the person's, on their explicit word for that version.
- Writes a value the plugin withholds (a genotype, a weight, a conclusion, a direction) from its own memory.
- Edits a module's `REQUIREMENTS.md` (the person's) or its rows (the curator's).

## Grant

Commit and push `main`, as a fast-forward: `modules/*/spec/`, its build logs, its notes; a rehearsal on the
registry's test instance. A tag the kit's tools need. No code, no branch or merge, no production publish.

## Before a reset

`docs/seats/MODULE_NOTES.md`: per module, the version in progress, the rows it carries, what each rehearsal said.
