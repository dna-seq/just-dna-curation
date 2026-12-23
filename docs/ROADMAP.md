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

## RM32 — The rows that hold a number but not the right to scale it
**State:** unattended
**Owner:** curator

Anton, 2026-12-23, of odds printed as text where he expected a bar: "I think the lead was fucking lazy for those
moduels". He is right for several of them. A bar needs a measured effect per copy; a row that does not state the
model gives the report nothing to scale, so it falls back to words.

Measured across all 6,839 curated rows: 4,950 can carry a bar, 1,889 cannot. By module, worst first: thrombophilia
1 %, coronary 36 %, gut_liver_teeth 48 %, skin_looks 63 %, sleep_rhythm_quirks 68 %, big_five 79 %.

Three causes, and only the first is work we have not done:

- **819 rows hold a size and state no per-copy model in `effect_unit`.** gut_liver_teeth 306, thrombophilia 214,
  skin_looks 129, sleep 121, lipidmetabolism 32. Where the paper does give an effect per copy, the row should say
  so and the bar appears. Where it does not, the row keeps saying so: **a bar whose length we invented is worse
  than text.** Thrombophilia is the extreme: 214 of its 223 rows are in this group, which is why it draws almost
  no bars.

  **The trigger is `effect_unit`, not `effect_model`.** just-dna-lite draws a bar where the unit states a per-copy
  model, which is the same field our own `_states_per_copy` reads; the first measurement of this item used the
  model and reached the same total by luck, 4,950 of 6,839, with a different split. Measure the field the renderer
  reads, not the one that sounds right.
- **1,070 rows carry no effect block at all**, mostly legacy rows taken from a seed list rather than read by
  hand. That is re-curation, not a bar.
- **The medicine modules are at 0 % and should be**: statin_response, drug_response and lactose_tolerance read a
  result from a pair of gene versions, which has no per-copy size. What those need is a tier or a phenotype with
  an icon, which is the same complaint he made about a bare "1A" the same night.

Order: thrombophilia and coronary first, both in production and both read on his and Livia's genomes; then
gut_liver_teeth, skin_looks, sleep. Report the before and after count per module rather than a claim of done.

## RM33 — A pulled module records where it was pulled from, so a frozen seed can be told from our own words
**State:** unattended
**Owner:** lead

The module seat's audit of 2026-12-23 (654130660), asked for under D29. Of the four frozen panel tables we hold,
one differed from its pull by a flag we wrote (CYP2C9, now corrected), one differs by 3,705 lines of reader-facing
conclusion text we wrote, and three could not be compared at all, because drug_response's seed was frozen from a
spec that had already been edited and nothing in the module names the pull it came from.

So the audit can only be run by hand, by a seat that remembers which commit did the pull. That is the same shape
as the fault it is meant to catch: the provenance exists in git and nowhere a check can read.

`curate pull` writes the source into the module: the registry, the namespace, the version, and the commit the pull
landed in. `curate seed` records which spec tables it froze and from what. A module pulled before this change has
no such record and says so, which is honest and is not repaired by guessing.

What it then makes possible, and what the module seat builds on top of it: a comparison of every frozen seed table
against its pull, naming every differing cell rather than counting them, with a column for what is known about
each difference. A cell we rewrote for a reader on purpose and a cell we filled from a guess both differ from the
pull, and only one of them is a fault; unknown is said as unknown rather than folded into either.

## RM12 — Coronary curation resumes from the scout queue
**State:** unattended
**Owner:** curator

The rows the scout queued for coronary (`scout/queue.md`; the rs5742904 cohort papers first), then the queue's order of
work in `modules/coronary/PROGRESS.md`. The legacy rows' verdicts that say "weights kept" stay as history (08d9427).

## RM14 — Scout sweeps every module
**State:** unattended
**Owner:** scout

New papers for every module in `modules/QUEUE.md`, queued in `scout/queue.md` under each module they bear on.
