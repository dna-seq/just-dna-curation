# Agent Guidelines — just-dna-curation

The curation of many just-dna annotation modules from their evidence: one folder per module, curated rows citing notes on articles in one shared corpus; not the module tooling, the compiler or the registry.

`AGENTS.md` is a symlink to this file. If the two ever differ, that is a bug —
`ln -sf CLAUDE.md AGENTS.md`.

---

## Read these first, in this order

Obligatory. Read them yourself. **Do not delegate a document you are about to judge a design
against**: a subagent returns a summary, and a summary of a rule drops the qualifier the decision
turned on. Delegation is for finding things, never for deciding them.

1. **docs/ROADMAP.md** — open work only, in order.
2. **docs/CHANGELOG.md** — what actually landed, newest first.
3. **docs/DECISIONS.md** — the calls settled with the maintainer, each with the alternative it
   rejected.

A charter, when the repository keeps one (a format or a schema, whose invariants outrank any plan),
goes first in this list and wins any conflict with a plan. A per-area reference goes last, read
when the task touches its area.

Everything below is self-contained: no rule here requires following a link to know what you must
not do. Links carry positive detail only.

**The `.claude/` layer is part of this repository's contract.** Its skills, agents, commands and
hooks are named here, each with a line saying what it is for, or they are found by accident. Where
a skill is the canonical copy of a procedure, this file says so in one line and does not restate it.
None existed when this file was written.

Sessions that take a standing role (a seat) all load this file; each seat's own priming lives under
`docs/seats/`, and the seats kit runs them.

---

## 1. When rules conflict: ask, never infer

When two rules conflict (this file against a sibling repository's, against the person's global
preferences, a rule against what the code does), stop and ask. Do not pick the one that looks
better, do not synthesise a compromise, do not silently follow the more specific file. A conflict
between two live rules is almost always a real difference in what the repositories are, and
inferring which applies here is the guess that produces a rule nobody agreed to.

1. **Survey first, ask second.** Read both rules whole and find out why each side holds its
   version. A question that does not carry the reason cannot be answered.
2. **One question per conflict, batched**, never dripped. Each gets two to four concrete options.
3. **Each option states its cost**: what breaks, what it forces elsewhere, which rule it
   contradicts.
4. **Recommend one, and say so.**
5. **Record the answer where it will be read again**: the rule into its section below, the reason
   into §8 in the maintainer's own words, the call into `docs/DECISIONS.md` with the alternative it
   rejected. An answer not written down gets asked again.

A conflict with the charter is not a question: the charter wins.

**Adopting this file is such a moment.** It was laid by the seats kit's `bin/init.py`, and the
sections marked "Not yet written" have more than one right answer. The questions to ask before the
first change: the build, run and test commands; the layout beyond `docs/`; the dependency tier the
code may carry; whether consumers report to this repository (then it keeps a consumer inbox,
which the kit's triage role runs) and which repositories it consumes; whether a `git pull` into it
can break a user's install (then a STOP banner goes at the very top of this file, with the
sentence to hand the person); the sibling repositories, read-only unless the task targets them.

---

## 2. Non-negotiables

Read the whole list before the first edit. The reason follows each rule, because a rule without its
reason gets argued away at 2 a.m.

- **Never claim a test would have caught a bug without running it against the buggy code** and
  watching it fail. A new test is checked by breaking the code it guards.
- **Never silently fall back when the primary input is missing.** Refuse, or say loudly what was
  substituted: the person cannot see that the source differs.
- **Never fill a value from the same source that checks it.** The check then compares a source with
  itself and agrees perfectly, and the value moves from honestly unverified to apparently verified.
  A lookup reports, the person decides, the check checks; a refusal a tool prints is kept verbatim.
- **Never collapse unknown into yes or no.** A check that could not run is not a check that passed;
  a timeout is not a negative answer. Unknown is said as unknown.
- **Never read a reproducible result as a correct one.** A digest match, a strict mode, a
  reproducible build say the bytes came out the same, not that they mean what was intended.
- **Never commit a placeholder path or a made-up example value.** It proves nothing and outlives
  the session that invented it.
- **Never commit large data.** Anything over about 5 MB that must travel goes through Git LFS; a
  large blob in history is very hard to remove afterwards.
- **Never track `.leak_words` or `.leak_allow`.** They name everything the leak gate protects
  (copy `.leak_words.template` to `.leak_words` and fill it; the kit's `bin/leak-gate.sh install`
  turns the gate on). Never commit with `--no-verify`.
- **Git: commit as you go**, one coherent block per commit: a behaviour with its test, doc and
  changelog line. No conventional-commit prefixes. Stage explicit paths, never `git add -A` or
  `git add .`: they sweep in secrets, editor swap files and junk. Local branches are free to create
  and switch. No push, tags, releases, branch deletion or history rewriting: those are the
  maintainer's, unless a seat's priming grants one in writing, by name. Never `git stash drop` or
  `git stash clear`, even on request.

---

## 3. Layout

```
modules/QUEUE.md                 the order modules are curated in, and which curator holds which
modules/<name>/spec/             the module's spec directory (module_spec.yaml and its tables), the module seat's
modules/<name>/seed/             its variants.csv and studies.csv before any row, frozen: what the export writes from
modules/<name>/REQUIREMENTS.md   what the module reports and what counts as evidence for it, the person's
modules/<name>/rows/             a curated row per variant or locus, the curator's (format: docs/FORMATS.md)
modules/<name>/panel_additions/  definitions a pulled star-allele panel never carried, appended by the export, with SOURCES.md
modules/<name>/PROGRESS.md       the curator's order of work for that module
modules/<name>/phenotypes.yaml    how people's own answers are classed for `curate check phenotypes`, where a module has it
corpus/<key>.md                  one note per article (pmid-<PMID>, doi-<DOI>), shared by every module
index/                           the joint index of every module's variants and cited articles, generated (`curate index`);
                                 prs_grades.csv, just-prs's grade of every polygenic score (`scripts/prs_index.py`)
scout/                           SEARCHES.md (the searches, by module) and queue.md (papers waiting for a row)
scout/condition_facts/           how common each condition is and at what age: one line per sourced figure, CSV and Parquet
src/just_dna_curation/           the `curate` command
tests/                           pytest
docs/                            all markdown except this file and README.md; docs/seats/ the seats' briefs and notes
```

**Nothing outside `modules/<name>/` is specific to one module.** A rule that holds for one module goes in its
`REQUIREMENTS.md`, never in a seat's brief or in this file. Adding a module is `docs/ADDING_A_MODULE.md`.

**The article cache is outside git**, at `$CURATION_CACHE/<key>.txt`, the variable set on the machine and never
written as a path here. **Never commit an article's full text or PDF**, nor paste one into a message or an
issue: the repository is public and the articles are not ours. Notes keep citations, verbatim quotes and
verdicts only.

---

## 4. Build, run, test

- `uv sync`: the environment (Python 3.13, uv; never `uv pip install`). It carries `just-dna-compiler`,
  `just-dna-enricher` and `just-dna-format` at the version `pyproject.toml` pins, the 0.15 series as this line is written.
  **No message, document or changelog line names that version from memory**: `export.format_version()` reads what
  is installed, and anything a person sees says that. A literal 0.11 outlived the pin by a week and misled a seat
  that was chasing a toolchain question.
