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
- Big Five rows (2026-11-30): 36 in, through b908ba7. The 10 seed variants that are anchor leads at tier A; 26 of
  the 29 inside a lead's independent set at tier C on their own earlier GWAS (Nagel 2018, Luciano 2018, Baselmans
  2019, Nagel 2018 item-level), flag `in_lead_set:`. Verdicts `re-tiered` from `none` (lead, ca88515). The seed's
  "betas" are those GWAS' Z values; five seed genotype sets sat on an untested alternate (db-ensembl-116). Codex
  reviewed both batches (codex-delegate relay, --read-only); fixes in 8a520b5 and b908ba7. Generator scripts in the
  account's data area, curator-scripts/big_five (legacy.py holds the sources, plan.json which rows use which).
- **A new file must be `git add`ed before `git commit --only -- <dir>`**: on a directory path, `--only` commits
  tracked files only and leaves new ones untracked, silently. 26 rows sat outside three pushed commits until the
  reviewer saw them untracked. Check `git status --short` after each commit.
- Big Five (2026-11-30, later): 1,275 rows. Tier A 424 Replicated leads and tier B 815 Novel leads, all verdict
  `added`, generated by genA.py and genB.py from the anchor tables (backed up in curator-scripts/big_five with
  their inputs); each batch reviewed by Codex on a 40-row sample. Questions on the desk: #110 scope (mood rows),
  #111 size (all leads or replicated only), defaults in force. A background waiter written as
  `while pgrep -f PATTERN` matches its own command line and never ends: wait on a pid with `kill -0`.
- Big Five legacy (2026-11-30): 1,532 rows in all; rows3.py writes every legacy row outside the lead sets
  (`rows3.py all`: c3.txt plus batch3.json), extract3.py parses every cached table for every seed variant,
  split3.py sorts what is left; rerunning genA, genB, rows2 and rows3 reproduces the committed rows. 37 left, in
  PROGRESS. A generator change goes to every generator that shares the template, and all four are rerun.
- Next: the 33 legacy variants without a table (their own GWAS: Nagel item files not cached, Kichaev, Hill), the
  2 extraversion rows (Lo 2017 Table 1; REQUIREMENTS' tier C names only neuroticism and affective traits), then the last lead-set ones (rs114658852, rs7218235: Turley 2018 MTAG, pmid-29292387, full text cached, its
  NIHMS supplement-4.xlsx has no direct URL yet; rs4484649: Wendt 2023, pmid-36244801, abstract only); then sleep_rhythm_quirks.
- Kit reports (2026-11-30): punch-in's "no account in pool" refusal naming no way out filed as kit #750. A second item
  (an onboarding bootstrap's marketplace mismatch) was not filed: its details were lost to a context summary.
- sleep_rhythm_quirks (2026-11-30): 385 rows over seven traits (insomnia 57, napping 114, walking pace 75, handedness 40,
  restless legs 25, reaction time 5, beat 70), each from its source GWAS's own lead table, a second-model review per trait.
  Generators in the account's data area, curator-scripts/sleep (one per trait; vepdb.py writes gene lookups as citable
  db-ensembl-116 lines). Ebbinghaus waits for its paper's text (abstract only). Desk #112 (REM sleep), #113 (bitter taste).
- Big Five after 3.0.0: the module seat's findings 1-3, 5, 6 fixed (26648b5); finding 4, the 24 seed lines with
  2.1.2 text, asked of the lead (644656934), my lean: minimal rows with unchecked records.
- Lessons: a table's lead column can include signals that are not leads (check against the paper's own lead list);
  Europe PMC returns 502/503 for hours at a time (retry later, it came back); when two traits share a variant the row
  follows the smaller P and keeps the other trait's studies.
- sleep_rhythm_quirks curated to a stopping point (2026-11-30): later-GWAS replication searched, none qualifies
  (e5482a3); Ebbinghaus paywalled, left out on desk #117's default; the module seat built 1.0.0. Holder cleared.
- coronary resumed (2026-11-30, holder: curator): rs5742904 replication read (Shen 2010 Amish calcium added),
  rs11591147 kept at A, rs7692387 kept at B with `locus_overlap:` and its aspirin text removed (ba9bca6).
- Lesson (coronary, 2026-11-30): I dropped eleven legacy rows as LD proxies on the "dropped" bullet alone; Decision 2
  of the same REQUIREMENTS keeps them beside the lead with `locus_overlap:`. Codex caught it and the drops were undone.
  Read a module's Decisions before any drop or re-tier, not only its evidence section.
- Lesson (coronary, 2026-11-30, fourth review): before calling a paper unreachable or a tier unsupported, grep
  the cache and the corpus for it (`ls $CURATION_CACHE | grep PMID`, `corpus/pmid-PMID.md`). CARDIoGRAM 2011's main
  text was cached and noted since 11-29; I re-tiered MIA3 to B for want of it. Only its supplement is missing.
- coronary, 2026-12-01: all eight legacy rows beside a lead and the weaker overlaps (CXCL12 x2, PCSK9, SMAD3 to D,
  LDLR) read; seven Codex reviews fixed. Two questions open in human decisions with defaults applied: 644898600
  (older consortium papers count as the second study) and 644906545 (a lead below r2 0.8 standing in for the anchor).
- Lessons (coronary, 2026-12-01): Nikpay 2015's supplement is cached (pmid-26343387.supp-...) and holds most legacy
  variants' own results (Suppl. Table 2): look there before resting tier on a proxy. When quoting a sheet row by
  index, print the line itself before writing it (one quote landed on the header). Ensembl's "no pair returned" is
  unknown linkage, not none. A seed genotype pair can be on the wrong strand (rs501120 A/T for a C/T SNP): compare
  seed alleles with Ensembl's before reading the evidence.
- Lesson (2026-12-01, twice): `git commit --only` takes a shared file whole, so the lead's uncommitted CHANGELOG line
  went out in f13291b and again in f041e5c. Before naming docs/CHANGELOG.md (or any shared file) in a commit, read the
  full `git diff` of that file, not its stat; if a line is not mine, leave the file out and ask its writer.
