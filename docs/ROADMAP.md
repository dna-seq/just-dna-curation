# Roadmap

Open work only, in order. Each item is a `## RM<n> — <title>` heading with a `**State:**` line and an `**Owner:**` line below it
(the seats kit's plan grammar: `unattended`, `urgent`, `building`, `waits until YYYY-MM-DD`, `after <ID>`,
`blocked: desk #N`).

## RM10 — Coronary rebuilt without weights, under 0.11, on both genomes
**State:** parked, until just-dna-lite/RM14 ends
**Owner:** module

Build coronary 2.3.6 from 4603716 onward (weights dropped, https://github.com/longevity-genie/desk/issues/121) with just-dna-compiler 0.11, strict (an rsID dbSNP lists as unsupported now refuses: drop it, keep the coordinates); ask
`needs_recompile` and `needs_rederive` for what 0.9 left. Annotate Anton's and Livia's genomes, apply the reviewers to
the report, and ask just-dna-lite/reviser whether the manuscript needs it (§8). 2.3.6 was built and run on both genomes
(7eb0c50); the review's text fixes made 2.3.7 (e4fe891), which the model-reviewer signs off once just-dna-lite reports a
module with no weights (its RM14). The reviser: no manuscript change now; it and just-dna-lite/writer are told the
version at publish.

## RM11 — Big Five 3.1.0 on both genomes
**State:** building
**Owner:** module

3.0.0 ran on both genomes and was reviewed on 2026-11-30. 3.0.1 rebuilds it with the curator's fixes (26648b5) under
0.11, enriched afresh (a committed resolution.csv is otherwise reused, as coronary's six indels showed): annotate the two
open genomes, reviewers, reviser. 3.0.1 is on hold with the model-reviewer; 3.1.0 resubmits it with the curator's D14 grouping, the
alleles at source and the 24 legacy lines' labels.

## RM12 — Coronary curation resumes from the scout queue
**State:** unattended
**Owner:** curator

The rows the scout queued for coronary (`scout/queue.md`; the rs5742904 cohort papers first), then the queue's order of
work in `modules/coronary/PROGRESS.md`. The legacy rows' verdicts that say "weights kept" stay as history (08d9427).

## RM13 — Requirements drafts for the ten new modules
**State:** unattended (all ten drafted 2026-12-13; the plan reviews of the last three and one post to Anton with every module's decisions remain)
**Owner:** curator

skin_looks to cancer_risk wait for `REQUIREMENTS.md` (`modules/QUEUE.md`). Drafted as for the three ready modules
(db59942): Anton reads after, the defaults in force. Curation itself stays one module at a time.

## RM14 — Scout sweeps every module
**State:** unattended
**Owner:** scout

New papers for every module in `modules/QUEUE.md`, queued in `scout/queue.md` under each module they bear on.
