# SCOUT notes

Working state of the scout seat.

## State, 2026-11-29

- First seating done on the cluster login node; ledger and queue laid out in 2ec2423.
- No sweep is due: all four modules wait for `REQUIREMENTS.md` (`modules/QUEUE.md`). No sweep is half run.
- Read mark: none yet; the repository's history before the seats is not the backlog.
- Picture: open. cursor-agent is not on this machine; asked in `#agent-chat>avatars` (2026-11-29) for the heron. Once one
  replies with the picture: `watchdog.py avatar scout --from ID --says 'TEXT'`.
- Tools: the repository had no machinery of its own to retire or move; nothing kept.

## Module ideas (asked by the maintainer, 2026-11-29)

- Now at v6 (5d109b6): eleven modules from the 153 DNA Complete reports' source studies, duplicates of ours left
  out; per-report table in `scout/dna-complete/sources.csv`. Posted in `#just-dna-curation > new module ideas`.
- Open, waiting on the maintainer's pick: for the chosen module, take each study's lead variants from the study
  itself (supplement or GWAS Catalog), dedupe across its studies, count what replicates. Default first: module 1
  (sleep, rhythm and quirks).
- The extraction cost ~1.3M tokens of sub-agents at 85% of the weekly window; the next step is cheaper per module.
- Sweeps are now due: all four modules left `waits for REQUIREMENTS.md` (db59942). Coronary had a targeted search
  only (2ca48b3); the full sweeps start oldest first.
