# Roadmap

Open work only, in order. Each item is a `## RM<n> — <title>` heading with a `**State:**` line and an `**Owner:**` line below it
(the seats kit's plan grammar: `unattended`, `urgent`, `building`, `waits until YYYY-MM-DD`, `after <ID>`,
`blocked: desk #N`).

## RM29 — The statin panel's reference bases, so an ordinary genome stops reading as unknown
**State:** urgent
**Owner:** module

Anton, 2026-12-22, reading Livia's report: "it is full-genome sequencing and the stuf fis known", of a line saying
SLCO1B1's function is unknown because her file lists none of the 35 positions the result reads.

It is not a sequencing fault. A plain VCF carries only the places a person differs from the reference, so someone
ordinary at all 35 positions has none of them in the file. Our `modules/statin_response/spec/haplotypes.csv` has a
`ref` column for the reference base at each position and it is **empty on all 302 rows**, CYP2C9 and SLCO1B1 alike.
A caller with no reference base cannot tell "matches the reference" from "nothing is known", so it says unknown,
and it will say so for most whole genomes.

Fill `ref` for all 302 rows from the GRCh38 record. `curate check alleles` already checks a filled reference base
three ways, contradicted by the genome, confirmed by it, and no record at all, which stays unknown; the tests exist
in `tests/test_check_alleles_panel.py`. Nothing new has to be built.

What this does not fix, and the module's text must say so rather than imply otherwise: absence from a VCF is also
what a stretch that was never callable looks like. Coverage is the only thing that separates the two, and until a
report reads a file carrying it, a result resting on absence is resting on an assumption. Say which assumption, in
the reader's own words, beside the result.

## RM30 — The allele check must know an indel when it sees one, and must not share a cache file with another tool
**State:** urgent
**Owner:** lead

Two faults in `curate check alleles`, both found by the module seat while filling the statin panel's reference
bases (654076997), both mine.

**It crashed rather than passed.** The Ensembl cache under `$CURATION_CACHE/ensembl/` is shared, and another tool
keeps a whole answer under the same file name. 66 of statin_response's 113 records were of that shape, and the
check died on a missing key. So every claim that this module's alleles had been checked against the genome was
empty, and the failure looked like a bad day rather than a silent gap. The module seat has made the check read an
untrimmed record as the same record, with a test that fails against the old code. What is still open is the trap
itself: **give our cache a name no other tool writes to**, so two tools cannot disagree about what a file holds.

**It calls a deletion a contradiction.** The filled reference base at rs9332131 and rs1304490498, the CYP2C9 `*6`
and `*25` sites, is reported as contradicted by the genome. The check holds one base against the first allele of
an indel record: our `A` against the record's `AA`, our ten letters against seventeen. Until the comparison knows
an indel when it meets one, those lines are unknown rather than contradicted. A failure that is wrong teaches
people to ignore failures, which costs more than the two lines.

Both are in the half of the toolchain that runs first and strictest, which is the half whose faults ship as work
wrongly refused or wrongly passed rather than as a bad artifact. That is why this is urgent rather than tidy-up.

## RM31 — Heritability leaves this repository as numbers, not only as prose
**State:** unattended
**Owner:** lead

Anton, 2026-12-23, of a report line reading "genes overall 68 to 95 % (twins, broad-sense) · common DNA spots about
43 % · Moderate": "we can just visualize with bar charts and even show uncertanty behind them".

We already hold what that needs. `vocab.yaml` keeps each heritability entry as a range and a kind,
`value: '0.15-0.40'` with `kind: twin`, beside the prose note that explains it. What the export writes is the
README's table and nothing else: no spec table carries the figures, so a report wanting a bar with an interval has
to read our sentences and hope their shape never changes.

So the export gains the figures as data, one row per entry: the trait, the groups it covers, the kind of estimate,
its low and high bounds, and the cite. The prose note stays exactly as it is, because it carries what a number
cannot — that a twin estimate measures everything inherited rather than the share these spots explain, which is the
distinction a bar chart is most likely to flatten.

Two things to settle while building it rather than after. A section with no figure must stay distinguishable from
one with a figure of zero, which is the whole point of the "not yet found" and "not applicable" wording the check
already enforces. And a single figure, "about 43 %", is not an interval: it is written as a point, never as a bar
with invented ends.

## RM12 — Coronary curation resumes from the scout queue
**State:** unattended
**Owner:** curator

The rows the scout queued for coronary (`scout/queue.md`; the rs5742904 cohort papers first), then the queue's order of
work in `modules/coronary/PROGRESS.md`. The legacy rows' verdicts that say "weights kept" stay as history (08d9427).

## RM14 — Scout sweeps every module
**State:** unattended
**Owner:** scout

New papers for every module in `modules/QUEUE.md`, queued in `scout/queue.md` under each module they bear on.
