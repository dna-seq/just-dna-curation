# Cognitive intelligence, version 3.0.6

**A research preview.** This module reports spots in the DNA tied to scores on tests of thinking and reasoning, to
remembering events, and to how long people stayed in education. Each row says which version of a spot went, on
average, with a higher or lower result among the participants of a large study. **Every effect here is
small.** Where a study gives its unit, the effect is measured in standard steps per copy, where a standard step is the
usual spread of scores between people: mostly a few hundredths of a step, and at most about a quarter of one, for
one memory spot. The memory study behind five spots near the APOE gene does not
say what one unit of its score means, so those rows give the direction only. Nothing in this module tells a person how well they think, learn or remember. Upbringing, schooling,
health, sleep and practice shape all three far more than any spot listed here.

This is a new version of the module once published as "Cognitive & Intelligence". It was rewritten from the papers
themselves. Seven of its eight earlier rows about single genes were dropped, because the papers they cited did not
measure what the rows claimed, and 24 rows from large genome-wide studies took their place.

Curated in just-dna-curation from `modules/cognitive_intelligence/`: what the module reports is in its
`REQUIREMENTS.md`, each variant's reading in `rows/`, the order of work in `PROGRESS.md`.

## What each trait is

Each entry says what the section measures and the main limit. The report lists one section per entry.

- **Scores on tests of thinking and reasoning:** This section is about results on standard tests of reasoning and
  problem solving, from large genome-wide studies. It holds eleven spots. Each effect is given in standard steps, where
  one standard step is the usual spread of test scores between people. A test score is one measure on one day, and the studies compare large
  groups, not one person against another.
- **Remembering events:** This section is about how well people recall things that happened, such as a list of words
  or a short story, from genome-wide studies of memory. It holds seven spots. Five of them lie close together near the APOE
  gene and are largely one finding, so the same result at all five counts once and not five times.
- **How long people stayed in education:** This section is about how many years people spent in school and study,
  from studies of over a million people. It holds six spots. Each effect is given in standard steps, where one standard
  step is the usual spread in years of schooling between people.
  How long someone stays in education depends heavily on the country, the decade and the family they grew up in,
  and the spots here say very little about any one person.
- **How quickly people answer a simple test:** This section is about reaction time on a short timed test. It has no
  rows in this version.
- **Memory for events and the KIBRA gene:** This section is about one spot in the gene KIBRA (also called WWC1), studied on its own
  rather than found by a genome-wide search, pooled over seventeen samples. Its own authors report that it accounts for about half of
  one percent of the differences between people.

## How to read the evidence letter

- **Tiers.** The letter says how well a spot's link to the trait is supported, never how large its effect is. **A**: found
  in a large study and found again in a separate group of people. **B**: found in one large study, with no separate
  group to confirm it yet. **E**: a gene chosen beforehand rather than found by searching the whole genome, with several
  small studies pooled; its own authors say how little it explains.

## How heritable is it

One row per report section. **Genes overall** (twin or family studies) says how much of the differences between
people comes from genes at all. **Share explained by common DNA spots** says how much of it spots like the ones in
this module can see. "Not yet found" means no estimate has been published, or none has been read yet, for that
exact measure: it never means that no DNA spots were found.

| Report section | Genes overall (twin or family studies) | Share explained by common DNA spots | What it means |
|---|---|---|---|
| How long people stayed in education | 43 % (193,518 twins from 16 countries) | not yet found | Moderate: what twins shared at home explained a further 31 %, and the country and the century a person is born into matter too. The scans here measure how well a score predicts schooling, not how much of it is inherited |
| Scores on tests of thinking and reasoning | 54 to 81 % (twins in Minnesota and Sweden: 81 % up to the age of 65, 54 % from 65 to 85) | 19 to 22 % (the share common spots account for, in 269,867 people; Savage 2018, PMID 29942086) | High overall, and lower in the older group studied: common spots together explain about a fifth of the differences, and the spots in this module far less |
| Remembering events | 36 % (learning and recalling a list of words, in 573 pairs of men in their fifties) | not yet found | Moderate: this is one kind of memory test in one group of men, and other tests give other figures |
| How quickly people answer a simple test | 48 % (Australian twins aged 65 and over) | not yet found | Moderate: this section has no rows in this version |
| Memory for events and the KIBRA gene | 36 % (learning and recalling a list of words, in 573 pairs of men in their fifties) | not yet found | Moderate: the estimate is for differences in learning and recalling words among the men tested. It does not measure the contribution of KIBRA alone |

