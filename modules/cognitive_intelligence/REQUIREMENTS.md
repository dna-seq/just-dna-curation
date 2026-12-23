# Cognitive & Intelligence: requirements

The person's document. **Drafted by the curator on 2026-12-23 under the defaults in force**, as
metabolism_kidneys and cancer_risk were, after Anton's "Just fix it, do whatever you can do without asking me"
(654304841). He reads it after; anything he changes wins over everything below.

## What the module reports

What is known about a reader's own DNA for four measured things, kept apart because they are not the same thing
and the studies behind them are not interchangeable:

1. **How long people stayed in education.** The largest scans in this field measure years of schooling, which is
   not ability. It is shaped by the country, the century and the family a person was born into, and the module
   says so where a reader meets it rather than in an appendix.
2. **Scores on tests of thinking and reasoning.**
3. **Remembering events.**
4. **How quickly people answer a simple test.**

A reader learns which spots have been seen in large scans, how small each one's effect is, and that these
results describe differences between groups of people rather than predicting any one person. **No score is
produced and no spots are added together.** Nothing here is a measure of a person's worth, and nothing here
belongs in a decision about anybody's education or work.

## Seed list

The module's own spec as pulled from `antonkulaga/cognitive_intelligence` 2.0.4: 32 variants, 96 genotype rows,
89 study lines, 32 papers. Twenty-four of the variants rest on genome-wide scans, which is the module's real
content. Eight rest on single candidate-gene papers; they were read first and seven were dropped, each with its
reason in the row (the module's progress notes, 2026-12-23).

## What counts as evidence

- **Tier A** needs genome-wide significance for one of the four things above, and the same spot and allele seen
  again at genome-wide significance in a sample independent of the one it was found in.
- **Tier B** is genome-wide significance in one scan, with no independent repeat yet.
- **Tier E** is a candidate-gene finding pooled over several samples whose authors state how little of the
  differences between people it explains. The reader is told that size in the row.
- **Tier N** is a spot tested and found to do nothing, or found to do nothing by a larger and better-powered
  look.
- **Tier U** is a spot whose citation measures nothing we can use: a review, a different outcome, or a paper
  that reports no statistic for it. A row at U does not ship.
- **A mechanism is never evidence.** That a spot changes a gene's activity, or sits in a gene with a known job
  in the brain, does not raise its tier by one step. Seven rows were dropped on 23 December for exactly that
  confusion.
- **Every sample behind this module is of European ancestry unless a row says otherwise**, and the row says it
  to the reader, not in a methods note.

## Decisions left to the module's author

1. **Should the module report years of schooling at all?** It is the trait with the largest scans and the
   weakest claim on a reader's interest, and it is the one most open to being misread as a statement about a
   person's ability. The curator's default is to report it, named plainly as how long people stayed in
   education, with the limitation beside every result. Removing it would cost the module most of its evidence.
2. **Is a research preview the right first release?** The curator's default is yes: the evidence is real but
   every effect is tiny, and this is the trait where a reader is likeliest to carry a number further than it
   goes.
