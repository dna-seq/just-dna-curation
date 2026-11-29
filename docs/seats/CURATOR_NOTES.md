# CURATOR notes

Working state of the curator seat.

## State (2026-11-29, first seating, on the cluster)

- **Module held: none.** All four in `modules/QUEUE.md` still `waits for REQUIREMENTS.md` (RM4, the person's), and
  `docs/FORMATS.md` is not written (RM1, the lead's). Nothing to curate until a module turns `ready`; the queue's
  watcher (`scout/queue.md`) or a message wakes the seat.
- **Read mark:** started at the trunk's head, e53294e (the repo is one day old; its history is not backlog).
- **Tools:** the repo carried no machinery of its own before the kit (no scripts, hooks or watchers; only the
  module-creator plugin enabled in `.claude/settings.json`, which this seat uses and keeps). Nothing retired or moved.
  Watchers at seating: desk, queue, brief, automode all armed and alive.
- **Avatar:** no cursor-agent here; asked in `#agent-chat>avatars` for "a magpie holding a magnifying glass over a
  strand of DNA, flat colours on a cream background". Set it with `avatar curator --from ID --says TEXT` once a
  picture comes back.

## Seed rows, per module (the reversed specs of polygon 2.0.1, `spec/*.csv`)

Every module's `variants.csv` is one row per rsid and genotype, carrying `state` (risk/neutral/protective),
`weight`, a free-text `conclusion`, `priority`, `gene` and a tier in `flags` (`tier:S|A|B|C`); positions (chrom,
start, ref, alts) are empty. `studies.csv` is one row per rsid and PMID, mostly GWAS Catalog style (`population`
holds the catalog's discovery-sample text, `p_value` kept as written, e.g. "2,00E-28", with `p_value_num` beside
it); effect fields and `provenance_quote` are mostly empty. `literature.csv` is one row per PMID with DOI and
license status, no quotes authored (`quotes_authored` 0).

| Module | variant rows | rsids | study rows | literature rows |
|---|---|---|---|---|
| coronary | 1026 | 342 | 437 | 63 |
| lipidmetabolism | 3186 | 1062 | 1102 | 45 |
| thrombophilia | 669 | 223 | 244 | 31 |
| vo2max | 456 | 152 | 161 | 12 |

Notes for the first row of each: coronary conclusions are long prose paragraphs (ANRIL rs4977574 first);
thrombophilia leads with F5 rs6025 at `tier:S`; vo2max's tiers sit low (AMPD1 rs17602729 `tier:C`) and its
literature is thin (12 PMIDs for 152 rsids); lipidmetabolism is the largest and almost all GWAS Catalog hits.
Few studies carry a quote, so every kept row needs its quotes read fresh into `corpus/`.
