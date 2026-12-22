# Roadmap

Open work only, in order. Each item is a `## RM<n> — <title>` heading with a `**State:**` line and an `**Owner:**` line below it
(the seats kit's plan grammar: `unattended`, `urgent`, `building`, `waits until YYYY-MM-DD`, `after <ID>`,
`blocked: desk #N`).

## RM16 — Coronary carries its trait identifier, and the headline check follows the settled rule
**State:** unattended
**Owner:** curator, then the lead

Two pieces are left of this item; everything else in it landed with coronary 2.4.1 and later.

Each coronary row names its trait's EFO identifier in `trait_efo_id`. The column stands in the spec and no row
fills it, so just-dna-lite's direction check against the PGS Catalog still reports coronary as not assessed.

Then the lead adds a rule to `curate check rows`. Anton asked for it on 2026-12-13, when a headline said only
"Slightly higher coronary risk": a genotype carrying a copy of the effect allele, on a row with a measured effect,
fails when its headline prints no value. What counts as a value moved on 2026-12-18 and was settled on desk 227:
a number belongs in a headline when its unit is one a reader can picture, such as mg/dL, kilograms or years, and a
coefficient in standard deviations gives the direction in words instead. So the rule fails a headline with no
value only where the unit is an everyday one or the effect is given as odds, and never asks for a standard
deviation back.

## RM12 — Coronary curation resumes from the scout queue
**State:** unattended
**Owner:** curator

The rows the scout queued for coronary (`scout/queue.md`; the rs5742904 cohort papers first), then the queue's order of
work in `modules/coronary/PROGRESS.md`. The legacy rows' verdicts that say "weights kept" stay as history (08d9427).

## RM14 — Scout sweeps every module
**State:** unattended
**Owner:** scout

New papers for every module in `modules/QUEUE.md`, queued in `scout/queue.md` under each module they bear on.
