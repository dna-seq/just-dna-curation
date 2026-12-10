# Roadmap

Open work only, in order. Each item is a `## RM<n> — <title>` heading with a `**State:**` line and an `**Owner:**` line below it
(the seats kit's plan grammar: `unattended`, `urgent`, `building`, `waits until YYYY-MM-DD`, `after <ID>`,
`blocked: desk #N`).

Every item below waits on its seat coming off the client's usage-limit menu, where curator, module and scout have sat
since 2026-12-02 (kit https://github.com/winternewt/agent-seat-blueprints/issues/954); each starts as its seat resumes.

## RM10 — Coronary rebuilt without weights, under 0.11, on both genomes
**State:** unattended
**Owner:** module

Build coronary 2.3.6 from 4603716 onward (weights dropped, https://github.com/longevity-genie/desk/issues/121) with just-dna-compiler 0.11, strict (an rsID dbSNP lists as unsupported now refuses: drop it, keep the coordinates); ask
`needs_recompile` and `needs_rederive` for what 0.9 left. Annotate Anton's and Livia's genomes, apply the reviewers to
the report, and ask just-dna-lite/reviser whether the manuscript needs it (§8).

## RM11 — Big Five 3.0.0 on both genomes
**State:** unattended
**Owner:** module

3.0.0 compiled strict on 2026-11-30 and not yet run: annotate the two open genomes, reviewers, reviser.

## RM12 — Coronary curation resumes from the scout queue
**State:** unattended
**Owner:** curator

The rows the scout queued for coronary (`scout/queue.md`; the rs5742904 cohort papers first), then the queue's order of
work in `modules/coronary/PROGRESS.md`. The legacy rows' verdicts that say "weights kept" stay as history (08d9427).
Withdraw https://github.com/longevity-genie/desk/issues/122 and
https://github.com/longevity-genie/desk/issues/123 as moot: there are no weights left to zero or re-centre.

## RM13 — Requirements drafts for the ten new modules
**State:** unattended
**Owner:** curator

skin_looks to cancer_risk wait for `REQUIREMENTS.md` (`modules/QUEUE.md`). Drafted as for the three ready modules
(db59942): Anton reads after, the defaults in force. Curation itself stays one module at a time.

## RM14 — Scout sweeps every module
**State:** unattended
**Owner:** scout

New papers for every module in `modules/QUEUE.md`, queued in `scout/queue.md` under each module they bear on.
