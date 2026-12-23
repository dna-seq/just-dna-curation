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
4. **How quickly people answer a simple test.** Declared and, as the rows stand on 23 December, empty: the two
   records the catalogue filed under reaction time turned out to be summary scores over several cognitive tests
   in the paper's own table, so both rows report thinking rather than speed. The heading stays declared because
   the module may gain such a row; a reader meets no section for it while none exists.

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

## Decisions, and why neither needed the author

Both of these were put to Anton's desk as questions. Both were settled here instead, once the rows were
finished and the facts under them could be counted, because a choice with nothing real against one side is the
curator's own.

1. **Years of schooling are reported, named plainly.** The question assumed that removing them would cost the
   module most of its evidence. Counted on the finished rows, 6 of the 25 a reader meets measure years in
   education, against 11 for tests of thinking and 7 for memory, and the module's strongest row by a wide
   margin measures memory. So removing them would take out six honest rows rather than rescue a module built
   on the wrong measure, and each of those six already tells the reader it counts years in education rather
   than ability. Desk question 245 was withdrawn as moot on 23 December.
2. **The first release is a research preview.** Every effect here is hundredths of one standard step, save
   APOE's third of a step for memory, and this is the trait where a reader is likeliest to carry a number
   further than it goes. The repository already requires that a module whose evidence does not fit a typical
   reader ships as a preview, so the alternative had nothing for it.

## What is still open, and whose it is

- **The module's name says intelligence, and a reader meets the name before any sentence inside it.** Eleven
  rows are tests of thinking, so the name is not wrong, but it is narrower than what the module holds: seven
  memory rows and six schooling rows sit under it too. Whoever names the module decides, and before it ships
  is the moment.
- **Two of the 24 papers could not be reached** and no row rests on either (Eissman 2024 at Wiley, Rao 2022 at
  Karger). That is the scout's, and nothing in the module depends on it.
