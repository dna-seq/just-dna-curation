# Statin response genetics: requirements

Drafted by the curator seat (2026-12-19) from the model-reviewer's review of the test module test-sheep/test_statin_response
0.1.3 and the SLCO1B1 panel test-sheep/test_clawbio_pgx_slco1b1, for the person to correct. Anton, 18 December: modules of
high actionability on the test registry count for curation too.

## What the module reports

How a reader's inherited variants bear on statins, the cholesterol-lowering drugs, in three separate outcomes that are never
added together:

1. **Muscle symptoms on a statin** (statin-associated musculoskeletal symptoms, from aches to rare muscle breakdown): SLCO1B1
   function, read as a star-allele result, for all statins; LILRB5 as exploratory.
2. **Statin blood levels for particular statins**: ABCG2 for rosuvastatin, CYP2C9 for fluvastatin.
3. **How much LDL cholesterol falls on a statin**: APOE, LPA, PCSK9 (exploratory), and KIF6 shown as a well-tested null.

A reader learns which statin-related findings a doctor or pharmacist could act on (the clinical guideline's genes) and which
are research findings only. It never tells anyone to start, stop or change a statin.

**One limit is reported to the reader, in the reader's own part of the report, and not as a footnote.** Two versions of the
SLCO1B1 gene are losses of DNA rather than changes to it, so nothing this module reads can find them, and a reader who
carries one would otherwise see a result that looks ordinary. The wording, which the curator owns and a reviewer checks as
reader text:

> This test reads single letters of DNA. Two versions of the SLCO1B1 gene are not letter changes at all: one is the loss of
> the whole gene, the other the loss of part of it. The test cannot see either. If you carry one, your result for this gene
> is undetermined rather than normal, and what you read here about it may be more reassuring than your genes warrant.

The evidence for the limit, read from the panel's own authority on 2026-12-23, is in `panel_additions/UNDEFINABLE.csv` and
the section of `panel_additions/SOURCES.md` beneath it. Nothing is dropped from the exported tables on account of it: the
pairs stay, and the reader is told their result is undetermined.

## Seed list

The test module's 28 variant lines and 20 study lines (frozen in `seed/`) and its star-allele tables (haplotypes, allele
function, diplotypes for SLCO1B1 and CYP2C9). The SLCO1B1 panel adds no site: its 36 haplotype, site and allele combinations are
all among this module's 118 (model-reviewer, 651929406); its drug-specific PharmGKB annotations are kept where they add
information. One star-allele caller, this module's; the panel stays out of production.

## What counts as evidence

- **Guideline**: the CPIC guideline for SLCO1B1, ABCG2 and CYP2C9 and statins (Cooper-DeHoff 2022, PMID 35152405) and PharmGKB
  level 1A/1B clinical annotations. Rows say which statin and which outcome the guideline covers.
- **Exploratory**: genome-wide or meta-analysis findings on LDL response or intolerance outside the guideline (APOE, LPA, PCSK9,
  LILRB5). Rows say plainly that no guideline acts on them.
- **Null**: a variant large trials tested and found no effect (KIF6 719Arg) is shown as such.
- **Gene results come from the star-allele call.** A single site describes only that site: rs4149056 T/T means the c.521T>C
  change is absent, never that SLCO1B1 works normally (other no-function alleles sit at other sites, *23 at rs373327528 among
  them). When the full SLCO1B1 call is available it takes precedence over the single-site rows; when the panel is incomplete
  (a site not called) the gene result is unknown, never normal.
- **No combined score.** No weight is summed across the three outcomes; within an outcome, weights only where the guideline
  gives a function category.

## Decisions left to the module's author

1. **Exploratory LDL findings: shown, or held?** Default: shown in their own group, "LDL response, research findings", marked
   lower confidence (as D21 does for proxy findings). Against it: readers may read an exploratory LDL row as advice.
2. **The SLCO1B1 panel module:** default, not published; its evidence merged here. Against it: one module more to keep if it
   is ever wanted on its own.
3. **Acceptance cases before production:** a resolved SLCO1B1 result, partial coverage and a missing call each rendered and
   read by the model-reviewer on both genomes (model-reviewer 651929406).
