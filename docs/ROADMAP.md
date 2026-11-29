# Roadmap

Open work only, in order. Each item is a `## RM<n> — <title>` heading with its state and owner on the line below
(the seats kit's plan grammar: `unattended`, `urgent`, `building`, `waits until YYYY-MM-DD`, `after <ID>`,
`blocked: desk #N`).

## RM4 — Requirements for the four seeded modules

**State:** building (curator) · **Owner:** curator

Each module's 2.0 README already states its inclusion rule, tiers and weights; the curator drafts the four
`modules/<name>/REQUIREMENTS.md` from them (Anton, 2026-11-29, in `#just-dna-curation`), and a question only Anton
settles goes to `#just-dna-curation > human decisions` with its default.

## RM5 — The four 2.0.1 modules carried to the current compiler's format

**State:** building (module, coronary first) · **Owner:** module

Each spec carried to compiler 0.9, enriched again (CLAUDE.md §8), compiled strict and rehearsed on the test
instance. The evidence columns (quotes, phenotype class, ancestry, sample size) come later, through curated rows.

## RM1 — Row and note formats

**State:** building (lead) · **Owner:** lead

`docs/FORMATS.md`, generalised from longevity-loci's: the axes a row carries come from its module's
`REQUIREMENTS.md`, the citation and verdict structure is shared. Blocks the curator's first row.

## RM2 — Checks and fetch

**State:** after RM1 · **Owner:** lead

`curate check rows|quotes`, `curate fetch PMID` into `$CURATION_CACHE`, brought over from longevity-loci's `loci`
and made module-aware.

## RM3 — Export

**State:** after RM1 · **Owner:** lead

A module's rows into its `spec/` tables, with the module seat.
