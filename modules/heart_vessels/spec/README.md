# Heart and vessels, version 0.1.4

A module about blood pressure: the upper number of a reading, the lower number, and the gap between them. Each row
says which version of a DNA spot went, on average, with a slightly higher or lower reading among the participants of
one very large study. **Every effect here is tiny.** The largest moves a reading by about a third of a millimetre of
mercury per copy, while a reading itself changes by more than that from one minute to the next. Nothing in this
module tells a person what their blood pressure is or will be. Not a diagnosis. A blood pressure cuff tells a reader
where they stand in a minute, and weight, salt, alcohol and exercise move blood pressure far more than any spot
listed here.

This module reports blood pressure only for now. Its plan also covers heart rhythm, the heart
muscle and its valves, and the blood vessels; those sections wait for their studies to be read, and will arrive in
later versions.

Curated in just-dna-curation from `modules/heart_vessels/`: what the module reports and what counts as evidence are
in its `REQUIREMENTS.md`, each variant's reading in `rows/`, the order of work in `PROGRESS.md`.

## What each trait is

Each entry says what the section is, which study the rows come from, and the main limit. The report lists one section
per entry.

- **Blood pressure: the upper number:** the higher of the two numbers in a reading, the pressure in the arteries
  while the heart squeezes. The rows come from a study of up to 1,028,980 people of European ancestry, which found
  113 places in the DNA not reported before; 40 of them are listed here, where this number is the one they are most clearly linked to.
- **Blood pressure: the lower number:** the lower of the two numbers, the pressure between beats while the heart
  rests. From the same study; 42 of its new places are listed here.
- **Blood pressure: the gap between the two numbers:** the upper number minus the lower one. A wider gap usually
  means stiffer arteries, which is common with age. From the same study; 31 of its new places are listed here.

The study ran no separate replication of its own, so every row rests on that one study, and the module grades all
of them as single-study findings. A spot that also moves one of the other two numbers is listed once, under the number
it is most clearly linked to, and its row says which other number it touches.

Everyone in that study was of European ancestry. The authors also compared their new spots in about 145,000 Japanese people and in
83,890 people of African ancestry: 70 % and 66 % of them pointed the same way. They give no such result for each single spot.

## How heritable is it

One row per report section. **Genes overall** (twin or family studies) says how much of the differences between people
comes from genes at all. **Share explained by common DNA spots** says how much of it spots like the ones in this
module can see. Both figures describe differences across a population: neither says how much one spot, or this
module, tells about one person. "Not yet found" means no estimate has been published, or none has been read yet, for
that exact measure: it never means that no DNA spots were found.

| Report section | Genes overall (twin or family studies) | Share explained by common DNA spots | What it means |
|---|---|---|---|
| Blood pressure: the upper number | 44 to 57 % (daytime readings worn on the arm, in 535 twins and 257 of their siblings) | 17.4 % (10,210 Dutch adults) | Moderate: about half of the differences between people in this number come from genes |
| Blood pressure: the lower number | 46 to 63 % (the same twins and siblings) | 18.8 % (the same adults) | Moderate to high |
| Blood pressure: the gap between the two numbers | 50 to 64 % (534 pairs of twins about fifteen years old; the study's summary says only that the figure lies between these two) | 16.1 % (the same adults) | Moderate to high, in young people |

The first column is about everything inherited, the second about all common spots together. Neither is the share that the 113 spots of
this module explain: in the same 10,210 people that was less than a tenth of one percent for each number.

## What changed in 0.1.4

- **The share explained by common DNA spots has figures now,** between 16 and 19 %. Version 0.1.2 said that none had been found, and the
  module's own source prints them.
- **Every result says how the new spots compared in Japanese people and in people of African ancestry.**
- The evidence letter is explained in plain words.
- No spot was added or removed, and no figure or direction changed.

Version 0.1.3 was made by the registry itself when its file format changed. It has the same content as 0.1.2.

## What changed in 0.1.2

- **The gap between the two numbers now has a heritability figure,** 50 to 64 %, from a study of young twins. It is a range because
  only the summary of that study has been read here, and the summary gives the range and not the exact figure.
- The module says that its spots come from a very large study, and no longer from the largest one.
- No spot was added or removed, and no result changed.

## What changed in 0.1.1

- **The rows on the gap between the two numbers now say that it is a gap.** Their headlines read "Pressure gap", and the texts
  say "wider" or "narrower". Before, they said "pulse pressure" and "a reading higher", which could be taken for something else.
- Nine spots that the study also links to a second number now name it in their text.
- At two spots, rs12134085 and rs56312513, the groups in the study agreed on the direction and not on the size. The text says so.
- The study details give the number of people read at each spot, not only the largest number in the study.
- No spot was added or removed, and no study's figure changed.

## What changed in 0.1.0

The first release: 113 places in the DNA, in three sections, from one study, and two small polygenic scores, one for each
number of a reading. A polygenic score adds up many spots into one number and places a person within a reference group.
It is for research only: a cuff measures the pressure itself.

| What it adds up | Score | Spots it reads | Tested in |
|---|---|---:|---|
| The upper number | PGS003075 (Ma 2022) | 16,283 | 23,072 people of European ancestry |
| The lower number | PGS002895 (Ma 2022) | 15,687 | 23,074 people of European ancestry |

**Both scores are weak.** Each explains about 2 % of the differences between people in its number (PGS Catalog), so most of
what moves a reading lies outside it. Both were built in UK Biobank, then adjusted in a hospital group in Michigan and tested in
the same number of people there. If those were the same people, the scores may do less well elsewhere.

A score is shown only when at least half of its spots can be read. Both were built and tested in people of European
ancestry only, so they say less about anyone else. The gap between the two numbers has no score here.

## How the rows were chosen, for anyone checking the module's work

- **Source.** Keaton 2024 (PMID 38689001), the main-text Tables 1 to 3: the 113 loci the paper reports as new,
  each under the trait it calls primary. The 1,723 signals it reports as known (Supplementary Table 4) wait for a
  later version.
- **Tiers.** The letter says how well a spot's link to blood pressure is supported, never how large its effect is. **B**: found in
  one very large study, which did not test its spots again in a separate group of people. Every result in this module has the letter B.
- **Stricter line.** The flag `stricter_threshold` marks the spots that also clear the paper's own stricter line for a
  single-stage study.
- **Effect alleles are not re-oriented.** The effect allele is exactly the one the paper prints. Re-orienting by an
  Ensembl frequency would fill a value from the same source that `curate check alleles` checks it against.
- **Strand.** Five A/T or C/G spots at a frequency near one half carry `strand_unconfirmed`: for them, a reader with
  two copies of one letter is told the study's letters cannot be lined up with theirs, and is given no result.
- **Sample size.** "Up to 1,028,980 people" is the study's largest effective sample size; each spot's own is smaller.
