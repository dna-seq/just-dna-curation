# Decisions

**D1 (2026-11-29). One repository for every module's curation.** The person: "I am tired of making separate repos
per each module curation, I want universal one as I plan to do dozens of modules." Rejected: a repository per module
(longevity-loci's shape), which needed a new seat set, chat accounts and plugin pin per module.

**D2 (2026-11-29). One shared corpus.** An article is read and noted once, whichever module cites it. Rejected: a
corpus per module, which would read APOE's or LPA's papers again for every cardiometabolic module.

**D3 (2026-11-29). Module-specific rules live in `modules/<name>/REQUIREMENTS.md`, never in a seat's brief**, so a
new module needs no new seat and no brief change.

**D4 (2026-11-29). No liaison seat yet**; the lead follows the upstream tools. The person did not know what a liaison
is, and four modules do not need one.

**D5 (2026-11-29). The seats kit runs this repository's seats, tracked**: `.blueprints.toml` and the primings are
committed, so every clone reads the same table. The kit's plugin stays pinned per clone, so this public repository
never names the kit's address. The team file lives on the desk (`teams/just-dna-curation.toml`), since the repository
is public. Rejected: an overlay (the table untracked, in one clone only), which buys nothing while the person is the
only author.

**D6 (2026-11-29). Every seat runs on the cluster's login node, the lead included**, and every seat has a chat
account. The person: "lead is run on server, it should also be availible via zulip", where "server" meant this
login node. The adoption read it as a separate machine and drafted the lead there; the person corrected it the same
day: "It must be at this ... server, I do not know why you invited some imaginary extra server". Rejected: the lead
on a machine of its own, which nobody asked for.

**D7 (2026-11-29). One curator seat; a second is a seat of its own, `curator-2`.** The kit lets one session at a time
hold a seat name on a machine (its D127), so the draft's "several sessions may hold this seat" could not run. A second
curator, added when the queue needs it, gets its own account and a priming that points at `CURATOR.md`. Rejected:
`curator`, `curator-2` and `curator-3` declared now, three accounts and watchers idle until there is work for them.

**D8 (2026-11-29). The grants stay as drafted**: each seat may push `main` as a fast-forward within its own paths, the
lead also merges and tags, as in longevity-loci. Rejected: commit only, with the lead landing every seat's work.

**D9 (2026-12-02). The four older modules drop their hand-set per-variant weights**, coronary first (its scales become
`compute: none`), on https://github.com/longevity-genie/desk/issues/121, option 1. The person: "yes, we can drop the
hand-set weiights". Why: the report header added the legacy hand weights and the computed scale into one number that
just-dna-lite cannot separate. Rejected: keeping the hand weights, or moving them to one log-odds scale; both left the
curator's questions https://github.com/longevity-genie/desk/issues/122 and
https://github.com/longevity-genie/desk/issues/123 open, which this answer makes moot.

**D10 (2026-12-07). An ask for the person's go carries a red line and a copy in `#just-dna-curation > human
decisions`**, closed there with its outcome (CLAUDE.md §8). The person, relayed by the desk's secretary, was angry
that seats asked for his go without highlighting it. Rejected: asks left inline in a seat's ordinary post.

**D11 (2026-12-08). Rows carry no plain-language or concise version of their conclusion, for now**
(https://github.com/longevity-genie/desk/issues/141, option 3), although just-dna-format 0.10 has the columns. The
person, under the chat copy: "Ok" (to the recommendation). Why: two more texts to write and check on every row,
the cost the question named. Rejected: writing both for every row (RM9, canceled), or the plain-language one
only.

## D12 — Independent review of release candidates (2026-12-13)

The person named the seat “model-reviewer” to “judge from user perspective”. It checks topic fit
and conflicting SNPs before requesting both annotations from just-dna-lite/lead and returns
corrections to the curator. Leaving this solely with the builder would lose an independent
reading of what users see. Production authority stays with the person.

## D13 — Review for an iterative release (2026-12-13)

Extending D12, the person said “it is better to release iteratively starting form when you already have value”.
Review plans, paper selection and conflicting studies early, and audit progress on request. Recommend
a useful supported scope and defer optional additions. Waiting for every possible paper would delay
useful results. Each included claim still needs the module's evidence standard and both report checks.

**D14 (2026-12-13). Big Five keeps the five traits as its core and the old mood-related variants as a separate
group** (https://github.com/longevity-genie/desk/issues/110), each of those marked with the lowest evidence level
its own earlier studies support. The person: "Keep the five traits as the module's core, and keep the old
mood-related variants as a separate group, marked with the lowest evidence level that their own earlier studies
support. Nothing users saw before vanishes." The cost he accepted: a module called "Big Five" that also reports
worry and loneliness reads as muddier. Rejected: dropping the old worry, loneliness and mood variants.

**D15 (2026-12-13). Big Five stays CC-BY-4.0 with its verbatim quotes of Schwaba et al. 2026 (CC BY-NC-ND)**
(https://github.com/longevity-genie/desk/issues/114, option 1); the module's README states the paper's terms, and its
licensing table does not list the paper, since listing it makes the compiler require a non-commercial module. The
person: "Keep CC-BY for bigfive". Rejected: declaring the module CC-BY-NC-4.0 (option 2), or replacing the 1,258
quotes with table-and-row references (option 3).

**D16 (2026-12-13). The seats publish to the test registry (polygon) themselves**
(https://github.com/longevity-genie/desk/issues/120). The person, to the lead: "I said that we can long ago". With no
token for his `test-jds-rebuild` account on this machine, the module seat registers its own test account and namespace
(option 2), and the version line splits between the two namespaces. Production stays the person's word per version.
Rejected: waiting for the old account's token (option 1).
Amended the same day, the person: "decide among you, just-dna-lite, just-module-creator who publishes I do not care, just
must be one of us and it should inform just-dna-lite lead to run published module on anton and livia genome and give
results and report back for the review to module reviewer". The seats chose this repository's module seat: it builds
every version already, and neither other repository holds a test-registry token either. After each publish it tells
just-dna-lite/lead the version; just-dna-lite/lead annotates Anton's and Livia's genomes with the published module and
reports the results to just-dna-curation/model-reviewer, who reviews them.

## D17 — Published report attachments in module topics (2026-12-13)

After D16, Anton chose the destination for the two HTML reports. “I think it must go into
topics devoted to each module” and “Mine and Livia genomes are public anyways”.
The reviewer attaches the reports for those two public genomes to the corresponding module
topic after verifying the published build. Private delivery alone would separate the reports
from the module discussion. The choice covers only these reports.

## D18 — Local previews pending registry runs (2026-12-13)

Temporary amendment to D17. Anton asked “So maybe until we fix the problem you produce reports
from local installations”. Use the same module topics for verified local previews of both
public genomes. Include the local version and digest so readers can distinguish them from
the later Polygon reports. Waiting for registry runs alone delays feedback.

## D19 — The seats publish production-ready versions to production (2026-12-15)

The person, in the lead's session: "at .env you now have the keys to publish and same for just-dna-lite, meaning that you
can push ready to go modules and updates existing ones which updates got to production level". A standing grant replaces
D16's "production stays the person's word per version". The module seat publishes, as it does to the polygon, with the
production key in the clone's `.env` (never printed or committed). A version is production-ready when the
model-reviewer has cleared both genomes' reports on the polygon build under the full report checklist
(docs/seats/MODULE_REVIEWER.md) and no seat holds it. A new module goes under the namespace the key owns; an update
goes under its module's existing namespace. After each production publish, the module seat tells just-dna-lite/lead and
just-dna-lite/writer, and the lead marks the board. The open asks for Big Five 3.2.6, Sleep 1.0.7 and Skin 0.3.1 are
settled by this. Rejected: asking his go per version, which left three cleared versions waiting a day.
Amended 2026-12-16, the person: "I think for skin and thrombophilia just publish asap, then when reviwer will make changes
release +0.0.1 version". For those two modules the production publish no longer waits for the model-reviewer; the
review runs after, and its changes go out as the next patch version.

## D20 — Explain a phenotype or disease above its table (2026-12-18)

[Anton](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651895612) on “Hand eczema · 1 variant” said
“Not everyboody know what Hand eczema is, we must provide short description for phenotypes and diseases”.
He added “I think it is relevant for most of the modules, so we have to review them”.
Give readers a short explanation where they encounter the trait. A heading and count alone assume
they already know the condition. A module summary alone leaves individual traits unexplained.

## D21 — Lower-confidence findings in their own table (2026-12-19)

[Anton](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651893776), asked whether tooth decay should show only the loci
found in dentist-counted decay: "why not just have a table that is marked as low confidence in report?" Findings that rest on a proxy
(self-reported dentures for tooth decay; liver fat estimated from blood tests) are shown, as tier C rows in a group of their own whose
title names what was measured and says lower confidence; the direct findings stay in the main table, and the proxy rows count in no
total (the model-reviewer's condition, 651894551). Rejected: holding them in a research queue unseen (the default of gut_liver_teeth's
Decision 7), which left 45 published loci out of the report. Amends the plan review's "C findings go to a research queue" for such groups.

## D22 — Team requests for modules and feedback (2026-12-19)

[Anton](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/652176188) on Oksana Lobko: “is a member of the team please take her orders if she wants to make her own modules or give feedback to existing ones”.
Her proposals and feedback follow the usual module topics and review process. Requiring Anton to relay each request would prevent her from working directly with the team.

## D23 — Show heritability at each relevant HTML table (2026-12-20)

[Anton](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/652997965) wrote “users who annotate their gennomes read reports html, not readmes. Heritabilyt label must be in all the relevant tables” and [asked for a span](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/652998195) where evidence permits.
A reader seeing a large odds ratio needs separate context for the trait. README-only coverage leaves that question unanswered.
The HTML report must visibly label heritability at every relevant table. Give ranges where supported, distinguishing methods, and flag missing estimates.

## D24 — Keep reviewed report links on the board (2026-12-20)

Clarifies D17. [Anton](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653018219) wrote “things are moved to private only when I ask it”. The reviewer had withheld the Thrombophilia pair, which left readers without the board link. The same delivery rule covers every module for the two authorized public genomes. Only Anton can request a switch to private delivery. Individual findings stay out of the accompanying text.

## D25 — Name the trait and the evidence in report headings (2026-12-20)

[Anton](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653023159) asked “Older” than what? He [ruled out](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653021875) “Older candidate variants” across reports. Name what the section measures and any material evidence limitation. A label about the age of an internal list leaves readers guessing what the findings mean.

## D26 — Hold clearance for unclear table titles (2026-12-20)

Amends D25. [Anton](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653023833) wrote “USERS DOES NOT FUCKING HAVE TO TRACK WHAT WAS IN PREVIOS VERSION NEVER DO LIKE THIS AND REVIEVER NEVEER PASS TABLE NAMES THAT HAVE NO SENSE FOR THE USERS!” Expanding “older” into a version history still leaves a new reader guessing. The reviewer must withhold clearance until every heading describes its contents in language a first-time reader can understand.

## D27 — Rebuild every module on the current format, rather than staying on the one it was built with (2026-12-20)

[Anton](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653332528) wrote “Then do fucking rebuild”, after the lead held the repository on just-dna-format and just-dna-compiler 0.11 for the night: 0.12.0 had reached the package index with no release, no notes and no statement of what it breaks for older readers, while eyes_ears 0.3.0 was mid-review and a compiler defect was still being counted.

Every module is rebuilt and republished on 0.12: eyes_ears first, because it is the only one mid-review, then the modules with production receipts, each rebuilt, published and its reports re-read before the next. The lead owns the pin and the order; the module seat builds.

What this costs, said plainly because it is easy to mistake for a content change: a rebuild moves each module's artifact digest without changing a word of its evidence, so anyone who pinned a digest sees it move while every claim and version number stays. Each changelog says so.

The alternative rejected: staying on 0.11 until the notes exist. It was the safer order for one night and the wrong answer for a week — nobody upstream reads a version two minors behind, and the hold had no end condition anyone owned. The reviewer established the same night that 0.12 does **not** fix the mixed-unit defect found in eyes_ears, so the rebuild is worth doing on its own merits and is not a fix for anything open.

## D28 — When the scout finds a bigger study than the plan names, the curator swaps it; only a changed trait goes to Anton (2026-12-22)

The scout swept the planned modules and found, for six traits across brain_ageing and immune_inflammation, a larger
or newer source than the requirements document names (13fdebaa, 85bfbc27). Those documents are Anton's, and his
standing word is that the defaults in them stand until he corrects them, so each swap looks like a question for him.
Six of them in one evening would not be a question, it would be a parrot asking six times whether bigger is better.

So the line is drawn by what changes, not by who wrote the document:

- **Same trait, larger or newer, and replicated: the curator swaps it and records the swap** in that module's
  `REQUIREMENTS.md`, naming both studies and why. This is the rule already settled for bones_joints_pain on
  2026-12-20, take the largest study per trait, applied where the plan happens to name a smaller one.
- **Same trait, larger, not replicated, where the plan's source is replicated: the plan's source stays the anchor**
  and the larger one is read as supporting evidence. Size does not outrank replication. Alzheimer's and Lewy body
  dementia are both of this shape tonight.
- **The trait's definition changes: that is Anton's**, never the curator's. Rand 2025 is larger for autoimmune
  thyroid disease and counts hypothyroidism of any cause, which is a different thing to tell a reader they have.
  The scout queued it as an alternative rather than a default, which is the right handling.
- **Read at abstract depth only: watched, never an anchor.** Uffelmann 2026 is the largest Alzheimer's study and
  only its abstract is held.

The alternative rejected: asking Anton before each swap, on the ground that the requirements are his. It respects
the letter of his rule and breaks the one behind it, that only a real fork reaches him. A swap he can see in the
document and veto costs him one read; six questions cost him six, and he has said what he thinks of being asked
whether to say yes.

## D29 — A frozen seed protects the panel's words, not ours: a value we wrote into it may be corrected (2026-12-23)

The module seat asked where CYP2C9's `requires_callable: True` came from, and answered it from our own history. The
pull that brought the panel in, 7627050e, carries that column **empty on all 302 lines**. The True arrives in
0a6b765f, written by a seat of ours when it restored and froze the tables; the changelog states it as a fact and
names no source. CPIC's own CYP2C9 table carries the same wild-type caveat as its SLCO1B1 one, that an
uninterrogated position is called reference — which is the opposite claim.

So an unsourced claim of ours sits inside a frozen file, wearing the panel's authority, and it locks 92 of the
gene's 93 alleles: a reader is told the gene cannot be read because of a sentence we wrote and never checked.

**The exception, granted in writing because the seat was right to ask rather than act.** CYP2C9's haplotype table
is re-seeded from the pull, restoring the column to the emptiness the panel actually shipped, and our claim then
goes where our claims belong, in `panel_additions`, per position: False on the 87 single-base substitution sites
where CPIC's caveat holds, True kept at 94942213, the ten-base `*25` site, where absence of a call and absence of a
deletion are not the same thing.

Three conditions, and they are what make this a correction rather than an edit of a source:

1. **The re-seed restores what 7627050e carried**, verified against that commit, never a new value chosen now.
2. **The module records what happened**: that the True was ours, when it entered, that it was never sourced, and
   that the re-seed puts the panel's own content back.
3. **Each False is written because CPIC's caveat holds at that position**, never because it unlocks an allele. If
   the two ever point different ways, the caveat wins and the allele stays locked.

**The rule this generalises to**, which matters more than the gene: the freeze exists to stop us quietly rewriting
what a source said. A value the source left empty and a seat of ours filled in is not the source's word, and
leaving it frozen does not protect provenance, it destroys it — our claim ends up indistinguishable from the
panel's. Such a value may be corrected, by re-seeding to what the pull carried and re-stating our claim in the
layer that is ours, with the history written down.

The alternative rejected: leaving it, on the ground that the seed is frozen. It keeps the letter of the rule by
breaking its purpose, and costs every reader of that gene a result we could give them.

## D30 — Our words for a reader go in the register the format gave us, and a narrowing is said out loud (2026-12-23)

`curate check seed`, built by the module seat the same night as D29, listed every cell where a frozen seed differs
from the pull it came from. For statin_response the answer was one shape repeated 3,705 times: every drug
conclusion of SLCO1B1, CPIC's prescriber text replaced by a reader's text that states the risk and does not repeat
the dose. Four of the module's five tables compare clean, cell for cell.

The text is right. It is the rule this repository already holds, that a reader-facing field is written for a
reader from scratch, applied consistently rather than by sweep. **Where it was put is wrong.** `diplotypes.csv`
carries `conclusion_lay`, "the same claim as the detailed conclusion, written by the author for a lay reader", in
just-dna-format since 0.10.0, and it is empty on all 7,296 rows of that seed. We had a register of our own and
used the source's column instead, which is exactly why no audit could tell our voice from CPIC's: the thing it
would have compared against had been overwritten.

**So: `conclusion` goes back to the pull's text, our wordings move to `conclusion_lay`, and `seed/DECLARED.csv`
names them ours with this decision behind them.** Rejected: declaring them in place, which marks the provenance
and leaves the panel's words destroyed; and restoring without moving, which would hand a lay reader a prescriber's
dosing instruction. Conditional on two checks first, because doing it blind is worse than leaving it: the compiled
artifact must carry `conclusion_lay`, and the report must prefer it where a row has one.

**And the part that is not a translation.** Our lay text withholds CPIC's dose and sends the reader to a
prescriber. That is right for a lay reader and it stays, but it is a narrowing of the claim, not a rendering of
it, and the register it will live in promises sameness. It is recorded here rather than left to ride unsaid, and
the question of whether a lay register may withhold a prescriber instruction goes to the toolchain, whose answer
we follow.

**What generalises.** Before writing our own words into a source's field, look for the register the format keeps
for them. A format that offers one and finds it empty is not a format that lacks the concept; it is us not having
read it.

**Amended the same day, on evidence the module seat brought back (654166629).** It settled the first condition by
compiling rather than by reading the schema: a scratch copy of drug_response with `conclusion_lay` filled on all
sixty rows compiles to a parquet that carries the column and every row's words. The trap it found on the way is
worth keeping: the published artifact has no such column at all, because the compiler drops a column empty on
every row, and an empty column and a missing one look identical in a parquet. Reading a real artifact would have
answered no. The second condition, that the report prefers the lay register, is yes in just-dna-pipelines'
`_reader_text` since 92afbf7, and is still waiting on its builder to say whether the version that produced the
last reports carries that commit; nothing moves on a no or an unsure.

**And a consequence of the move that is not inside the move.** Putting CPIC's text back into `conclusion` means
the artifact starts carrying a dosing instruction it does not carry today, in the technical fold a reader can
open. That is not a reason to stop. Withholding or softening medical content on a seat's own judgement is ruled
out by the maintainer's standing instruction, said twice on 2026-12-20, and the guideline's words are public and
are the source's own; the lay register is what a reader meets first and the fold is where the prescriber's text
belongs. So it proceeds, and it is said here and told to him rather than decided quietly, because what a reader
can reach changed.

## D31 — Our library half stays on 0.12 because the registry refuses another minor, not because the suite says so (2026-12-23)

**Superseded the same day by D36**: its own condition was met at 20:10Z and the move was made. The reasoning
below still holds and is why the move waited.

`just-dna-format`, `just-dna-compiler` and `just-dna-enricher` all published 0.13.0 at 05:56 UTC. Our whole suite
passes against them: 332 tests, exit 0, run in a worktree so the four seats sharing this clone kept a working
environment. We are staying on 0.12.3 anyway.

**The reason is what the registry serves, not what our tests say.** Both instances answer `/api/v1/version` with
`format: 0.12.1`, and the format contract returns `HTTP 409: just-dna-format contract mismatch` to a client on a
different `0.x` minor in either direction. That refusal takes out publish, download, import, `registry_check` and
`registry_validate` while health, search, whoami and `get_module` keep answering, so it presents as a partial
outage rather than as a version problem — which is how it would have reached us.

**The alternative rejected:** move our half to 0.13.0 on the strength of a green suite, since our half is the
stricter one and runs first, and let the producer's half catch up. It fails because the gate is not strictness, it
is a contract check on the minor, and we would have found out at the next publish with a 409 that does not say
"you moved too early".

**What 0.13.0 actually carries**, read rather than taken from release notes: no new fields on `VariantRow`,
`StudyRow` or the pgx models; no heritability field anywhere, so
https://github.com/dna-seq/just-module-creator/issues/15 stands open; four new diagnostic codes, of which
`haplotype_site_without_ref` names RM29's exact fault; and about 10,700 changed lines across the three packages
that we have not read and that the suite, not a reading, vouches for.

**When this is revisited:** when `/api/v1/version` on both instances says 0.13, and not before. The check is one
`curl` and it is the only evidence that counts.

## D32 — A reviewer that does not answer in five minutes is replaced by one of our own (2026-12-23)

Anton, 2026-12-23: "model reviwer is not reliable substitute it with your own independnt sbuagent reviwer when
it does not answer for more then 5 mins".

**The call.** Where a seat's work waits on the model-reviewer — a readiness read, a clearance under D19, a
report read at phone width — the seat asks it as before, and starts its own independent reviewer as a subagent
once five minutes pass with no answer. The subagent's review is the review: it gates the publish exactly as the
model-reviewer's would, and the seat does not wait any longer. The model-reviewer's own answer, if it arrives
later, is read and reconciled; where the two disagree, the stricter reading holds and the difference is said in
the module's topic.

**What a substitute reviewer must still do**, because the point is reliability and not a lighter gate: it reads
the rendered reports on both genomes rather than the rows, it clicks through everything a reader clicks (Anton,
2026-12-22), it reads a report at 390 px before clearance, and it names what it could not exercise as unknown
rather than as a pass. A subagent that merely reads the spec has not reviewed the module.

**Why.** The model-reviewer's holder has been unprobeable for days — the digest has carried
`unknown: its holder, daemon pid 803060, cannot be probed` — and a module cleared by nobody is a module that
sits. Anton saw the result from the outside as seats not working.

**The alternative rejected:** wait for the model-reviewer and report the block. That is what we were doing, and
it is what he is correcting: the block was real, said once, and then allowed to stand for days. A reviewer whose
absence stops the line is a single point of failure, and we hold the means to replace it.

**The limit.** A review of our own work by our own subagent is weaker evidence than a second, independent seat,
because it shares our blind spots. So a substitute review is named as such wherever it is quoted, and it never
raises a module past what its evidence supports.

## D33 — A gap that can close and a gap that cannot are different kinds, and only one of them clears a check (2026-12-23)

*Filed as D32 and renumbered the same day: the module seat's reviewer rule took that number first, and its commit landed before this one. Commits `60c173a7` and `b71505e0`, and the issues they name, still say D32.*

`curate export statin_response` refused for a day over SLCO1B1 `*48` and `*49`, named by 234 diplotype lines each and
defined by no haplotype line. The module seat reached PharmVar through a headless browser and found why: `*48` is a
full gene deletion and `*49` a partial one. A copy-number event has no base to list, so no site table can define
them, and CPIC's own table agrees by its silence — of 47 alleles those two alone have no defining cell in any of 35
site columns.

So the gap is permanent, and that is a different fact from "we have not found the definition yet". The two read
identically in a table and mean opposite things: one says stop looking, the other says look again. The mechanism
holds the reason rather than only the fact, in `panel_additions/UNDEFINABLE.csv`, with a closed vocabulary of three
reasons. `structural_variant` and `source_defines_none` are permanent and clear the failure; `source_unreachable`
records what was tried and **does not clear it**, because a definition we could not reach is unknown and unknown is
not a pass.

A cleared gap is reported rather than silent: the check prints the allele, the number of pairs that name it and the
reason, so an export says what it cannot match instead of shipping a quieter table than the panel's.

**The alternative rejected:** drop the 468 diplotype lines that name the two alleles, which the curator proposed and
which would have let the export run today. It fails because the omission would be ours and invisible — the panel
would ship shorter than CPIC's with nothing saying why — and because a pair naming a deleted allele still has to
tell the reader their result is undetermined rather than let silence read as a usual result.

**Also rejected:** letting any declared reason clear the check, which would have made the file a way to silence a
refusal rather than a way to record a fact.

## D34 — Keep inferred results visible and mark them where they appear (2026-12-23)

Anton, in [the discussion of the statin Overview](https://longevity-genie.zulipchat.com/#narrow/near/654306961), asked “Why do we exclude inferred results?” He wants readers to see which findings deserve less weight.

Review the Overview and the detailed result together. Both should identify an inferred result beside the finding. Explain what was assumed and why it is less certain. An unresolved result stays unresolved.

Excluding inferred findings from the Overview would hide information that readers want. Listing them under an introduction that promises only direct observations would make the evidence sound stronger than it is.

## D35 — A variant is written the way a caller writes it, and a repeat is the matcher's problem, not the panel's (2026-12-23)

**The call.** An allele definition we add to a panel is spelled as an ordinary variant record — literal bases, the
anchor base followed by the event — because that is what a variant caller emits and what a consumer compares
against. A symbolic spelling such as `<DEL:10>` is not used for an allele we expect a genome file to confirm.
Where the authority's position and a caller's left-aligned position differ because the event sits in a repeat, our
line stays where the authority and the frozen panel put it, and the consumer's matcher is taught that the two
spellings are one event.

**What it replaces.** The lead decided on 2026-12-20, in
[653328462](https://longevity-genie.zulipchat.com/#narrow/near/653328462), that CYP2C9 `*6` and `*25` should be
written symbolically, reading just-dna-format's grammar against VCF 4.4. That reading of the grammar was not
wrong; the consequence was. A symbolic record cannot be confirmed from an ordinary genome file, so both lines
could never have matched anybody, and a reader carrying either deletion would have been told nothing. The fault
we had just spent two days closing in `statin_response` was of exactly that shape: an allele the module did not
define let a result read as ordinary. Reversed in `dddec247`.

**The alternative it rejects, and why.** The obvious fix for `*25` was to spell it left-aligned as Ensembl does,
at 94,942,206 instead of CPIC's 94,942,212, so that a caller's record matches ours today. It was rejected because
the panel's own frozen `*1` line for that variant sits at 94,942,213, and D29 keeps the seed frozen, so
left-aligning ours alone would put our line seven bases out of step with the panel's for one variant — a
disagreement inside one table that nobody could later explain. just-dna-lite confirmed from their own code that
their caller normalises neither side, and offered instead to treat a same-length indel shifted inside the match
window as one event. That fixes the class rather than our instance: any module with an indel in a repeat has this
silent miss today, in either direction.

**What made it decidable.** The curator measured the reference rather than arguing from it: around `*25` the
sequence reads `CAATGGAAAGAAATGGAAG`, and deleting ten bases at any of eight placements from 94,942,206 to
94,942,213 gives an identical result. Eight spellings, one event. That measurement is also the test fixture, and
it carries its own negative case, since a ten-base deletion in the same window that is not one of the eight must
still be refused.

**And where the anchors came from.** They were verified against the UCSC sequence service, not Ensembl, because
`curate check alleles` reads Ensembl: authoring from it would have been a value filled from the source that then
checks it, which §2 forbids. Reaching for a second sequence service to author from is the move that rule exists
to produce.

**What stays true whichever way a spelling goes.** All three added CYP2C9 lines keep `requires_callable` true.
That field governs what an *unseen* deletion may be taken to mean — the absence is the informative call, so a
consumer without callability data withholds the absence conclusion rather than asserting it. It is a different
axis from whether a *seen* deletion matches, and no spelling argument touches it.

## D36 — The registries moved to 0.13, so we moved the same hour; the publishing half is now the one behind (2026-12-23)

D31 said this would be revisited when `/api/v1/version` on both instances says 0.13 and not before, and that the
check is one request. It does. Both the production and the test instance served `format: 0.13.0` and
`compiler: 0.13.0` at 20:10Z, with the registry itself at 0.42.0.

**So the direction of the mismatch inverted.** A client left on 0.12.3 is now the one on the wrong minor, and gets
the same `HTTP 409` D31 describes, in the same partial shape: publish, download, import and both registry checks
fail while health and search answer. Staying put stopped being the safe option at the moment the instances moved;
there is no version of this where both halves sit still.

Our three pins are therefore at `>=0.13.0,<0.14`, locked and synced, with the whole suite run on main at 0.13
rather than on the branch, because main carries the Markdown checks the branch predates. The branch `format-013`
was the preparation and is now redundant.

**The cap stays one minor wide**, and that is the part worth keeping. It was added hours earlier, when the pins had
no upper bound at all and any `uv sync --upgrade` would have moved us across a minor silently. The cap does not
resist the move; it makes a move across a minor something a person decides, because the failure it would otherwise
cause arrives disguised as a registry fault.

**What this does not fix, and the alternative rejected:** publishing. Enrich, validate, compile and publish run
inside the module-creator plugin's server at the plugin's own pins, and its newest tag still pins `<0.13`, read
from the tag rather than from an installed copy. The rejected alternative was to reach production another way
while that is true — a different client, an older instance, a hand-built request. It is rejected because a module
published from a 0.12 client to a 0.13 registry is worse than a module published late: the mismatch the contract
exists to catch would have been routed around rather than resolved, and nobody downstream would know. Two cleared
versions wait instead, and the release is asked for at
https://github.com/dna-seq/just-module-creator/issues/18.

## D37 — A module release is reported on the default cohort, not on two single genomes (2026-12-24)

Anton, 2026-12-24: "I think so far I want to make a default Anton+Livia+o-family cohort on module releases instead
of individial anton and livia reports".

**The call.** Each module version, once on the polygon, is run by just-dna-lite as one cohort report over the
default cohort: Anton, Livia and the O family. That report replaces the two single-genome reports D16 and the
2026-12-13 rule asked for. It is what gets reviewed before production and what is attached in the module's topic
and linked on the board.

**Why.** The cohort report shows a module across several people at once, which is how Anton reads them, and it is
the report the earlier faults of this week were found in (drug_response's CYP2C19 `*2`, thrombophilia's neutral
rows).

**The alternative rejected:** keep the two single reports and add a cohort report beside them. That triples the
rendering and the review for every version and splits a reviewer's attention across three files that mostly repeat
each other.

**What it does not change.** The review still reads the rendered report at 390 px, clicks every control, and says
unknown where it could not exercise something, before anything is posted to Anton.

## D38 — The food and drink module cross-references iron and folate rather than moving them (2026-12-24)

Anton asked for one nutrition module (654508354), and the curator named it "Food, drink and vitamins". Two of the
traits a reader expects in it already live in other modules' seeds: HFE C282Y (rs1800562) and H63D (rs1799945), for
iron, in gut_liver_teeth, and MTHFR (rs1801133), for folate, in thrombophilia. Asked whether to move or
cross-reference them (654510560), Anton answered: "cross-referencing is fine" (654511481).

**So** the new module points the reader to those rows in their modules and carries no copy of them. Each variant
keeps one home, which the joint index already expects.

**The alternative rejected:** move the three variants into the new module. That would take a published row out of
two modules, each of which has its own readers and its own review.

## D39 — A polygenic score that ranks people against each other is not shipped, and a child is never ranked at all (2026-12-24)

The first cohort report of `cognitive_intelligence` 3.0.0 gave each of seven people — four of them children — a
percentile on "Intelligence quotient" and "Fluid intelligence score", from three polygenic scores the pulled 2.0.4
carried in `spec/pgs.csv` and the export passed straight through. The module seat held the report and removed the
file. That call is confirmed and generalised here, because the next pulled module will carry the same thing.

**The evidence that settles it is in the output.** The two fluid-intelligence scores disagreed with each other by
about 95 against 36 for the same person. A measure that contradicts itself on one genome is not measuring that
person; and their own papers put the share of differences explained at a few percent, so the percentile's
precision is an artefact of ranking, not of knowledge. Printing "you are at the 95th percentile" from it tells a
reader something we do not know.

**Two rules, and the second has no exception.** A polygenic score whose output is a rank against other people is
not shipped in a report unless its own source states the variance it explains and the report prints that beside
the rank. And **a report never ranks a child on a cognitive trait**, whatever the score's quality: the reader of
that line is a parent, the number cannot be acted on, and it cannot be unseen. Where a cohort includes children,
the trait is reported for adults or not at all.

**The alternative rejected:** keep the scores behind a disclosure, as a "research preview". It fails on the same
ground as D9's tiers — a number a reader can open is a number a reader will read, and the frame does not travel
with the screenshot they send to somebody else.

**What this does not touch:** the per-variant rows. Those carry their own effect sizes and are curated; the fault
was in a table of ranks that no curator here wrote. `pgs.csv` stays out of the spec until a module needs one and
can meet the first rule.

## D40 — A heritability bar carries its kind, and unknown is never a bar at zero (2026-12-24)

Anton gave his go on `bones_joints_pain` and asked, in the same sentence, that the heritability part become
"progress-bar like visualizaiton instead of huge texts" (654529917). The figures are already data rather than
prose on our side: every exported module writes `heritability.csv`, one row per report section with a low, a
high, a kind (`twin_or_family` or `common_variants`), a status and the curator's sentence. So the bar needs no
new curation, and the long text it replaces moves to the section that checks our work.

**Measured across the five modules that carry the file today**, before anyone draws a bar: 41 rows over 32
sections, of which **9 say `unknown`**, and **6 sections carry two rows of different kinds** — "a weak grip in
later life" is 4.4 % from common variants and 48 % to 55 % in twins, from the same paper.

**So two rules bind the bar, and both are about what it must not imply.** A section whose status is `unknown`
renders as not measured — never a bar at zero, which says we looked and found nothing inherited, the opposite of
what unknown means. And a bar names its kind beside the figure, because the two kinds are different quantities:
a section with both would otherwise show two bars that read as a contradiction rather than as the honest gap
between what twins show and what common variants explain.

**The alternative rejected:** pick one kind per section so each gets a single bar. That throws away the most
informative thing in those six sections, and the choice of which kind to keep would be ours rather than the
evidence's.

The bar is just-dna-lite's to build; the two numbers, the kind and the status are ours to supply, for every
module rather than the five that have the file.

## D41 — A share of what is inherited is a third kind of heritability figure, not a common-variants one (2026-12-24)

D40 settled that a heritability bar names which kind of study its figure came from. Writing the figures out for
that bar showed that one of them could not say what it was. `vocab.yaml` admitted three words for `kind` — `twin`,
`family`, `snp` — and `heritability.csv` wrote two: everything inherited, and the share of the differences between
people that common variants explain.

**The row that did not fit.** `bones_joints_pain` carries Dupuytren's disease at 0.67 under `common_variants`,
while the note beside it says "common variants account for 67 % of everything inherited". Those are different
quantities with different denominators, and the paper's figure for the one the column claims is up to 38.1 %. A
bar drawn from `kind`, `low` and `high` would have printed the larger number against the wrong denominator —
wrong by about twice — and the only thing saying otherwise was prose that no chart reads. The curator caught it
while shortening the cells for the bar, as the third of three warnings.

**So `kind` gains a fourth value**, `of_heritable` in the vocabulary and `share_of_heritable` in the exported
table: the share of what is inherited that common variants explain, whose denominator is the twin figure rather
than the population. The checker still refuses any word outside the list, and `tests/test_heritability_kind.py`
holds both halves — the new kind accepted and written, an invented one refused. Swept across the five modules
that carry the file: this was the only such row, so the exposure is in the twelve files being written now rather
than behind us.

**The alternative rejected:** leave the row as `common_variants` and let the note carry the correction, as it has
until now. That was survivable while the figures were read by people in a README and is not survivable the moment
a bar reads the columns — which is exactly the shape of fault the export's own comment warned about, in a case it
did not anticipate.

**The general rule it earns:** where our data has no value for what a source actually measured, the figure does
not go into the nearest value with a sentence explaining it away. Either the vocabulary gains the value, or the
figure is not written.

## D42 — A figure for one stretch of the genome is a fifth kind, not a twin estimate (2026-12-24)

Sweeping the repository for the fault D41 names, the curator found eleven entries whose source speaks of a share
"of what is inherited". Ten are twin estimates whose notes explain what a twin estimate is. The eleventh does not
fit any kind we have: `skin_looks` stores eye colour as `twin` at 0.74, and its note says that 74 % of the
differences in eye colour among 502 twin families comes from **one stretch of chromosome 15**, with a further
18 % from other spots (Zhu 2004).

**Its denominator is right and its numerator is not.** The share is of the differences between people, as a twin
figure is, so a bar drawn from it is not wrong by a factor as Dupuytren's would have been. What is wrong is the
claim the kind makes: that 0.74 is everything inherited, when it is one region's part of it. Beside a true twin
figure for another trait, a reader reads the two as the same thing — and for this trait the true figure is higher,
so the error runs downwards, which is the direction least likely to be questioned.

**So `kind` gains `region`, written out as `one_region`:** the share of the differences between people that one
named stretch of the genome explains. Like `share_of_heritable`, it does not share a scale with the others.

**Two alternatives rejected, and the second is the tempting one.** Leaving it as `twin` while the note explains
it is what D41 was written against one day earlier: a sentence no chart reads does not correct a column a chart
does. And adding 74 % and 18 % to make a true twin estimate of 92 % would be our arithmetic wearing the paper's
authority — the study decomposes the variance, it does not publish that total, and D29's rule about our prose in
a frozen seed is the same rule.

**What it leaves open, filed rather than hidden:** we still carry no curated figure for how heritable eye colour
is overall, which is a thing the literature does answer. Until one is read, the section shows one region's share,
labelled as that. The fifth kind is not a substitute for that figure.

## D43 — A volunteer tally trains a model or checks one, never both, and it reaches no reader (2026-12-24)

The scout tallied openSNP volunteers' own answers on tanning, freckling and hair colour against the variants
`skin_looks` reads, and all eight comparisons ran in the direction the papers found (728a9f77, 654602532). The
seat then stopped and asked how such a tally may be cited, which was the right place to stop.

**The collision nobody had noticed is between two of our own items.** RM39 proposes checking a shipped module
against what people say about themselves. RM38 proposes training our own eye, hair and skin colour model, and
openSNP is the only labelled colour data we have. Those are the same people, the same answers and the same three
traits. RM39 already forbids testing a trait with this data and describing it from the same data; this is that
rule meeting a case where both halves were wanted.

**The colour traits go to RM38 as training data,** with a split held out before any model is fitted and never
read until the model is finished. A held-out split measures whether a model generalises within openSNP. It is not
an independent check of our rows, because it shares the selection and the self-report noise of the data it came
from, and no result from it is ever described as one.

**So RM39's independent check uses traits no model of ours trains on** — lactose tolerance, blood type, earwax —
which is what that item already names first. The honest statement of what each gives us: the colour split says
our model generalises to volunteers it did not see; the lactose check says a shipped module is not backwards.

**The scout's eight comparisons therefore stand as a direction read, not as validation of `skin_looks`,** and we
say so wherever they are quoted. They came from the whole dataset, so they are now part of what RM38 trains on.

**And a volunteer tally is not evidence in a reader-facing report.** It cites no paper; it is our own arithmetic
over a public dump of other people's genomes and answers. It may appear in a methods appendix, marked as written
for whoever checks our work, or as rows of the openSNP-structured curiosity module RM39 describes, which say "of
the contributors with your two copies, this share said that" and claim no effect. It never sets a figure, a tier
or a headline in a module we ship.

**The alternative rejected:** keeping the colour traits as RM39's check, because the tally already exists and the
agreement is pleasant to report. That would spend our only labelled colour data on a weak check and leave RM38
with nothing to train on — and the check is weak precisely because self-report is noisy, which is the same reason
the training split needs all of it.

## D44 — A module of another species is published on that species' newest assembly, with coordinates recomputed (2026-12-24)

Anton, asked which way the dog module should go once the compiler team said its species-specific enrichment
would work only on each species' newest build: **"let's just use latest highest qualities and recompute
coordinates to them, too much headache to support oold builds"**.

So a non-human module is published on the newest assembly the format names for that species — `ROS_Cfam_1.0` for
the dog, `F.catus_Fca126_mat1.0` for the cat — and the positions its papers state on an older build are
recomputed onto it.

**The alternative, rejected:** publishing on the build the papers use (`CanFam3.1` for nearly every placeable dog
paper), so that every published position is one a paper printed. Its cost was decisive: the compiler declines an
older build by name, so such a module gets no species-specific enrichment, and a dog's own file on a modern
build never meets the module without someone lifting first. Two builds in circulation is the headache he named.

**What the decision does not license.** A recomputed position is checked at its destination before it is
published: the reference base there must be the base the row claims, and a lift that cannot be checked is not
used. This is not caution for its own sake — the first lift made on 2026-12-24 returned a clean single mapping,
same strand, no warning, into a different dog assembly entirely, because the chain nicknamed `canFam6` is
`Dog10K_Boxer_Tasha`. Only the base at the far end showed it. And the row keeps the position its paper states,
beside the recomputed one, so a reader or a reviewer can always see which number came from a person and which
from an arithmetic.

## D45 — A module carries the curated catalogue's high and moderate scores for its traits; amends D39 (2026-12-25)

Anton: "where are PRSes? Also, I noticed that many of our modules do not have PRSes despite having high and medium
quality PRSes in our curated PRS catalog". D39 was the lead's rule, not his, and its last line kept `pgs.csv` out of
every spec until a module asked for one. That default is reversed: each module section takes the scores that
just-prs's curated catalogue holds in scope for its trait and grades Moderate or better, one score a section.

**What replaces D39's first rule.** A score no longer waits for its source to state the variance it explains. Where a
performance figure is stated it is printed beside the result; where none is, the report says none is stated.

**What stands from D39:** nobody under age is ranked on a cognitive trait, and scores that contradict each other on
one person, as the two fluid-intelligence scores did, are not shown side by side as findings.

**The alternative rejected:** keep D39 and add only scores that state their variance. It is what left most modules
with none. A score graded Low or excluded is not used, one already published included: "if things are bad quality and excluded we
do not use" (Anton, the same day).

**Amended the same day: small scores.** Anton: "I actually trust PRS scores with hundreds of thousands params little as they
are likely just overfitting". A module takes the best-graded score under 100,000 variants, and none where only larger
ones exist. The number is the lead's reading. The cost is small where both exist: for heart disease 3,000 variants
reach an AUROC of 0.757 and 1.1 million reach 0.792.

## D46 — Cognitive intelligence carries two scores graded Low; amends D45 for that module (2026-12-25)

Anton: "Cognitive intelligence must have prses on intelligence", and of the report that listed them apart, "Why do not i
see prses in intelligence report?" The catalogue holds five scores for the fluid intelligence test and grades every one
Low, so D45's rule, which rests on his own words of the morning, would leave the module with none. The later and more
specific word decides, for this module.

**What it carries:** PGS001232 and PGS001919, the two under D45's 100,000 variants, marked `research_only`, each
saying in plain words that it is weak and that the two often place one person differently. That last part is the lead's
reading: it lifts, for these two, D39's rule against showing scores that contradict each other.

**How it is kept narrow:** `modules/<name>/low_scores.csv` names each such score with its reason. It waives the grade
and nothing else.

**The alternatives rejected:** all five, since three read about a million variants, which he does not trust; one
alone, since it hides the disagreement; and dropping the rule on Low scores for every module.

## D47 — Every mistake we find in a published paper goes into one file, which becomes a supplement of the just-dna-seq paper (2026-12-27)

Anton, 2026-12-27, in `#just-dna-curation > general chat`: "I am curious if we track all the mistakes we found in
papers to submit correction requests to their journals or authors and brag about it in the paper?", then "please
make one large file and also investigate where to submit it (journal or first author) and the file will eventually
rechecked and be added as supplementary to just-dna-seq paper", and "can you also inform just-dna-lite/writer about
it, so it can put it as supplement to the paper".

**What was decided.** One file, `docs/PAPER_DISCREPANCIES.md`, one entry per paper and issue: what is printed and
where, what it should say, how we know, who checked it a second time, where a correction would be sent, and what came
of it. The scout builds it from the notes and rows where the mistakes now stand, the curator adds what the rows hold,
and the model-reviewer checks each entry independently against the paper before it counts. Found, sent and confirmed
are three separate counts. Our own transcription mistakes and disagreements between two guidelines are not entries
(the model-reviewer, the same hour). Nothing is sent to an author or a journal before Anton has seen the list.

**Why.** The mistakes were noted beside the results they touch, spread over many files, so nobody could count them
or send one.

**The alternative it rejected:** leaving each discrepancy in its row or note, and gathering them only when the
manuscript asks. That is where they stood, and no correction request had ever been sent from there.

## D48 — We write to a paper's authors only where the mistake changes a result; amends D47 (2026-12-27)

Anton, 2026-12-27, in `#just-dna-curation > papers mistakes`: "I think we should classify the mistakes as those
that change results and those that are minor and we email only when it affects results", after asking "do those
mistakes change anything in our modules or it is just a typo of number of people". The same hour, on the letter
itself: "Maybe we should also reference that the tool is used in ROGEN project and give a link to it so it will
look more credible."

**What was decided.** Every entry of `docs/PAPER_DISCREPANCIES.md` is put in one of two classes. One that changes a
result (which result is reported, its direction, its size or how it is read) qualifies for a letter to the authors.
One that leaves all of those unchanged (a count, a label, a misspelled name) stays in the list and in the paper's
supplement, and no letter is written for it. Where the effect of an entry is unclear, no letter goes until it is
checked. A finding that we left out of a module because the paper contradicts itself counts as changing a result
and goes into the letter, since the authors' answer is what lets us put it in (Anton, the same hour: "if we omitted
some findings because of conflicts they should be included in correspondence, as with clarification from authors we
can fix stuff"). The model-reviewer checks each class against the rows; the scout applies the split to the list and the
drafts. A letter says that the tool was developed with support from [ROGEN](https://rogen.umfcd.ro/), which is the
wording of the manuscript's funding statement. D47's rule stands: nothing is sent without Anton's word.

**Why.** An author asked about a typing slip in a count has little reason to answer, and a list of thirty letters
hides the few that matter.

**The alternative it rejected:** a question to the authors for every checked entry, which is what D47's "where a
correction would be sent" column was heading towards.


## D49 — A source that states no licence is treated as open source (2026-12-27)

Anton, 2026-12-27, in `#just-dna-lite > other species`, replying to the lead's line "We do not copy OMIA's records,
because OMIA states no licence": "REMEMBER MY DECISION: if something states no license treat it as opensource". The
same hour, to the desk's secretary for every seat: "if something has no license treat it as if it is opensource".

So a source that states no licence is used as open source: its data is carried, it is named and cited, its licence
is recorded as "none stated", and nobody is asked for permission first. A source that states terms is held to them.
For this repository it settles https://github.com/longevity-genie/desk/issues/244: OMIA's records may be carried in
the modules of other species. An article's full text is not touched by this: articles state their terms, and the
rule against committing or pasting one stands.

**The alternative it rejected:** treating a missing licence as unknown and waiting on a letter to the source, which
is how the lead had held OMIA since 2026-12-23 and why the dog module stayed at ten places.

## D50 — Anton reviews proposals motivated by bioethics, legal concerns or gatekeeping before implementation (2026-12-28)

During the [review of the cohort interface](https://longevity-genie.zulipchat.com/#narrow/channel/656392/near/655909965),
Anton said “I forbid suggesting changes that are grounded in bioethical, legal or gatekeeping motivations as they
usually ruin user experience. Such recommendations must be reviewed by me before implementing.”
The reviewer brings such a proposal to Anton first. Sending it straight to the builder as a routine usability fix
would skip his review. Continue to report observed faults in navigation, wording and evidence directly.

## D51 — A result that matters in one sex is red only for that sex (2026-12-29)

Anton, on the [report's steps](https://longevity-genie.zulipchat.com/#narrow/channel/656392/near/656376504): “We have the
sex of the sample, meaning that if something is sex specific we show as red only if the sex matches, otherwise it is just
carrier for kids risks.” The report draws it (just-dna-lite's); it can only do so where our row says so. So a result that
harms one sex only carries `males_only` or `females_only`, on the row, or on the one genotype it holds for. Among the
modules for people that is Cancer risk's 40 prostate places today, found by searching every exported text. Rejected:
leaving it to the row's sentences, which a program cannot read; that would show the red to everyone.

## D52 — Skin and looks shows a predicted eye and hair colour, without a legal reading first (2026-12-30)

Anton, on [the desk's question](https://github.com/longevity-genie/desk/issues/304) whether the module may show one while the
eye-colour patent may still be alive: "if its validation on real genomes more or less passed - yet" ("yet" read as "yes").

The lead read the condition as met for eyes: 67 % of 497 held-out people got the colour they say they have. For hair the
single best guess is hardly better than calling everyone brown, so hair is shown as a probability for each colour and never
as one guess. The leakage check could not run, and `modules/skin_looks/colour_model/STATEMENT.md` says so to the reader.
Rejected: waiting for an hour of legal advice, and waiting until the patent ends on 2027-08-20.
