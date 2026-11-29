# Roadmap

Open work only, in order. Each item is a `## RM<n> — <title>` heading with its state and owner on the line below
(the seats kit's plan grammar: `unattended`, `urgent`, `building`, `waits until YYYY-MM-DD`, `after <ID>`,
`blocked: desk #N`).

## RM2 — Checks and fetch

**State:** building (lead, branch build/RM2) · **Owner:** lead

`curate check rows|quotes`, `curate fetch PMID` into `$CURATION_CACHE`, brought over from longevity-loci's `loci`
and made module-aware: every rule read from the module's `vocab.yaml` (`docs/FORMATS.md`).

## RM3 — Export

**State:** unattended · **Owner:** lead

A module's rows into its `spec/` tables, with the module seat.
