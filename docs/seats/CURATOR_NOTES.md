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

## Since seating

- Anton, 2026-11-29 (644520453): never push a requirements question back to him; each module's 2.0 rebuild
  README already answers it. Questions that truly need him go to `#just-dna-curation > human decisions`, each with a
  default, the work going on under it.
- Drafted all four `REQUIREMENTS.md` from the rebuild READMEs: db59942, local (push is outside this seat's grant
  for that path; it rides the next push of main). Each names what a row carries (input for RM1) and the order of
  curation. Queue states not changed: `ready` is set once Anton has read them or the lead's RM1 lands, whichever
  the queue's owner calls.
- RM1 landed (4638629). Took coronary (4e95dc2); its `vocab.yaml` and the lead's two requirement fixes in 99c3e16.
- Cache: `CURATION_CACHE` is set in the clone's untracked `.claude/settings.local.json` (the lead, 644521667); a
  session started before it exports it by hand. The module-creator plugin's tools run from the shell through a
  fastmcp stdio client (`StdioTransport` with `env=dict(os.environ)`, else the proxy is lost and every call says
  "Network is unreachable"), run from the plugin's folder with `uv run --no-dev python`.
- Coronary: rs5742904 (1689cae) and rs76353203 (d60622f), rs186696265 (ff5767c), rs3798220, rs515135 done; replication of APOB R3527Q asked of the scout
  (644522043). This session has no multiplexer pane, so it cannot compact itself between rows: the person types
  `/compact`.
- RM2 landed (c63306e): before each row commit run `uv run curate check rows <module>` and `uv run curate check
  quotes --module <module>` (exit 4 = could not check, never a pass); `uv run curate fetch PMID` fills the cache
  (abstract where no open full text: keep the plugin's full texts). Both pass on the two coronary rows.
- RM3 landed (8c87ac0): the seed is frozen at `modules/<m>/seed/` (the pulled 2.0.1); read the seed there, since
  `spec/` is the export's output. Each vocab weight scale needs `compute:` (`neg_log_or`, `neg_beta`, `beta_over: K`);
  negatives take a `text` key.
- Anton, 2026-11-29 (644542218): "If something can extend existing modules just run curator to do it." Plan
  given (644542325), on the default unless he objects: after coronary's large-effect rows, `curate pull` each
  extension (food and drink onto lactose_tolerance; Alzheimer's beyond APOE onto the Kunkle 2019 test module; type 2
  diabetes onto diabetes_genetics; injury and tendon onto vo2max), draft its REQUIREMENTS.md from its README, queue
  it after vo2max. The scout is asked to mark which module each idea extends. unattended.
- Taken from the scout (644542453): vo2max tendon and injury (in vo2max PROGRESS); SERPINA1 in three modules
  (coronary rs112635299, lipidmetabolism rs17580 = S, thrombophilia rs28929474 = Z): read what each claims when
  its row comes up, with the scout's papers.
- Joint index (03e2df9): look a variant or PMID up in `index/variants.csv` / `index/studies.csv` before taking it;
  after a row or note lands, `uv run curate index` and commit it with them (`--check` exits 1 when stale).
  Anton's rules (CLAUDE.md §8): each module its own topic; one module curated at a time.
- The lead (644572649): new v6 modules get folders, queued after coronary in the scout's order, sleep, rhythm and
  quirks first. The curator finishes the coronary rows in hand (rs515135, the last large-effect one), then takes
  sleep and quirks, unless Anton says coronary to the end first.
- Anton (644572753): "you can use chatgpt 6.2 sol as reviwer for new entries": a second-model review of new rows,
  through the kit's consensus engine (a preset naming that model), once a batch of rows lands.
- Anton (644573457): rework the Big Five personality module from a new Nature study (s41586-026-10992-9). Taken as
  the next module, ahead of sleep (reply 2026-11-29); the lead asked to pull the published module and queue it.
- Big Five held (77dc486). Paper title-checked, full text and supplement cached
  (`pmid-42686911.txt`, `pmid-42686911.supp-41586_2026_10992_MOESM3_ESM.txt`, lead SNPs in sheets 6-10).
  REQUIREMENTS.md drafted (6eb0dfe); three decisions posted in human decisions (644583328), defaults in force.
  The plugin client is copied to `jmc.py` in the account's data area (shared with the other seats).
- Big Five vocab.yaml in (49af91a): no weights (scale none), directions higher/lower; the lead made the check and
  export accept them (644590298): genotype states all `neutral`, no genotype weight, an `effect` kept for details. The beta's unit is not in the main text (Methods are in Supplementary
  Information, the .docx, not yet read): rows say `effect_unit` unknown until read.
- Next: Big Five rows, the 39 legacy variants in the anchor's lead or independent sets first (computed from
  Suppl. Tables 6-10, column 'Independent Significant SNPs'); then sleep_rhythm_quirks (REQUIREMENTS.md and vocab.yaml from its topic's studies), then its rows; coronary's
  remaining rows wait after it. Coronary's old pointer: by `modules/coronary/PROGRESS.md`. Aragam's
  supplement is cached (`pmid-36474045.supp-41588_2022_1233_MOESM4_ESM.txt`, each sheet under `## sheet STn`).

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