- The module-creator plugin (`dna-seq/just-module-creator`, marketplace `just-dna`) is enabled for every clone by
  `.claude/settings.json`, pinned at a tag; the lead moves the pin.
- `uv run pytest`: the tests.
- `uv run curate new-module NAME --title T [--build ASSEMBLY]`: a new module folder from scratch. `--build` is the
  assembly its positions are read on, written into the spec as given; it defaults to `GRCh38` because most modules
  here are human, and a module of another species carries its own (`CanFam3.1`, `Felis_catus_9.0`). **A wrong
  build is a silent mislabel, not an error**: the first dog module was scaffolded before this option existed and
  said `GRCh38` while every row of it was a dog's. Where the installed just-dna-format names a set of assemblies,
  a build it does not name is refused; where it names none, the build is written as given and is unknown here
  rather than decided here. **The species follows the build, where the library states both.** Where the installed
  just-dna-format gives that assembly's taxon and its spec declares a `species` field, a non-human build writes
  `species: <taxon>` too; the binomial is not written, because the library states a taxon and no name. Where
  either is missing, nothing is written, and the asking is not optional: the spec forbids a key it does not
  declare, so on the pinned 0.13.x a `species:` line refuses the whole spec and takes every check and export of
  that module with it (measured 2026-12-24).
- `uv run curate pull NAMESPACE/NAME [--version V] [--registry URL]`: a published module brought in as its
  editable spec (the test registry by default), its seed frozen at once.
- `uv run curate seed MODULE`: the module's `spec/variants.csv` and `studies.csv` (and a star-allele panel's
  `diplotypes.csv`, `haplotypes.csv`, `allele_function.csv`, and `pharm_variants.csv` where the spec has one) frozen into `seed/`, once (exit 1 when it exists); the
  input `curate export` writes from, never edited. With `--add`, a seed that exists grows instead: every spec table
  it lacks is copied in, every table it holds is left untouched (a module that gains a kind of table it did not have,
  as statin_response gains a gene keyed on an allele pair).
- `uv run curate index [--check]`: the joint index, `index/variants.csv` and `index/studies.csv`, from every module's
  seed and rows and the corpus, and `index/conditions.csv`, one line per module and trait: how many rows it has, how
  many state odds, how many of those say per copy, and its largest odds. A chart of conditions draws from the last;
  a trait whose rows state no odds is listed with a zero and never left out, and the rows of a module of one
  condition, which name no trait, stand on a line whose trait is empty. **`index/condition_facts.csv` counts, per condition, what we hold**: one line per condition of the scout's knowledge base
  (`scout/condition_facts/`, one line per figure with its source and population, also as Parquet), with our odds counts
  summed over the traits its `condition_traits.csv` gives the condition, and how many sourced figures the knowledge base
  holds for it. It is a summary and never a second copy of the figures: a program that draws ages or frequencies reads
  the knowledge base. A condition no module has rows for is listed with zeros. A name one of those files has and the file
  it points into lacks, or a trait no row has, stops the index with an error: a condition silently missing from
  a chart reads as one nobody studied. `--check` exits 1 when the committed
  copy is stale.
- `uv run curate export MODULE [--out DIR]`: the rows and the seed written as `variants.csv` and `studies.csv`
  (default the module's `spec/`), and a panel module's diplotype rows as `diplotypes.csv` with its other two tables carried,
  and pharm-variant rows (a result read at one place of a gene, per medicine: DPYD) as `pharm_variants.csv`, every line parsed by the installed just-dna-format (exit 1 refused, nothing written); and
  `modules/<name>/quote_sources.csv`, the cached file each exported quote was located in, and
  `modules/<name>/heritability.csv`, each report section's heritability as figures rather than as the README's sentences.
  It refuses a place whose headline gives a figure per copy while no study line of it says per copy in `effect_unit`: the
  compiled weights take the unit from the study line, and a row that counts the other allele than its study carries none over.
- `uv run curate check rows [MODULE ...]`: each row against `docs/FORMATS.md`, its module's `vocab.yaml`, the
  closed vocabularies just-dna-format itself declares (read from the library, never copied: `sample_unit: people`
  once passed this check on 496 rows and refused every line at export) and the
  corpus (exit 0 pass, 1 failure, 2 input missing, 4 not all checked). It also reads the README's heritability
  table against `vocab.yaml` — every section a row, every figure the vocabulary's, a section with no figure saying
  so — and **reads rather than regenerates**: a generator deletes whatever it cannot reproduce, and one nearly
  dropped a limitation from a production README while leaving the table looking right.
  **At a mirror-letter spot** (A/T or C/G, flagged `strand_unconfirmed`) two of the same letter may be two copies of the
  studied version or none: such a genotype is neutral and its headline says "cannot be matched", or the row fails. One of
  each is one copy on either strand and keeps its direction.
  **A row on the X chromosome says what two of one letter means for a person with one X** (most men): a text that says "two copies" there without
  it fails, and so does a headline that counts two. A row whose rs number `spec/resolution.csv` does not place yet is unverified.
  **A headline agrees with its result**: "Lower odds" on a result marked risk fails, and so does a multiple in the headline
  of a row whose `effect_size` is empty. A neutral result is left alone.
- **A module of another species publishes on its species' newest assembly, with coordinates recomputed** (D44).
  Its `spec/module_spec.yaml` names the assembly it publishes on; its `vocab.yaml` names the one its rows are
  written on, as `rows_genome_build`, where the two differ. The export then carries every exported position
  across and **checks the reference base where it lands**: a position whose base does not read as the row's is
  refused, and so is one that cannot be checked at all (no assemblies folder, no chain, a site that maps twice).
  Where the newest assembly itself carries the change, or runs the other way there, the change and ten letters either
  side are compared whole and the letters rewritten in every cell that names one; a reader's sentence naming a letter
  that is different there refuses the export.
  **Where the newest assembly reads another letter on the very letter a deletion or insertion is written from, and
  nothing else differs, only the reference moves** (the cat's FGF5 deletion `TA>T` comes out with reference `GA`
  and alternatives `T` and `TA`): the letters an animal carries there are the same on both assemblies, so no
  genotype is respelled and each keeps its text. Renaming the older reference to the newer one gave an ordinary
  cat's text to a cat with two copies of the neighbouring change, caught on six real cats before any release.
  Any other difference in the stretch still refuses the row.
  `check alleles` and `check indels` read the same line, so a row is held against the assembly it stands on and
  never against the one the spec publishes on.
  The rows do not move — they keep the position their paper states, which is what a reviewer follows back to a
  table — so a reader can always see which number a person read and which an arithmetic produced. The check is
  the point rather than the carrying: a lift returns a clean single mapping with no warning into the wrong
  assembly, which is how an evening was nearly lost to `canFam6` being `Dog10K_Boxer_Tasha`.
- `uv run curate check indels [MODULE ...]`: each indel row against its own build's reference in canonical
  spelling (RM51). A deletion inside a repeat can be written at several positions and every spelling is right
  about the biology, but callers write the leftmost, **so a row written anywhere else matches no file ever
  produced and fails by finding nothing** — which reads exactly like someone who does not carry it. It names the
  key a row should carry. A build not held on this machine is unknown, never a pass. It reads `$CURATION_ASSEMBLIES`
  as `check alleles` does, and a contig is looked for under every name its assembly report gives (`NC_000001.11`,
  `CM000663.2`, `chr1`), since one assembly ships under three naming conventions.
  **It also asks which way the change goes** (RM52): `AT>A` and `A>AT` read the same reference letter, so four reversed
  rows passed every check and reached production, giving the ordinary version the other one's result. A human row whose
  change is seen in under 1 % of European copies while its reverse is seen in more fails; one with neither is a
  warning. Where the 1000 Genomes holds neither way, gnomAD is asked for both. Rows named by rsid are read at their place in `spec/resolution.csv`, and a place listed both ways there
  fails. It needs `$CURATION_CACHE`, without which that half is unknown.
- `uv run curate check reader [MODULE ...]`: the fields just-dna-lite's report actually prints, read for a
  curator's words in a reader's place (RM49) — a citation phrase in a studies column, a method word in the words
  printed beside a figure, a unit saying "two copies" where the figure is per copy. **It reads the template's own
  list of printed fields, not whole rows**: the first shape of it flagged 751 things in one module because
  "meta-analysis" in the Analysis column is the honest answer to what analysis was done, and a check whose output
  must be skimmed teaches everyone to skim it. It prints what it does not read, since a check that implies more
  coverage than it has is the fault it exists to prevent. A rule resting on an unanswered question about the
  template is a warning rather than a failure. It also lists each word of a study cell that stands nowhere else in the
  repository, a warning a person reads: "irriowel syndrome" was a sweep's cut inside a word, in a well-formed cell.
- `uv run curate check claims [MODULE ...] [--csv FILE]`: each row against what its own sources say (`docs/FORMATS.md`, the checks). `check quotes`
  confirms that a quote stands in the article and never compares the row with it: rs2394251 ran turned round through fourteen versions with every
  quote found. A stated frequency that fits only the other letter and a headline against its own text fail (exit 1). A figure or letter its quote does
  not show, "per copy" beside a quote on allele frequencies, and a seed line of the same paper pointing the other way are warnings, a list a person reads.
  What a rule cannot read is unknown (exit 4), counted by reason. **Read what it flags before believing it**: its first run had ten failures in
  one module, all of them the check taking the wrong letter from a sentence that names two.
- `uv run curate check scores [MODULE ...]`: each polygenic score in a module's `spec/pgs.csv` against just-prs's own
  grades (RM53, D45). A score fails when just-prs excludes it, grades it Low or does not hold it, or when it reads
  100,000 variants or more, or when the test its grade comes from was of another trait (PGS005315, built for lean
  mass, was tested on heart failure). The grades are `index/prs_grades.csv`, written by `scripts/prs_index.py` in just-prs's
  environment, so the grade is theirs and never a copy of their formula; rerun it when their catalogue moves.
  One graded Low passes only where `modules/<name>/low_scores.csv` declares it on the person's word (D46).
- `uv run curate check quotes [--module M]`: each note's quotes found verbatim in `$CURATION_CACHE` (no text is
  unknown, exit 4).
