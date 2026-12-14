# Roadmap

Open work only, in order. Each item is a `## RM<n> — <title>` heading with a `**State:**` line and an `**Owner:**` line below it
(the seats kit's plan grammar: `unattended`, `urgent`, `building`, `waits until YYYY-MM-DD`, `after <ID>`,
`blocked: desk #N`).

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

## RM17 — `curate validate`: hallucination measured against independent sources
**State:** unattended
**Owner:** lead

Anton, 2026-12-14 (649793819): reviewers may object that modules are AI-curated with no human geneticist; validate
with the least human and gated effort. Per module, reported with counts and 95% intervals: (1) provenance, the share of
values located verbatim in the paper's text; (2) precision and recall of the anchor rows against the paper's lead-SNP
table; (3) concordance of allele, direction and p with the GWAS Catalog (a source that never filled a value), effect-allele
frequency with gnomAD. Sleep, Big Five and coronary first; results in `#just-dna-curation > validation`. A blind
second-model extraction and a sized human audit wait for Anton's yes; phenotypes on open genomes wait for eye colour.

## RM18 — Headlines written by the export; `curate check alleles`
**State:** urgent
**Owner:** lead

From the seats' retro for Anton (649941270, curator 649945120): six mechanical headline passes and 15 throwaway scripts
today. (1) lead: vocab `headline: {trait: {name, unit, higher, lower}}`; `curate export` writes
`<Direction> <trait>: k E (value unit[/copy])` from effect, effect_model and genotype, the zero-copy, carrier and
unknown-model forms as docs/FORMATS.md has them; a row's `phenotype` only overrides. (2) curator, reviewed by the lead:
`curate check alleles`, each effect allele and printed frequency against the GRCh38 record and 1000 Genomes Europeans
(reverse-strand letter, frequency fitting the other allele, palindrome at 0.4 to 0.6, allele not in the record).

## RM12 — Coronary curation resumes from the scout queue
**State:** unattended
**Owner:** curator

The rows the scout queued for coronary (`scout/queue.md`; the rs5742904 cohort papers first), then the queue's order of
work in `modules/coronary/PROGRESS.md`. The legacy rows' verdicts that say "weights kept" stay as history (08d9427).

## RM14 — Scout sweeps every module
**State:** unattended
**Owner:** scout

New papers for every module in `modules/QUEUE.md`, queued in `scout/queue.md` under each module they bear on.
