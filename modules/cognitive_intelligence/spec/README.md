# Thinking, memory and schooling, version 3.0.0

**A research preview.** This module reports spots in the DNA tied to scores on tests of thinking and reasoning, to
remembering events, and to how long people stayed in education. Each row says which version of a spot went, on
average, with a slightly higher or lower result among the participants of a large study. **Every effect here is
tiny**: a few hundredths of a standard step per copy, where a standard step is the usual spread of scores between
people. Nothing in this module tells a person how well they think, learn or remember. Upbringing, schooling,
health, sleep and practice shape all three far more than any spot listed here.

This is a new version of the module once published as "Cognitive & Intelligence". It was rewritten from the papers
themselves. Seven of its eight earlier rows about single genes were dropped, because the papers they cited did not
measure what the rows claimed, and 24 rows from large genome-wide studies took their place.

Curated in just-dna-curation from `modules/cognitive_intelligence/`: what the module reports is in its
`REQUIREMENTS.md`, each variant's reading in `rows/`, the order of work in `PROGRESS.md`.

## What each trait is

Each entry says what the section measures and the main limit. The report lists one section per entry.

- **Scores on tests of thinking and reasoning:** results on standard tests of reasoning and problem solving, in
  large genome-wide studies. Eleven spots. A test score is one measure on one day, and the studies compare large
  groups, not one person against another.
- **Remembering events:** how well people recall things that happened, such as a list of words or a short story,
  in genome-wide studies of memory. Seven spots.
- **How long people stayed in education:** years of schooling. Six spots, from studies of over a million people.
  How long someone stays in education depends heavily on the country, the decade and the family they grew up in,
  and the spots here say very little about any one person.
- **How quickly people answer a simple test:** reaction time. This section has no rows in this version.
- **Memory: a single spot studied on its own:** one spot in the gene KIBRA, studied on its own rather than found
  by a genome-wide search, pooled over seventeen samples. Its own authors report that it accounts for about half of
  one percent of the differences between people.

## How heritable is it

One row per report section. **Genes overall** (twin or family studies) says how much of the differences between
people comes from genes at all. **Share explained by common DNA spots** says how much of it spots like the ones in
this module can see. "Not yet found" means no estimate has been published, or none has been read yet, for that
exact measure: it never means that no DNA spots were found.

| Report section | Genes overall (twin or family studies) | Share explained by common DNA spots | What it means |
|---|---|---|---|
| How long people stayed in education | not yet found | not yet found | Unknown: the scans here report how well a score from millions of spots predicts schooling, 11 to 13 %, which is not how much of it is inherited. The country, the decade and the family a person grew up in matter at least as much |
| Scores on tests of thinking and reasoning | not yet found | 19 to 22 % (the share common spots account for, in 269,867 people; Savage 2018, PMID 29942086) | Low: common spots together explain about a fifth of the differences, and the spots in this module far less |
| Remembering events | not yet found | not yet found | Unknown: no estimate has been read for this module yet |
| How quickly people answer a simple test | not yet found | not yet found | Unknown: no estimate has been read for this module yet |
| Memory: a single spot studied on its own | not yet found | not yet found | Unknown: the study behind this section measured one spot, which is a different question from how much of memory is inherited |

## What changed in 3.0.0

- The module was rewritten from its source papers and renamed for what it measures.
- Seven single-gene rows were dropped, each with its reason in the row: their papers measured something else, a
  review that measures nothing, a different group of people, or nothing at all for that spot.
- 24 rows from genome-wide studies were added, each read from its paper's own tables.
- The hand-set weights of the earlier version are gone; no row adds to a total.
- The three polygenic scores of the earlier version are gone. They placed each reader on a percentile of
  "intelligence", which they explain only a few percent of, and two of them disagreed with each other for the
  same person.

## How the rows were chosen, for anyone checking the module's work

- **Tiers.** A: genome-wide significant and repeated in an independent sample (2 rows). B: genome-wide significant
  in one scan, with no independent repeat yet (22 rows). E: a candidate-gene finding pooled over several samples
  whose authors report how little it explains (1 row). N and U, tested and found nothing or never measured, are
  not released.
- **Effect alleles are not re-oriented.** The effect allele is exactly the one the paper prints. Re-orienting by an
  Ensembl frequency would fill a value from the same source that `curate check alleles` checks it against.
- **The dropped rows** are kept in `rows/` with `verdict: dropped` and the reason, so the old version's claims can
  be checked against what replaced them.
- **The earlier version** was `antonkulaga/cognitive_intelligence` 2.0.4, pulled and frozen in `seed/` with
  `PULL.json` recording where it came from. The registry has since recompiled it twice on its own as the format
  moved, as 2.0.5 and 2.0.6, with the authored rows unchanged.