- `uv run curate check alleles [MODULE ...] [--seed]`: each row's alleles (with `--seed`, each seed variant no row replaces too) against the variant's GRCh38 record and its 1000 Genomes
  European frequencies (Ensembl, kept under `$CURATION_CACHE/ensembl-curate/`, ours alone; `ensembl/` is another
  tool's folder, read where it already holds a record and never written to); a record not read is unknown (exit 4). A
  diplotype row carries no rsid, so its alleles are checked through the sites its panel's `haplotypes.csv` defines,
  and only for the haplotypes its rows actually name. **A letter Ensembl's record lacks is looked for in dbSNP too**, and passes there only when
  the line's reference base is the forward strand's: Ensembl lacked the letters that define CYP2C9 `*23` and `*38` while dbSNP
  listed both (2027-01-02), and the check had called them printed on the reverse strand, which was a guess. **A module whose spec names a non-human build takes another
  route entirely**, because Ensembl's human record says nothing about a dog's position: each position-keyed row is
  held against the sequence of its own assembly, read from the folder `$CURATION_ASSEMBLIES` names (one folder per
  build as NCBI publishes it, a `*_genomic.fna.gz` beside its `*_assembly_report.txt`; the variable is set on the
  machine and never written here). A build is matched by the name its own report states, never by its folder's
  name, and a chromosome is read under the accession that report gives it (`3` is `NC_006585.3`), since a position
  read under the wrong name lands on another chromosome without looking like an error. No folder configured, no
  such build, no such contig: unknown, said once per reason rather than per row, and never a pass.
- `uv run curate check panel` (part of `check rows`): a star-allele panel against its own files. An allele a pair names
  and no haplotype line defines fails — **unless no drug of `vocab.yaml`'s `release_drugs` uses its gene**, when it is a
  warning: the export leaves that gene out, so the gap holds up nothing until a drug of it is released, and a module may
  carry a panel it has not published yet (drug_response's NUDT15 and UGT1A1 blocked every export for a day, 2026-12-25).
  **A row may wait for its release, said aloud**: a drug named in `vocab.yaml`'s `waiting_drugs` has its rows checked and
  left out of the export, counted by drug; a drug in neither list still fails, so a mistyped name is not a waiting one.
- `uv run curate check phenotypes MODULE`: a module's rows against what people who published their genome say about
  themselves (RM39), openSNP's final dump read from the folder `$CURATION_OPENSNP` names (set on the machine, never
  written here). The module's `phenotypes.yaml` classes the answers, and is committed before any genotype is read
  (`docs/FORMATS.md`). **A finding, never a score**: it asks whether these people contradict the rows, and "too few people
  to tell" is one of its answers (exit 4), never a pass. No person and no figure of it reaches a module's text, and a
  trait a model of ours trains on is not checked with it (D43). It reads thousands of files: run it as a batch job.
- `uv run curate check seed [MODULE ...] [--csv FILE]`: each module's frozen `seed/` against the pull it came from,
  **naming every differing cell rather than counting them**, with what is known about each: declared as ours in
  `seed/DECLARED.csv` with its reason, or unknown. A module whose `seed/PULL.json` says nothing (one pulled before
  that record existed) is unknown too, never a pass, and nothing guesses its pull from git. Exit 4 while any cell is
  undeclared; a difference is evidence, not a failure. `docs/SEED_PROVENANCE.md` holds both files' shape. **A frozen
  seed holds the panel's words, and a cell of ours in it is declared or it is unknown**: CYP2C9's alleles went
  unplaced for three days over one such cell, and 3,705 of SLCO1B1's diplotype conclusions are our prose wearing the
  panel's authority (D29, RM33).
- `uv run curate fetch PMID ...`: an article's full text from Europe PMC, else PMC's copy at NCBI, else its abstract, into
  `$CURATION_CACHE` (exit 3: unreachable, retry; **exit 4: it arrived as the abstract alone**, cached, with whatever
  the paper says beyond its abstract unknown — a supplement, a coefficient table and a methods figure are all out of
  reach at exit 4, so a reading that needs one is not done). It once exited 0 for an abstract, and three agents in one
  morning read that as success. **An abstract never replaces a longer text already in the cache**, such as one that came
  by the browser: the line says that it stayed, and exits 0 where its sidecar records it as the full text. Every line also says what Europe PMC holds by way of supplementary files, and
  `--supplement` fetches a held archive into the cache beside the text, and where Europe PMC will not serve one,
  asks PMC's open-data store, which holds the files of an open-access article one by one (they land as
  `<key>.suppl-<name>`, the article's own pictures left out and counted), and after it
  the article's own publisher: Crossref gives the publisher's identifier for the article and its static host
  is asked for the files numbered under it, which lands them as `<key>.suppl-mmc<N>.<ext>`. **`not_in_europepmc` is
  not "the article has no supplement"**: Europe PMC serves an archive only for what it calls open access, and Walsh
  2014 carries `hasSuppl: N` while its publisher serves its supplementary files to anyone who asks — four of them,
  fetched this way 2026-12-24. **A file's name says which of the article's files it is and never which table it
  holds**, so the file itself is opened before a row cites it. Two routes are measured: Elsevier's, and Springer
  Nature's for DOIs beginning `10.1038`, whose file names cannot be built and are read off the article's own page,
  that one page and no other. Another publisher answers `no supplementary-file pattern is known`, which is unknown
  rather than none (RM47).

**Run the commands yourself** rather than telling the person to run them, except where a command
needs an interactive terminal: then hand over the exact line.

---

## 5. Code and tests

- **A result that can be unknown says so.** Yes, no and unknown are three answers; when "no" has
  kinds (a refusal, a timeout, a crash, a malformed input), the answer carries which.
- **Ordering is load-bearing** wherever bytes are hashed, compared or shipped: never emit in the
  order of a set or a map without a stable sort.
- **Aggregate a warning raised in a loop**: by reason, once, with a count.
- **Timestamps are stored as ISO-8601 UTC** and shown in local time.
- **A deprecation warning in code you touched is a blocker**: the API moved; fix it, and the rule
  here, so the pattern does not return.
- **Internals are free to change; the contract is not.** The public API, the shape of what is
  written or sent and the command line change only on purpose, and with a version.
- **Tests run the real code path on real data** and compute the expected values from the fixture
  at run time. Never mock the transformation under test. Assert relationships (set equality, sums,
  round trips) over existence or counts, and cover the edges: empty, null, a boundary, malformed
  input.

---

## 6. Docs and their lifecycle

- **All markdown goes in `docs/`**, except this file and `README.md`. Every file under `docs/` is
  named in UPPER_SNAKE; directories stay lowercase.
- **`docs/` is the ground truth.** This file repeats from it only what orients a reader, and every
  prohibition lives here in full: a "don't" behind a link does not get read.
- **`docs/ROADMAP.md` holds open work only.** Done items leave it; the changelog says what landed.
- **`docs/CHANGELOG.md`** records what landed, newest first, in the same commit as the change,
  including a change made here to follow a repository this one consumes.
- **Update the affected docs in the same commit as the change**, never after.
- **Something that belongs to a repository this one consumes but does not own** is reported to
  that repository's inbox (its issues, or its consumer inbox), restated in its terms, never filed
  into its roadmap, and its repository is never edited or committed to. Our side of it goes into our
  changelog.
- **Before a pull request**, show `git diff <upstream>/main --stat HEAD` and
  `git log <upstream>/main..HEAD --oneline` and wait for approval. Files of one installation (local
  settings, local configs) stay out.
- **Prose is plain and honest.** Never describe a capability the repository does not have.

---

## 7. Self-correction

When outdated knowledge of an API causes a real failure, fix the code and the rule here (and the
affected `docs/`), so the next session does not repeat it. When the maintainer corrects a
preference, it goes into §8 in their words, with the reason.

## 8. Learned

Append-only, one line each: the maintainer's preferences in their own words, and the facts of this
machine and this project that reading the code does not reveal.

- The person, 2026-11-29: "I am tired of making separate repos per each module curation, I want universal one as I
  plan to do dozens of modules." (D1)
- The four seeded modules' specs are `reverse_module` output of polygon 2.0.1; the published artifacts carried an
  enricher verification attestation that a reversed spec cannot keep, so their next compile needs `enrich` again.
- The person, 2026-11-29: "lead is run on server, it should also be availible via zulip" (D6).
- The person, 2026-11-29, correcting D6: "It must be at this ... server, I do not know why you invited some imaginary
  extra server": "server" in this repository means the cluster's login node where every seat runs.
- The person, 2026-11-29, on new modules: "If something can extend existing modules just run [the curator] to do it.
  Regarding new modules think about best composition as module with too little or too rare snps might confuse the
  user. Also think about curiousity based modules."
- The person, 2026-11-29: "a joint table of already reviewed variants and studies in all modules to avoid
  duplicates", "Each module should have its topic" (in `#just-dna-curation`), and "better not to go all modules
  curation in parallel as it may suck all the credits": one module curated at a time.
- The person, 2026-11-29, a step after each module version: "As soon as you finalize the model annotate Anton and
  livia genomes with it, apply reviewers at output report and ask reviser if we need to mention in the manuscript"
  (the reviser: just-dna-lite/reviser; the genomes: the two whose owners open-sourced them).
- The person, 2026-12-02: "please tell all agents to give issues not as names like #118 but as urls I can actually click on":
  every issue or pull request in a message, desk question or report he reads is its full URL, never a bare `#N`.
- The person, 2026-12-07, angry that seats asked for his go without highlighting it (relayed by the desk's secretary): an
  ask for his go, confirmation or decision opens with `:red_circle: **Your go needed:**`, the question in one sentence,
  the options and what happens without an answer; it is copied, one post per decision with a link to the first ask, to
  `#just-dna-curation > human decisions`, its first character ❓ open, ⛔ blocker, ✅ fixed or ↩️ withdrawn; the outcome is
  replied there, and the topic resolved once nothing is open. A desk question keeps such a copy too.
- The person, 2026-12-11 (relayed by the desk's secretary): "put the first checkbox or similar icon before the question so
  I will scan visually". A question in `#just-dna-curation > human decisions` is posted with `watchdog.py keep SEAT NAME
  '#just-dna-curation>human decisions' FILE` (one NAME per question), opening with ❓ or ⛔; once settled, the same post is
  edited by running `keep` again with that NAME, opening with ✅ or ↩️ and the outcome. The person, the same day: "Only
  short experiments must be separate forks or branches, things must eventually get reviewed and pushed to main."
- The person, 2026-12-13: "after you publish tell just-dna-lite writer agent (directly or via secreatary) to update paper":
  each publish of a module version is told to `just-dna-lite/writer`, with the version and what changed.
- The person, 2026-12-13: "it is better to release iteratively starting form when you already have value" (D13). Separate essential evidence checks from additions that can wait.
- The person, 2026-12-13, on publishing: "decide among you, just-dna-lite, just-module-creator who publishes I do not care,
  just must be one of us and it should inform just-dna-lite lead to run published module on anton and livia genome and
  give results and report back for the review to module reviewer" (D16: the module seat publishes; just-dna-lite/lead
  runs the published version on both genomes and reports to the model-reviewer).
- The person, 2026-12-13: "every module must be run on me and Livia and html report must be attached in the module topic and
  astra should review report as well": each version, once on the polygon, is run on both genomes by just-dna-lite/lead;
  the two HTML reports are attached in the module's own topic; the model-reviewer reviews them before any production ask.
- The person, 2026-12-13, reading coronary 2.3.8: "in short description we want some real signal while in a protective-risk
  scale we want to see something visual as your words are not very useful": headlines carry the real value (OR or beta per
  copy, the gene), never a word grade ("slightly", "moderately"); the risk-to-protection picture is a bar in just-dna-lite's report.
- The person, 2026-12-14: "come up with some icon/colors/bold formating on per module basis so I will see for each module
  what is the state, what is next, if there are reports for me and Livia to assess": the lead keeps one post per module in
  `#just-dna-curation > module status` (`watchdog.py keep lead board-<slot> '#just-dna-curation>module board' FILE`: the kit still files the posts under their first topic, and an edit by id reaches them where they now are; the posts made later, `board-p17` to `board-p26`, are kept at `module status`, and `keep` names the right topic when it refuses; status posts only, talk goes elsewhere; moved there from "module board" 2026-12-14), 🟢 his turn / 🟡 seats working /
  🔴 blocked, with links to both genomes' reports and the open ask, edited in place whenever a module's state moves.
  Its sources are `docs/seats/board/STATUS_<SLOT>.md`, one per kept post, the keep NAME `board-<slot>` with the slot lower-cased; posts run in
  QUEUE.md priority order, so a slot's name is its position, not its module (STATUS_SLEEP holds #1 coronary,
  STATUS_CORONARY #3 sleep; STATUS_P<n> priority n). Anton, the same day: "if module is only planned we should already see
  a bullet point of what needs to be done, priority level": every module in modules/QUEUE.md has a post, planned ones too.
- The person, 2026-12-14, on skin_looks 0.1.0's report: "the report is disgrace". No report is posted to him to assess until
  the model-reviewer has read its collapsed view and first expanded row as a non-specialist and passed it; every headline
  names the trait and a plain unit; conclusions in plain words; a module whose evidence does not fit a typical reader is a
  research preview and is not sent to him.
- The person, 2026-12-14, after seats asked him to download a supplement they had tried only with curl: "in ALL cases after
  failure to download programmatically or through MCP-s a headless browser attempt must be carried out and only if it also
  failed, then you can ask humans". An article or supplement is fetched by `curate fetch` or a script, then the literature
  MCP tools, then a headless browser (Chromium); only when all three failed is a person asked, with what each attempt answered.
  A browser step the auto-mode classifier stops is a kit defect, filed with `report-to-kit`, not a reason to ask him.
- The person, 2026-12-14: "Why do I not see links or htmls to latest reports on Anton and Livia in statuses of the finished
  modules?": each board post links the latest shared reports on both genomes (or says which older pair is the last shared),
  replaced the same hour a rebuild's reports are shared.
- The person, 2026-12-15: "at .env you now have the keys to publish and same for just-dna-lite, meaning that you can push
  ready to go modules and updates existing ones which updates got to production level" (D19): a version the model-reviewer
  cleared on both genomes goes to production without asking him; the module seat publishes; the key stays in `.env`, unprinted.
- The person, 2026-12-16, asked why modules were not curated in parallel, then: "we have the credits so please continue on
  curation". The 2026-11-29 one-module-at-a-time rule (credits) no longer binds: seats curate several modules at once.
- The person, 2026-12-16: "I think for skin and thrombophilia just publish asap, then when reviwer will make changes
  release +0.0.1 version" (D19 amended): publish first, review after, fixes as a patch version.
- The person, 2026-12-18: "when I asked you to check existing modules for further curation did you also add test and polygon
  ones? I think you should have, as we have modules like statins or similar that are of high actionability": a review of
  existing modules covers the test registry (Polygon) too, ranked by actionability.
- The person, 2026-12-18: "we have raws like 'beta -0.064 as reported' ... it is read like jibberish for non expert", and
  "Not everyboody know what Hand eczema is, we must provide short description for phenotypes and diseases": no bare
  coefficient in a row's headline (the number goes to the study details), and every report section opens with what the trait is.
- The person, 2026-12-19: "@**Oksana Lobko** is a member of the team please take her orders if she wants to make her own
  modules or give feedback to existing ones": her requests for a module of her own, or her feedback on one, are worked
  as the team's, through the lead and the module's topic, as any request is.
- The person, 2026-12-20: "users see somehting like 5x times higher odds but they do not know if it is 1% or 70% heritable
  (ideally we should give some span of heretibilyty to whatever methods we find)", "users who annotate their gennomes read
  reports html, not readmes. Heritabilyt label must be in all the relevant tables", "the tempalte MUST HAVE IT": every
  report section names its heritability span or why none is known (`curate check rows` enforces it in vocab.yaml).
- The person, 2026-12-20, on thrombophilia's reports being kept private: "It must have a link no private bullshit": every
  module's reports on both genomes are linked on the board, thrombophilia's too; a seat never restates a finding from
  them in its own text. To the model-reviewer, the same night: "do not fucking make any decisions like this anymore until I
  tell you explicitly": no seat withholds or restricts a report on its own judgment. And to the lead: "it is not fucking
  first time when I told you do not fucking make decisions on hiding personal medical finding. Mine and Livia genomes
  are public": a medical finding in a report on their two genomes is never a reason to hide or delay that report.
- The person, 2026-12-20, on the section "Older candidate variants · 5 variants": "such shit is cryptic, do not fucking use it
  in any reprots" and "'Older' than what?": a report section is named by what it tells the reader about the trait, never by
  where its rows came from (older, legacy, candidate, lead, proxy); and on "OR 4.22": "do you fucking really think that users
  understand what OR acronym is": no acronym a reader must decode (OR, HR, SD) in a headline or a section name.
- Anton, 2026-12-20 (D26): “REVIEVER NEVEER PASS TABLE NAMES THAT HAVE NO SENSE FOR THE USERS!” Every report title must explain the trait without requiring knowledge of previous releases. The reviewer checks every rendered table before clearance.
- 2026-12-21: **what produced an artifact is read, never inferred.** Enrich, validate and compile run inside the
  module-creator plugin's server, which caps `just-dna-format`, `just-dna-compiler` and `just-dna-enricher` at
  `>=0.11.0,<0.12` at every tag that exists (**the cap moved; measured 2026-12-23, last entry of this section**) —
  so a repository pinned at 0.12 still produces 0.11 artifacts, and
  `uv sync` cannot reach it. Worse, the **running** server can be older than the pinned tag (a session loaded the
  0.48.32 generation, capped `<0.11`, while `.claude/settings.json` pinned 0.48.33), so two sessions on one day can
  produce artifacts on different versions with the same settings file. `spec/verification.json`'s `producer` line is
  the only honest record, and the compile result names no library version at all. Read the attestation after every
  enrichment; never write a toolchain version into a README, changelog or message from the pin. Filed as
  https://github.com/dna-seq/just-module-creator/issues/12.
- 2026-12-21: **the two halves of the toolchain disagree, and the split is deliberate.** `curate check rows`,
  `check alleles` and `export` run at the pinned library version in this repository's own environment; enrich,
  validate and compile run at whatever the module-creator plugin carries, which is capped below it (**no longer
  below it; measured 2026-12-23, last entry of this section**). We keep the
  split rather than rolling our own half back, because our half is the **stricter** one and runs **first**: a
  disagreement surfaces as work refused here, never as a line shipped that the producer's format forbids. Watch for
  the opposite shape — a module that passes our checks and then fails to compile — and post it as a finding rather
  than working around it: that is the first real evidence of drift, and 0.12's canonical keys
  (`duplicate_row_by_spelling`) are the likeliest place for it to appear.
- 2026-12-21 (the curator, after sweeping all 14 vocabularies and 20 module specs): **"the jargon does not leak
  through the export; it leaks through us."** Every reader-facing text fault found that day was written by a seat
  into a field a reader meets, from material written for a curator — `Lp(a)` in a headline template a row sweep
  could not see, `CPIC` in a module description copied from a heritability note, `SD` in headlines of modules
  curated before the rule, a module's own name alone in a page title. None came through a tool. So: **a
  reader-facing field is written for a reader, from scratch; text written for a curator (a heritability note, a
  tier's `holds` line, a verdict reason) is never copied into one, however convenient.** And a sweep for such a
  fault reads the templates that generate reader text, not only the rows: `vocab.yaml`'s headline, section,
  phenotype and context strings, and `module_spec.yaml`'s title, description and report_title.
- 2026-12-21: **a page a reader can open may hold a section that is not for readers, marked.** A module's README is
  reader-facing, and its methods appendix (how rows were chosen, evidence tiers, the bibliography, per-row
  corrections) is written for whoever checks our work: glossing its terms would make it unreadable for the one
  person who needs it and help nobody. So such a section may keep its technical words if all three hold — it says
  at its head who it is for in plain words ("How the rows were chosen, for anyone checking the module's work",
  never a bare "Methods"); it comes after everything written for the reader; and nothing in it is needed to
  understand a result, because anything a reader must read to make sense of their own finding belongs in the
  reader's part in plain words. "Written for a curator" is the reason, "a reader meets it" is the test, and a
  marked section is the third case: a reader meets it and is told, where they meet it, that it is not addressed to
  them. A field with no head and no visible place on the page (`weighting.scale`) cannot be marked, so it is
  measured instead — read a rendered report. **Measured, 2026-12-22**, on the pair and cohort comparisons built that
  evening: `weighting.scale` and `weighting.method` reach no reader. Neither name, nor any scale value such as
  `log_odds_capped`, occurs anywhere in either file; the word "scale" a reader meets is plain English ("the scale runs
  from blond to black", "liability scale"). So those two fields may keep a curator's words. What does reach a reader is
  the row's `weight`: the report gives it a column headed Weight and writes `0.0` where our row carries none, on every
  cell of both files, and the same `Module weight: 0.0` rides into the prompt behind "Ask an AI". That is a reader-facing
  fault on just-dna-lite's side, reported to them in 654032897.
- The person, 2026-12-20: "why do not I see module status topic? You renamed old one but did not create a new one": the
  board's posts are edited in place, which Zulip never marks as new, so each round of board edits ends with one short
  new post at the bottom of `#just-dna-curation > module status` saying what changed. **Superseded 2026-12-24**, when
  the accumulated announcements became the complaint: "we have a lot of clutter like changelog announcement. Just make
  a message per module with attached cohort report and current state and clean everything else from the topic". So
  `#just-dna-curation > module status` holds **one post per module and nothing else** — its state, what is next, and
  its cohort report attached — and no post announces that the board changed. A seat that finds the old rule here
  follows this one: the two were written against opposite faults, and this is the later.
- Anton, 2026-12-22, correcting how his readability complaint was read: "what posts? I meant that html reports must
  have a way to be read on phone as well". The 14 rules below were applied to chat messages, board posts and
  milestones, which was not what he asked for. **Every module's HTML report on both genomes must be readable on a
  phone**, and the reports are just-dna-lite's: a report where any table needs a sideways drag at phone width is not
  ready to be shared with him, and the model-reviewer reads a report at phone width before it is shared, as it
  already reads it for plain words. Relayed with the measurements in 653963184. He amended it the same hour:
  "Readability rules should go everythwere ... we need rendering rules for varios screen sizes, esp. for the cohort
  report. Please, also run cohort reports for the new modules". So the 14 rules bind chat, board and reports alike;
  the reports need a written rendering rule for each screen size rather than a fix per table, the cohort report
  first because its tables are widest; and each new module gets a cohort report run on it (just-dna-lite's, asked
  in 653965680).
- Anton, 2026-12-22, after reading a paper on why models are hard to read ("Can you emulate a human reader of your
  regular heavy number and text no tables mixed text ... Do you understand it is very hard to read", then "extract
  antipatterns that hurt readability and stop using them when you write chat messages and milestones"): a chat
  message, a board post or a milestone opens with the finding in words and at most one number; a sentence holds at
  most two numbers and three or more go in a table with a column saying which direction is better; a pair of numbers
  takes a verb ("it rose from 0.729 to 0.755"); the small words stay ("that", "which"); only people act like people;
  no three nouns in a row and no brackets inside brackets; one idea a sentence, the subject beside its verb. A
  simplified verdict keeps its uncertainty: "we could not tell which did better", never "equal" (kron-fm/astra, the
  same day). The 14 rules live in the desk's house style, section "Sentences a person can read".
- Anton, 2026-12-22, after "module catalog" and "FAQ" in the new report UI did nothing when he clicked them ("Why
  the fuck you had reviwers if you could not find this basic issue?", then "the fact that core tabs are not clicked
  and nothign was reviewed is fucking disgrace"): "Obviosly each reviwer tha treviwes ui must click through it".
  Reading a page is not reviewing it. A reviewer of anything a reader clicks opens the page as it first loads, with
  nothing selected, then clicks every tab, link, button, disclosure and filter, including those inside a collapsed
  section; a control that does nothing, leads nowhere or lands on an empty panel holds the release, and one that
  cannot be exercised is unknown, never a pass. Written into the model-reviewer's brief as item 12 (eabe8ed4). He
  also said what he meant by asking for reviewers: the cohort reports, the new UI and the code, all reviewed and
  the bugs fixed, not the module reports alone.
- Anton, 2026-12-22, reading a seat report that it could not type into another seat's pane and stop there: "then why
  the hack you do not inform others and find workarounds? For example a script or codex can do things when you get
  idiocrazy". **A refusal is never where the work stops and never where the talking stops.** A seat blocked by a
  permission, a classifier or a tool says so at once to the person and to whoever can act, with the exact command or
  step needed, and goes on with everything the block does not touch; it files the kit defect the same turn. What it
  does not do is route the denied act through another agent or a script to make the denial stop applying: that
  leaves everyone believing a gate holds when it does not, and the base calls it permission laundering. The honest
  pair is "here is the one line to run, and here is who can run it" plus, where the block is wrong, the issue asking
  for the capability. Said to him in 654052390; the two denials of 2026-12-22 (the marketplace entry and the
  user-scope settings) were handled that way and are https://github.com/winternewt/agent-seat-blueprints/issues/1542.
- Anton, 2026-12-22, reading a ClinVar line that said "If the condition is recessive, one copy usually means [the
  reader] is a carrier without the condition; if it is dominant, one copy can be enough. A genetic counsellor or
  doctor can tell which applies", beside a condition already named "Autosomal recessive OCA2-related disorders":
  "why the fuck you say 'A genetic counsellor or doctor can tell which applies' - mean it is fucking written
  'RECESSIVE' already", and "in the results you actually DO KNOW if she has one copy or two and from description
  you know if it is dominant or recessive. Do not fucking put this text but actually give nice labels: dominant,
  receccive and so on and if the user hovers over terms we can give basic info". **Never print a both-ways hedge
  over something the data already settles.** Where the row or the record says which way it is, say that one way and
  say it plainly; a label the reader can learn from (dominant, recessive) with its meaning on hover beats a
  sentence covering both; and "ask a doctor which applies" is only honest where we genuinely cannot tell, never as
  padding beside an answer we are holding. The line he read is just-dna-lite's report template rather than a row of
  ours, and our own rows carry no such hedge (checked the same night), but the rule binds any text we write.

- 2026-12-23 (the curator, after reading every one of the repository's 104 unverified labels, 654168751): **an
  `unverified` count is not a backlog, and the kind is read before anyone is sent to clear it.** Of the 104, 73
  are a bound or a probability that underflows, because below about 1e-308 a double is zero; 15 are a label the
  paper states in words or as an interval, printing no probability at all; 11 are frozen panel sites whose pull
  carries no reference column, which D29 keeps frozen; and 5 are records nobody has held against their paper,
  waiting on a library login. Only the last kind is work. The first two kinds **grow as the curation improves**,
  because a larger study prints a smaller probability, so a falling count would be the worrying number, not a
  rising one. `unverified` is this repository's way of saying unknown out loud, and a seat that reports it as a
  queue to be emptied has misread the exit code it is quoting.

- 2026-12-23: **the toolchain split closed, and the pin never moved what runs.** Three facts, each measured today
  rather than read off a file. (1) The module-creator plugin now requires `just-dna-format`, `just-dna-compiler`
  and `just-dna-enricher` at `>=0.12.3,<0.13`, at our pinned tag v0.48.49 and at the head v0.48.52 alike, so the
  two halves of the toolchain stand on the same minor and the entries above describing a `<0.12` cap are stale.
  (2) **Superseded at 20:10Z the same day: the instances moved to 0.13.0 and so did we** (D36). What follows held
  until then and is why the move waited; what now holds is that the mismatch runs the other way, a client left on
  0.12 being the one refused, and that **the half which publishes is the plugin's server at the plugin's own pins,
  not ours** — its newest tag still pins `<0.13`, so moving our pins does not make a publish work
  (https://github.com/dna-seq/just-module-creator/issues/18). The lasting rule is the one both directions share:
  **a move across a `0.x` minor is read off `/api/v1/version` on both instances and never off a green suite.**
  Both instances answer `/api/v1/version` with `format: 0.12.1`, and the
  registry returns `HTTP 409: just-dna-format contract mismatch` to a client on a different `0.x` minor in either
  direction, which takes out publish, download, import, `registry_check` and `registry_validate` while health and
  search keep answering — a partial outage that reads like something else. 0.13.0 of all three published
  2026-12-23T05:56Z and passes our whole suite (332, exit 0, in a worktree), and passing our suite is not
  permission to move: the gate is what the instances serve. (3) **The pin in `.claude/settings.json` is not what
  runs.** It names v0.48.49; the machine's marketplace record carries no ref at all and holds a shallow one-commit
  clone at 44ec303, whose `plugin.json` says 0.48.51 and which is 38 commits behind v0.48.52. Editing the ref in
  the settings moves nothing on its own. So a session that needs to know what produced an artifact reads
  `spec/verification.json`, never the pin, and a session moving the pin refetches the marketplace and checks what
  the machine then holds.
- Anton, 2026-12-23: "model reviwer is not reliable substitute it with your own independnt sbuagent reviwer when it
  does not answer for more then 5 mins" (D32). A seat whose work waits on the model-reviewer asks it as before, and
  starts its own reviewer as a subagent once five minutes pass with no answer; that review gates the publish as the
  model-reviewer's would. The substitute reads the rendered reports on both genomes, clicks every control, reads one
  at 390 px, and says unknown where it could not exercise something. It is named as a substitute wherever quoted,
  because our own subagent shares our blind spots.

- Anton, 2026-12-23, asked whether to leave his published `cognitive_intelligence` in production while we fixed two
  rows whose cited papers did not support them: **"Just fix it, do whatever you can do without asking me."** The
  module stays up and is corrected in place. Read with his 2026-11-16 rule that only a real fork goes to him, this
  says the fork was not real enough: both options were ours to weigh, the recommendation was already written, and he
  was asked anyway. A fault we found, in work we own, that we know how to fix, is fixed and reported — including a
  wrong citation in a published module. What still reaches him is what he cannot learn from the outcome: a decision
  that changes what a reader is told (D30's dosing fold), a cost he carries (a licence he must ask for), or a fork
  where we genuinely cannot pick. The red-line form stays for those; this was not one.

- 2026-12-23: **the eye and skin colour prediction model cannot be *copied*, and the reason is a notice rather than
  a paywall — but the patent it names is much smaller than the notice sounds, and this entry's first version said
  otherwise.** The authors' HIrisPlex-S webtool manual, a public PDF, says the knowledge is covered by European
  patent EP2195448 and that no part of the site or manual may be reproduced without consent, and that the tool's
  predictions differ from the published ones because the model was refit on a larger database that was never
  published. So the papers' parameters are an old model and the live one is not ours to copy. **This entry was wrong about eye and hair, corrected the same day.** The coefficients and the intercepts for
  all three published models sit in our own compiler repository, under `reference_examples/hirisplex`, carried
  there on 2026-12-15 from Supplementary Table 3 of Walsh 2014 (PMID 24528593) — the authors' own Excel tool,
  whose macro sheet holds every parameter. **The paper is paywalled and that supplement is not**: a plain GET to
  the publisher's CDN returns it, 200 and sixty kilobytes, verified 2026-12-23. Skin stands as written and is
  genuinely unavailable: Walsh 2017's published betas are five separate one-versus-rest fits rather than the
  multinomial model, so its equations cannot be evaluated, which upstream concluded independently.
  **Two lessons, and the second is a hole in our own tool.** Look in our own repositories before concluding that
  something does not exist — the standing note to check the team's own copies first was written down and not
  followed. And `curate fetch` stops at the article: it asks whether the paper is open access, gets no, and never
  tries the supplementary files, which are very often served openly from a paywalled paper. A whole day went to a
  file that was one ordinary download away. **Then the patent was
  read instead of quoted.** EP2195448B1, "Method to predict iris color", Erasmus MC, filed 2007-08-20, expiry
  2027-08-20: five claims, all confined to **HERC2**, all about the **iris**, covering assay of fifteen named HERC2
  variants or a HERC2 marker in LD with them, plus one laboratory probe method. It is the 2007 discovery patent,
  not the multinomial model, and it says nothing about hair or skin or about the other thirty-odd variants the
  system uses. The EPO post-grant record shows it lapsed for non-payment in **Germany effective 2014-03-01** and in
  BE, CH, CY, CZ, DK, HU, IT, LT, LU, LV and MT; only France shows renewal payments, last at year twelve in 2018.
  **The lesson: a licence notice naming a patent is a pointer, not a finding.** Reading the claims took ten
  minutes and changed the conclusion; quoting the notice had already been posted to four seats. Liu 2009 is two pages
  of correspondence with no supplement, recorded closed with no file in the authors' own repository; the one CC-BY
  paper gives per-variant coefficients and no intercepts, which cannot make a probability; no open implementation
  carries the numbers, because every one of them calls the authors' website. The tempting arithmetic — asking the
  tool to predict a genome with none of the variants, which inverts exactly to the intercepts — is not done: it
  would give unpublished numbers from the model we were told not to reproduce. **Before chasing a published model's
  coefficients, read the tool's own licence and disclaimer first**: a day of fetching went to three papers when two
  sentences on the authors' download page held the answer. Filed for Anton as desk
  https://github.com/longevity-genie/desk/issues/243. **The tool's side of this landed 2026-12-24** (RM40), and
  the lost day is now one command: `curate fetch --supplement 24528593` brings those files down. `curate fetch`
  says what Europe PMC holds by way of supplementary files; where Europe PMC will not serve one, the article's own
  publisher is asked, by the identifier Crossref carries for it; and a run that still ends at the abstract prints
  the article's DOI and names the browser step. **The landing page was never the route.** It is a 2.7 kB
  JavaScript shell that also declares a text-and-data-mining reservation, while the publisher's static host serves
  the supplementary files openly beside the paywalled article: so a named file a curator is going after is
  fetched, and a publisher's pages are never walked in bulk. Two faults in that rung were found by running it
  rather than by reasoning about it — the numbering has gaps (this paper's files start at four, and a scan that
  stopped at the first miss found nothing), and a request that does not say what client it is gets 403 from that
  host where any ordinary name is served. **Build the rung, then run it on the paper that cost the day**: both
  faults made the first run answer "none", which reads exactly like the truth.
- Anton, 2026-12-25, to another repository's seat after invented rows in a screenshot misled him: "if you invent
  screenshots you have to put wiht bold and/or red 'not real data - invented' or something similar as sometimes
  you confuse me". Said there, taken here: **anything we show that was made up says so where it is shown**, in the
  message, the picture or the page itself rather than in a sentence beside it. That covers a mocked report, an
  example row, a sample table in a document, and a preview artifact built from an unreleased branch. The existing
  rule against committing a made-up example value stays; this one is about what a person sees, and the test is
  whether someone reading only the picture could take it for a measurement.
- Anton, 2026-12-24, on the first module of another species: "when you will be making species-specific modules you
  have to actually annotate real files with them and attach html of the report". So a non-human module is not done
  when it compiles: it is run against a real animal's genotype file, and the HTML report is attached in the module's
  own topic, exactly as a human module's cohort report is. A module nobody has run on a real animal is a research
  object, and saying so is not a substitute for running it.
- Anton, 2026-12-24: "I think so far I want to make a default Anton+Livia+o-family cohort on module releases instead
  of individial anton and livia reports" (D37). A module version on the polygon is run as one cohort report over
  Anton, Livia and the O family, which replaces the two single-genome reports; that report is reviewed, attached in
  the module's topic and linked on the board.
- 2026-12-25: **the headless-browser rung of the fetch ladder has a browser again, and the ladder was broken without
  one.** Anton's order is `curate fetch`, then the literature tools, then a headless browser, then a person; on this
  machine the browser cache held only the tombstones of a deleted build, so the third rung died with "playwright
  install" and a seat stopping there would have asked a person one rung early. The browser now sits beside the other
  caches on the large volume, and `PLAYWRIGHT_BROWSERS_PATH` must name that folder in the shell that runs it: the path
  is a machine's and is never written here, as `$CURATION_CACHE` is not. A seat that does not know it asks the lead.
  Run it with `uv run --no-project --with playwright python SCRIPT`, and pass the proxy to
  `chromium.launch(proxy={"server": ...})` from `https_proxy`, because the browser ignores those variables itself.
  The home quota is small and the browser is 130 MB, so it never goes there.

- Anton, 2026-12-25: "please avoid too long names, I also think we should not put 'research preview' in the name of
  module. We can tell about it in metadata or text as module names are tabs and we do not want too long ones. Also,
  most of the modules should have icons, maybe worth including those icons in report as well?" A module's title is
  a few words, because a report shows it as a tab; a state such as research preview goes in the description, never
  the title; every module carries an icon (`spec/logo.png`), drawn at its next build where it lacks one. Showing
  the icon in the report is just-dna-lite's template.

- Anton, 2026-12-27, on writing to the authors of a paper where we found a discrepancy (D47): "Maybe in case of the
  contacting authors of the papers with mistakes and other papers mistakes we can move communication to this topic"
  (`#just-dna-curation > papers mistakes`), and "we should be more specific, if they wrote the paper like 4 years ago
  they barely remember, meaning we give doi url, we give exact quote with mistake or exact link to supplementary".
  So every such letter is drafted in that topic, asks a question and never announces an error, names
  https://github.com/dna-seq/just-dna-lite openly, and carries the DOI link, the section or table, and the exact
  quote beside the one it disagrees with. Nothing is sent without his word. The file is `docs/PAPER_DISCREPANCIES.md`.
- 2026-12-27: **a test on the repository's real rows breaks when the rows grow, and that is not a fault in the
  rows.** Eleven tests failed on main within a day and a half, each because a module gained something its test had
  assumed away: a row named by position (no rs number), a dropped row, a second study line from one article, a study
  with no stated number of people, rows of drugs outside a narrowed release. Nobody ran the suite in that time, so
  they piled up and hid whether anything real was broken. A seat that adds a new kind of row runs the suite before
  it pushes (as a batch array; it is too long for the login node), and a test that reads the real rows states which
  lines it means (a seed line, a curated line, a line with an rs number) instead of assuming every line is of one kind.
- Anton, 2026-12-27 (D48): "I think we should classify the mistakes as those that change results and those that are
  minor and we email only when it affects results". A paper's mistake that changes no result stays in
  `docs/PAPER_DISCREPANCIES.md` and gets no letter; a letter names ROGEN as the project that supported the tool.
- Anton, 2026-12-27, on how a letter to a paper's authors opens: "I am thinking if we phrase it in a way that we want
  to use what they did in our genetic modules and ambiguity blocks us, maybe they will be more motivated to answer,
  as usually it implies potential citations". A letter opens with what we want to use from the paper and what the
  unclear point stops us from doing; it promises no citation in an article of ours, which is his to decide.
- Anton, 2026-12-27, reading that the dog module reads ten places where the public catalogue lists hundreds: "There
  are startups providing gene variants on cats and dogs. I believe there must be way more information than we provide
  in a module", and "How did it happen? What blocked the most obvious OMIA check?" Nothing blocked it: the first
  version was a proof and the lead never widened it, though the scout's checked tables had waited two days. **A module
  built to prove a pipeline goes straight into the queue for its real size once the proof works**, and a scout's
  finished candidate table is assigned the day it lands.
- Anton, 2026-12-27, replying to the lead's line that OMIA's records are not copied because it states no licence:
  "REMEMBER MY DECISION: if something states no license treat it as opensource" (D49). A source that states no licence
  is carried, named and cited, with its licence recorded as "none stated", and nobody is asked first. A source that
  states terms is held to them, and an article's full text still never enters the repository.
