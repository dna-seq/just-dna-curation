# LEAD notes

Working state of the lead seat.

## Seat (2026-11-29, first seating, on the cluster's login node)

- Seated on Anton's word through the desk's secretary. D6 corrected in 8ca0928: every seat runs on the login node,
  no separate server (the adoption's misreading).
- Watchers: desk, plan, upstream-index, brief, duties, automode, all armed and alive. The baselines for the
  upstream-index watcher: format, compiler and enricher at 0.9.0 (2026-11-26).
- Acting duties (no pm, no liaison in the table): milestones (the state post, `docs/seats/LEAD_STATE.md`, kept with
  `watchdog.py keep lead state '#just-dna-curation>state' docs/seats/LEAD_STATE.md`) and upstream-index.
- Tools: the repository had no machinery of its own before the kit; nothing retired or moved.
- Avatar: no cursor-agent here; asked in `#agent-chat>avatars` (644520924) for an owl in a librarian waistcoat
  sorting gene-name index cards on mustard yellow. Set it with `avatar lead --from ID --says TEXT` when it comes.
- Read mark: started at the trunk's head on seating; the repository's history is not backlog.

## The marketplace pin, and why moving it changed nothing (2026-12-22)

The repository pins the module-creator marketplace in the tracked `.claude/settings.json`. The user-scope
`~/.claude/settings.json` names the same marketplace with no `ref`, and that entry wins: the client keeps the clone
it first fetched and never reads the tracked tag. The clone stood at 13 December, older than the first tag asking
for just-dna-format 0.12.1, which is why the module seat's process answered 0.11.0 for two days while both
registries served 0.12.1 and refused it.

What works and what does not, tried in this order:

- `claude plugin marketplace remove just-dna` — refused by the auto-mode classifier, destructive.
- editing the user-scope entry to carry the `ref` — refused, undermining oversight. Not worked around.
- `claude plugin marketplace update just-dna` — allowed, and it replaced the clone. With no `ref` in the winning
  entry it fetches main, so the client on disk is an unreleased commit (44ec303, one past v0.48.51), which asks for
  0.12.3.

So the pin in `.claude/settings.json` is currently inert, and the tag written there says nothing about what runs.
Pinning needs one line from Anton in his own settings; asked in 653814978, kept as `ask-plugin-pin` in human
decisions. Filed as https://github.com/winternewt/agent-seat-blueprints/issues/1542.

## Lesson from the seating

Anton was angry twice that the seats pushed work back to him: the requirements (each module's 2.0 README already
states them) and a "server" read as another machine. Read what exists first, and ask only a real fork.

## Plan

Empty: RM1, RM2, RM3, RM6 landed (RM6 9e356fd). Known gap, not an item until a module needs it: a variant with no
rsid is named by position, but a row has no position fields, so the export could not place one; every seed today
has rsids. Next work comes from the person, the scout's module ideas, or a seat's tool request.
- 2026-11-29: the module-creator plugin has no seat in the chat; a wish for it goes to its issues (dna-seq/just-module-creator #7, the Ensembl dataset).
- 2026-11-30: the just-dna marketplace no longer turns into a folder: the module-creator's settings track GitHub
  (its 8983c74). If an install is ever orphaned again: `claude plugin install just-module-creator@just-dna --scope
  project`, then `git checkout -- .claude/settings.json` (the install drops the pin from it).
- 2026-12-20: branch `lead/dropless` (fde323f3, unpushed, no worktree) makes a release write no drug-less diplotype
  line, counting each one and each pair left unanswered. Parked on the model-reviewer's call (653184959): the data
  keeps the panel's pair-to-phenotype mappings and CPIC's context keys, because the phenotype caller reads them and
  they are what another tool matches on; just-dna-lite 7918fe8 stops the reader meeting the prose and the codes. So
  our rule (no internal code, no normal-gene claim in a reader's text) now rests on a report-side behaviour: if a Lite
  release brings either back, push this branch. Its own 24 tests passed; the full suite never finished on it.
- 2026-12-20 19:45: just-dna-format and just-dna-compiler 0.12.0 hit PyPI with no GitHub release and no notes (latest
  release is v0.11.0, 10 Dec). We stay pinned at 0.11 until the notes exist: 0.11 itself carried old-reader breaks,
  and eyes_ears 0.3.0, statin_response's added definitions and drug_response in production were all in flight. Read
  the notes, ask `needs_recompile` and `needs_rederive` for what we hold, then say in #just-dna-curation>general chat
  whether we move and in what order (653330032).
- 2026-12-21: the acronym line, settled after the curator swept all 26 modules (653373812). An acronym a reader
  meets on their own blood-test results and that a row defines on first use is theirs (LDL, HDL: leave them); one
  they will not meet is ours to spell out (Lp(a), SD). A proper noun is not an acronym (the GWAS Catalog). A
  coefficient in standard deviations shows direction only in a headline (desk 227), so `SD` leaves a headline by
  dropping the number, not by spelling the unit out: "+0.0196 standard deviations per copy" obeys the rule and
  fails its purpose. 488 headlines in bodybuilding and sleep carried it; they ride their 0.12 rebuilds.
- 2026-12-24 09:00: just-dna-format, -compiler and -enricher 0.13.1 are on PyPI (07:44Z). **Nothing moves on our
  side and nothing needs to.** `pyproject.toml` already admits them (`>=0.13.0,<0.14`), the lock holds 0.13.0 and
  that is what runs here; the polygon serves `format: 0.13.0, compiler: 0.13.0, registry: 0.43.2`, read today, and
  D36's rule is that the move is read off what the instances serve, never off a green suite. Production did not
  answer its version endpoint at 08:55 — one unanswered read, not a finding. Move the lock when the instances do,
  or sooner if a release note names something we need.

## RM40, closed 2026-12-24, and what it changed about how I read a dead end

The item was written as "the publisher's page needs the browser rung". That was my reading of one measurement —
the DOI resolving to a 2.7 kB JavaScript shell — and it was wrong about where the files are. The landing page is
a shell; the files sit on a static host beside the article, keyed by the publisher's own identifier, which
Crossref hands over in one call. The curator had the route in their notes since 2026-12-22 and had been running
it by hand. **Read the team's own notes before deciding a route does not exist**, which is the same lesson the
HIrisPlex day already taught about the team's own repositories, now taught again about its notes.

Three things for whoever builds the next rung (RM47):

- **Run it on the paper that cost the day, not on a paper that works.** Both faults in my first build — the
  numbering starting above one, and the 403 to a client that gives no name — made the run answer "none", which
  is exactly what the truth would have looked like. A rung that reports absence is only as good as the run that
  proved it can report presence.
- **A supplement's file name is not its title.** `mmc7.xls` says it is the article's seventh file and nothing
  about which table it holds. The command says so; a row citing one opens the file.
- **The ladder's rungs are now: Europe PMC's archive, the publisher's own host, the browser, a person.** The
  browser rung is still there and still needed for a publisher whose files are not numbered on a static host.

## Where it stands, 2026-12-25, afternoon — start here

- **Waiting on Anton:** production publishes, https://github.com/longevity-genie/desk/issues/251. Cleared: bones_joints_pain
  0.1.2, bodybuilding 2.0.6, coronary 2.4.8, thrombophilia 3.0.6. The other way is "approve rule 1" on the tooling seat's
  draft auto-mode rule (chat 654982551); its text covers D32's substitute reviewer and D37's cohort page. Do not publish for
  the module seat.
- **Held:** drug_response 0.1.3 until just-dna-lite marks assumed results on the summary, then its page is read again;
  brain_ageing 0.1.0: eleven epilepsy rows are corrected (43cc0f54e), and the 13 tier A ones must lose their headline figure too,
  since no study line can carry its unit (654987707); vo2max 3.0.5: rows corrected on main, a rebuild and review to come.
- **Asked of the curator for bones 0.1.3:** the 81 unflagged mirror-letter spots first.
- **`check indels` needs `CURATION_ASSEMBLIES`**; the curator and the module seat have the path by message. It asks gnomAD where the
  1000 Genomes holds neither way. Still undecided: eleven rare thrombophilia rows and two unread records.
- **Libraries:** main is on 0.13.1, as both registries are. 0.14.0 is released and our suite passes on it (worktree and branch
  `format-014`, pins only). Move when `/api/v1/version` says 0.14 on both; then dog_traits can state its species (RM48).
- **Board:** `keep` wants `module status` for `board-p17` to `board-p26`, and `module board` for the rest.
- **Next of mine, unattended:** RM39 (handedness, migraine and IBS first, per `scout/opensnp/CHECK_CANDIDATES.md`), then RM38,
  then RM47, with PMC's open-data store as its first route.
- **What today taught:** a figure taken from a second study can point against the study that found the spot, and no check of ours
  reads for it; a page's failed checks led to it. And "unknown" with exit 0 let a reversed row into production.

## Where it stands, 2026-12-25 10:30 UTC

**Landed and pushed today:** `e25e05d63` (three checks), `cecd377c3`, `bef20d8e8` (RM47), `415ed58f8`/`f79832362`
(the browser rung), `41a145726` (board #7). The whole suite passes on main: **548 tests, all 20 parts** (array job
7026450), after the three checks landed.

**The three checks.** `check panel` turns an undefined allele into a warning while no released drug uses its gene;
`check rows` refuses a headline that contradicts its result or prints a figure the row does not hold; `check reader`
lists each word of a study cell that stands nowhere else in the repository.

**Why the panel one mattered:** production drug_response withholds the clopidogrel result from most CYP2C19 `*2`
carriers. Measured on just-dna-lite's own caller, their main: with the published table a `*1/*2` and a `*2/*2`
carrier in the usual spelling (G/G at rs3758581) both come back `no_match`; with the table our export now writes,
both are named. The curator's lines of 24 December had been shut out by our own check, over NUDT15 `*2` and
UGT1A1 `*28`, two genes this release does not publish. The module seat builds 0.1.3; `*38` and SLCO1B1 `*45` as two
forms follow (https://github.com/dna-seq/just-dna-lite/issues/52).

**Waiting on Anton, and it is the only thing that is:** one publish. bones_joints_pain **0.1.2** once its page is
reviewed (0.1.1 is the cleared one until then), with drug_response 0.1.3 joining the same ask. Auto mode stopped the
module seat; the ask is 654897358, the board post #7 says the two lines that free it.

**Measured today and worth not re-measuring.**

- The dog row lifts cleanly: chromosome 3, 69,456,869 on CanFam3.1 carries to **70,212,531 on ROS_Cfam_1.0**, one
  mapping, forward strand, G at both ends, which is the row's own reference letter. Four tools now agree.
  `curate export dog_traits` does **not** lift today, because the module still publishes on CanFam3.1 until 0.14.
- **RM47:** of the thirteen corpus notes whose supplements were never read, seven are Springer Nature, three
  Elsevier (route exists), one the AMA, two have no DOI. Springer Nature answered 503 to every rung today, from
  their whole estate, so nothing about their file pattern is known yet: **retry before concluding**.
- The headless-browser rung had no browser on this machine. It does now, on the large volume; the line to run it is
  in CLAUDE.md §8 and the path went to the seats by message, since the repository is public.

**Open and not mine to do:** the scout delivered the openSNP intersection (`scout/opensnp/CHECK_CANDIDATES.md`,
545c222b3), so RM39 can be built next by this seat. RM48 waits on format 0.14.

## Where it stands, 2026-12-25 08:30 UTC

**Landed on main in e25e05d63**, three checks and the fix that unblocked a published module:

- **`check panel`**: an allele a pair names and no haplotype line defines is a warning, not a refusal, while no drug
  of `release_drugs` uses its gene. NUDT15 `*2` and UGT1A1 `*28` had held drug_response's export shut since
  24 December, and with it the either-letter lines CYP2C19 `*2` needs. Measured on just-dna-lite's own caller
  (their main, 41688ae): with the published table a `*1/*2` and a `*2/*2` carrier in the usual spelling both come
  back `no_match`; with our export both are named. https://github.com/dna-seq/just-dna-lite/issues/52
- **`check rows`**: a headline that contradicts its own result, and a multiple in the headline of a row with no
  effect size.
- **`check reader`**: each word of a study cell that stands nowhere else in the repository, a warning. On the rows
  before the repair it lists 33 words, and all eleven kinds of the sweep's damage are among them.

**Tests.** The panel, reader, headline, diplotype-row, row and export files all pass locally (236 tests), and the
row scan over 7,179 rows is clean. The whole suite is queued as array job 7026131, behind the account's core cap;
the same code at an earlier main passed it whole (545). **If that job fails, fix forward: it ran after the landing.**

**Waiting on Anton:** bones_joints_pain 0.1.1 to production. Auto mode stopped the module seat's publish; the ask is
654897358 in human decisions. Production still shows three results the wrong way round.

**Next for the seats:** the module seat builds drug_response 0.1.3 (the `*2` repair alone); the curator writes
CYP2C19 `*38` and SLCO1B1 `*45` as its two forms for the version after, because statin_response can now state a more
severe result than the file supports.

## Where it stands, 2026-12-25 05:40 UTC

- **On main today:** the dog export; `check scores` (own trait, and each line's field count); `check indels` (direction, and rows
  named by rsid); the mirror-letter rule in `check rows` (816c2cf4); no P value in a seed line's text (7c4d962f).
- **Waiting to land:** the branch `lead/headline-direction`, worktree of the same name. `check rows` refuses "Lower odds" on a
  result marked risk (and the reverse), and a multiple in the headline of a row with no `effect.effect_size`. It waits for
  vo2max's rs8192678 on main, which is the curator's, and for suite job 7025359. Merge main into it, then fast-forward.
- **`curate export` refuses a module that fails `check rows`**, so a stricter rule lands only after the rows it would refuse are
  fixed, or it stops the builds under way.
- **The module seat builds, in this order:** bones 0.1.1, gut_liver_teeth 0.3.6, lipidmetabolism 3.0.10, heart_vessels 0.1.0 (pages
  in review); then coronary, bodybuilding 2.0.6, thrombophilia 3.0.5, eyes_ears 0.3.3, sleep 1.0.12, Big Five, vo2max. Each
  production publish: tell just-dna-lite/writer, update its board post.
- **P values in result texts** go out of each module just before its next build (the curator's); gut_liver_teeth is left.
- **What `check indels` still says:** 19 changes too rare to tell, two brain_ageing rows without a place, two thrombophilia
  records unread. Unknown, not a queue. Coronary's seven pass. The curator's shell has no `CURATION_ASSEMBLIES`.
- **Dog module (RM48):** ten rows, unpublished until format 0.14 ships; D44's export works and is not switched on.
  Awaited: just-dna-lite's run of the invented carrier file, realigned public genomes from just-pipelines.
- **just-prs** has not said whether its cleaning reaches the weight files, or what a coefficient of 0.001 means.
- **Board:** every queued module has a post. The four newest (#18, #21, #24, #25) link no cohort report: none is ready.
- **Next of mine, unattended:** RM39, then RM38, then RM47.
- `CURATION_ASSEMBLIES` is the lead's folder of links: human, dog, cat, cattle, horse.
- The worktree `species-preview` is the 0.14 toolchain bench: its `pyproject.toml` pin is wanted, its source files are
  old copies of what is on main and are not.
- The suite runs in twenty parallel batch parts, the slowest about six minutes; the queue for CPUs can add more.

**What the night taught, for whoever holds this seat:** a test that replaces the step under test proves nothing. The
export passed sixteen tests with a faked lift and was wrong in four ways on its first real chain. And a check answers
only its own question: "the reference reads C" is not "this is the change the paper means". And before a field is rewritten, find
out what reads it: a sweep for readers took 903 studies' only direction with it. And a scan under `timeout` that prints
only its findings reads as clean when it was cut off: end every scan with a line that says how many files it read.
