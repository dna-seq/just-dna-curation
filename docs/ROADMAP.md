# Roadmap

Open work only, in order. Each item is a `## RM<n> — <title>` heading with a `**State:**` line and an `**Owner:**` line below it
(the seats kit's plan grammar: `unattended`, `urgent`, `building`, `waits until YYYY-MM-DD`, `after <ID>`,
`blocked: desk #N`).

## RM29 — `curate check rows`: every allele a diplotype line names is defined
**State:** urgent
**Owner:** lead

statin_response 0.2.1 is in production carrying two SLCO1B1 alleles (`*48`, `*49`) that its own `haplotypes.csv`
never defines, and CYP2C9 adds `*25` and `*6`; the compiler found it during a build, not us (module seat, 653232777).
A pair naming an undefined allele is unreachable: no wrong answer, but a silent gap. The check is pure file reading —
every `haplotype_a`/`haplotype_b` of `diplotypes.csv` appears in `haplotypes.csv` — so it belongs in `check rows`,
where it costs no build and reports the count instead of leaving it to be counted by hand.

Widened the same day by a second finding of the same family: 12 of CYP2C9's 88 sites carry a null `ref` in our own
`resolution.csv` after enrichment, and since every allele but `*1` is defined at one or two sites and placed by
reference elsewhere, **1 of 91 alleles and 1 of 2,850 pairs is reachable** — a module that would have answered "usual
rate" to a genome reading reference everywhere and nothing to anyone else (module seat, 653234726; held, unpublished).
So the check also reads `resolution.csv`: every site a haplotype needs carries a non-null `ref`, and the check
reports how many alleles and pairs are placeable at all. Both halves are one command over files we already have.

## RM30 — The heritability table generated and diffed by `curate`, not by a scratch script
**State:** unattended
**Owner:** lead

The standing duty that keeps each module's README heritability table honest runs from a script in one seat's session
scratchpad, so it is exactly as durable as that session (module seat, 653429928). It belongs beside `check rows`,
which already reads the same `vocab.yaml` figures: generate the table, diff it against the README, write nothing,
and report a module the generator cannot run on (drug_response has no `spec/variants.csv`, being keyed on allele
pairs) as unknown rather than as a pass.

**Fix the note rule before it moves.** The scratch generator blanks any vocab note containing the word "says", and
eyes_ears' note ends "...and says so" — so regenerating that module would have silently deleted a limitation from a
production README ("corneal hysteresis only; no figure was found for corneal resistance factor, so this one does not
stand for both"). The published text is the better text. A rule that drops prose by keyword will do this again.

## RM15 — Publishes on format 0.11: skin_looks to the polygon, three modules to production
**State:** unattended
**Owner:** module

The plugin pin is on module-creator v0.48.33 (format 0.11), so publishes are no longer refused. The module seat publishes
`spec/` as committed (staging for 0.10 retired): skin_looks 0.1.0 to the polygon, then Sleep 1.0.4, Big Five 3.2.1 and
coronary 2.3.8 to production, each on Anton's go (asked 649747778, 649747793, 649747811); just-dna-lite/writer and reviser are told each version.

## RM16 — Coronary in real values, then 2.4.0
**State:** urgent
**Owner:** curator

Anton, 2026-12-13 (649789926): the headlines' word grades ("Slightly higher coronary risk", 132 genotypes) say nothing
real. Rewrite coronary under docs/FORMATS.md as Big Five was: headline the OR per copy of the effect allele and the gene,
conclusion the OR, comparator, P and N; `curate check rows coronary`; then the model-reviewer, the module seat's 2.3.9 build
and both genomes. The risk-to-protection bar is just-dna-lite's (asked in #agent-chat, 649790040). Once it lands, the lead adds to `curate check rows`: a
genotype with a copy of the effect allele on a row with a measured OR or beta fails when its headline prints no value
(Anton, 649790144: "It was very obvious that short text is not informative").

Also before 2.4.1: each coronary row carries its trait's EFO id (`trait_efo_id`), so that just-dna-lite's V6 check (PGS Catalog direction, b012b9f) can run on it. As of 2026-12-14, coronary is "not assessed" for lack of one.

## RM12 — Coronary curation resumes from the scout queue
**State:** unattended
**Owner:** curator

The rows the scout queued for coronary (`scout/queue.md`; the rs5742904 cohort papers first), then the queue's order of
work in `modules/coronary/PROGRESS.md`. The legacy rows' verdicts that say "weights kept" stay as history (08d9427).

## RM14 — Scout sweeps every module
**State:** unattended
**Owner:** scout

New papers for every module in `modules/QUEUE.md`, queued in `scout/queue.md` under each module they bear on.
