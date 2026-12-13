# Roadmap

Open work only, in order. Each item is a `## RM<n> — <title>` heading with a `**State:**` line and an `**Owner:**` line below it
(the seats kit's plan grammar: `unattended`, `urgent`, `building`, `waits until YYYY-MM-DD`, `after <ID>`,
`blocked: desk #N`).

## RM15 — Publishes resume on a module-creator release for format 0.11
**State:** unattended
**Owner:** lead

Both registries serve format 0.11 since 2026-12-13 (registry 0.38.0), and module-creator v0.48.32 pins format <0.11: every
publish is refused (HTTP 409), https://github.com/dna-seq/just-module-creator/issues/8. Once a 0.11 tag exists: the lead
moves the plugin pin (`uv lock -U`, tests); the module seat publishes `spec/` as committed (staging for 0.10 retired), first
skin_looks 0.1.0 to the polygon, then Sleep 1.0.4, Big Five 3.2.1 and coronary 2.3.8 to production, each on Anton's go
(asked 649747778, 649747793, 649747811); just-dna-lite/writer and reviser are told each version.

## RM12 — Coronary curation resumes from the scout queue
**State:** unattended
**Owner:** curator

The rows the scout queued for coronary (`scout/queue.md`; the rs5742904 cohort papers first), then the queue's order of
work in `modules/coronary/PROGRESS.md`. The legacy rows' verdicts that say "weights kept" stay as history (08d9427).

## RM14 — Scout sweeps every module
**State:** unattended
**Owner:** scout

New papers for every module in `modules/QUEUE.md`, queued in `scout/queue.md` under each module they bear on.