## The two reasoning scores

The report also shows two published scores that each add up thousands of spots into one number for the reasoning
test that the UK Biobank gave its volunteers. Both are weak. Among people of European ancestry each accounts for
about 3 to 5 of every 100 parts of the differences between people's results, and less in other ancestries. Our
catalogue of scores grades both Low, its lowest grade. They are here because a score for this trait was asked for
and every published one of a size we accept is graded Low. A score places a person within a reference group. It is
not a measure of that person's intelligence, and the two can place the same person differently.

## What changed in 3.0.6

- **Schooling, thinking tests, memory and reaction time now have a figure from twins or families,** where the table said "not yet found".
- No spot, figure or direction of a result changed.

## What changed in 3.0.5

- **The section on the KIBRA gene has a plainer name,** "Memory for events and the KIBRA gene".
- Its line on how much is inherited says only what its study did not estimate. Before, it said that nobody has published
  how much of memory is inherited, which is not so.
- No spot, figure or direction changed.

## What changed in 3.0.4

- **Headlines name the version they count**, for example "2 A" instead of "2 copies".
- At rs8056683, rs12150530 and rs56116382 the text for one copy says that most people carry two copies of the counted version.
- Six memory results say more exactly whom the study covered.
- No spot, figure or direction changed.

Version 3.0.3 was made by the registry itself when its file format changed. It has the same content as 3.0.2.

## What changed in 3.0.2

- Two published scores for a reasoning test are added, PGS001232 (Tanigawa 2022) and PGS001919 (Privé 2022), each
  with a note saying how weak it is. Three larger scores for the same test are left out, because each adds up more
  than 100,000 spots, which this repository does not accept.
- The module is named "Cognitive intelligence". That it is a research preview is said in its description, not in its name.
- **One memory result read the wrong way round, and it is now right.** At rs7594645, 3.0.1 said "lower" for people who carry
  G. The study found better recall with G, and the headline now says so.
- Nine spots print their small figures with three decimals, so that two copies read as twice one copy: -0.025 and -0.050.
- The APOE text no longer says that most people who develop dementia lack its C version, because no source here shows it.
- No other result changed. Two spots are marked as also carried by the kidney module.

## What changed in 3.0.1

- The memory section with one spot in KIBRA is now named by what it tells a reader rather than by how its
  evidence was gathered.
- Three study notes and one effect unit are written in plain words, and two of the three KIBRA (WWC1)
  conclusions say "scored higher" where they said "did a little better".

## What changed in 3.0.0

- Five memory results near the APOE gene give the direction only, because their study does not say what one unit
  of its memory score means.

- The module was rewritten from its source papers and renamed for what it measures.
- Seven single-gene rows were dropped, each with its reason in the row: their papers measured something else, a
  review that measures nothing, a different group of people, or nothing at all for that spot.
- 24 rows from genome-wide studies were added, each read from its paper's own tables.
- The hand-set weights of the earlier version are gone; no row adds to a total.
- The three polygenic scores of the earlier version are gone. They placed each reader on a percentile of
  "intelligence", which they explain only a few percent of, and two of them disagreed with each other for the
  same person.

## How the rows were chosen, for anyone checking the module's work

- **Which rows hold which letter.** A: genome-wide significant and repeated in an independent sample (2 rows). B: genome-wide
  significant in one scan, with no independent repeat yet (22 rows). E: a candidate-gene finding pooled over several samples
  whose authors report how little it explains (1 row). N and U, tested and found nothing or never measured, are not released.
- **Effect alleles are not re-oriented.** The effect allele is exactly the one the paper prints. Re-orienting by an
  Ensembl frequency would fill a value from the same source that `curate check alleles` checks it against.
- **The dropped rows** are kept in `rows/` with `verdict: dropped` and the reason, so the old version's claims can
  be checked against what replaced them.
- **The earlier version** was `antonkulaga/cognitive_intelligence` 2.0.4, pulled and frozen in `seed/` with
  `PULL.json` recording where it came from. The registry has since recompiled it twice on its own as the format
  moved, as 2.0.5 and 2.0.6, with the authored rows unchanged.
