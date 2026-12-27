# How the intelligence scores are checked on people who published their genome, decided before any score is summed

Written 2026-12-27, before any score of `cognitive_intelligence` was computed for any person. It answers Anton's
question of 2026-12-25: "are there public genomes with IQ to actually validate some of the scores on real?"

**What the check can say, and what it cannot.** It asks one thing of each polygenic score in
`modules/cognitive_intelligence/spec/pgs.csv`: among people who typed their schooling or an IQ into openSNP, does a
higher score go with more schooling, or a higher typed IQ? Its answers are "points the right way", "points the wrong
way" and "we could not tell". It does not rank the scores, and it does not measure how much of anything a score
explains. No person and no figure of it enters a module's text (D43). The result is written to
`docs/SCORES_RESULT.md`.

**The likely answer is "we could not tell", and that is said now.** Each score is graded Low by just-prs and
explains a few percent of a reasoning test in the groups it was tested on. With about 160 people a rank correlation
under about 0.22 is not told from zero four times in five. The check is still worth one read, because "points the
wrong way" would be a finding about a score we publish.

## The people

- openSNP's final dump, read from the folder `$CURATION_OPENSNP` names, and the genotype files that the colour
  model's first two steps already prepared: one file per person, duplicates of one person collapsed, families found
  by kinship. Nothing of that is done again.
- **Only the group the scores were built in is tested.** Both scores were built and tested in people of European
  ancestry, so the read is made among people whom the colour model's ancestry step placed in the European group.
  Every other group is counted and, under 30 people, said as untested.
- The people held out for the colour model are used here like anyone else. That split belonged to another question.

## What people said, and how it is classed

The classes are fixed here, from the answers as typed, before any genotype is read for this check.

**Schooling, the first target.** Two columns, "Academic degree" and "Highest Education", lower-cased, classed 1 to 5:

| Class | What it means | Answers that fall in it |
|---|---|---|
| 1 | secondary school or a trade | high school, highschool diploma, got ged, vocational school, tech/trade school, no |
| 2 | some college, or a two-year degree | some university, some college- no degree, any answer naming an associate degree, a.s |
| 3 | a first degree | bachelors, bachelor's degree, ba, ba cum laude, an answer opening with "bachelor", some graduate school, graduate, some courses beyond, licenciate degree, incomplete higher education |
| 4 | a master's or professional degree | ma, ms, masters degree, graduate diploma, jd, md |
| 5 | a doctorate | phd, dd |

- **Left out, and counted:** "college" (it does not say whether a degree was finished), "multiple", "gymnasium,
  degree", "still in college", and any answer not in the table. An answer this table did not foresee is left out,
  never classed after the scores are seen.
- Where a person answered both columns and the classes differ, the higher one is taken.
- A person younger than 25 on the day of the dump, by the date of birth they gave, is left out: their schooling may
  not be finished. A person who gave no date of birth stays in.

**A typed IQ, the second target.** The column "IQ". An answer counts where it holds exactly one number between 70
and 200, with or without the name of a test after it. A range, "don't know", a genotype and any other words are left
out. These are numbers people typed about themselves, their median is near 138, and nothing says which test or when.
So this target is read and reported, and it is never the reason for a verdict that schooling does not support.

## The scores

- Each score's file is the PGS Catalog's harmonised file on GRCh37, fetched once and kept with the run. GRCh37 is
  the assembly the prepared genotype files and the reference panel stand on. (This line first said GRCh38; corrected
  the same day, before any file was fetched.)
- A place counts for a score only where the effect allele and the other allele of the score's file are the two
  alleles the filled data hold there. A place where they are not is left out and counted, never turned.
- Places a person's file does not hold are filled in from the reference panel by the colour model's own step
  (`scripts/colour_model/fill.py`), over the whole genome, keeping the places of these scores. A filled place counts
  where the estimated accuracy of the filling is 0.3 or more in every group of files; below it in any group, the place
  is left out for everyone, so that every person's score adds up the same places.
- A person's score is the sum of weight times copies of the effect allele over the places that count. A score is
  read only where the places that count reach the share of its file's lines that `match_rate_floor` in `spec/pgs.csv`
  names, which is one half for both scores. Below it the score is not read and its verdict is "unknown".
- Before the read, each score is adjusted for ten ancestry components, sex and year of birth by an ordinary
  regression within the European group, and what is left over is the score that is read. The components are each
  person's place on the reference panel's first ten, as the colour model's ancestry step computes them. A person who
  gave no year of birth, or whose sex the table does not state, takes the group's mean there and a marker of its own.

## The read

One read, on one day. Nothing is computed against a target before it, and nothing is rerun after it with another
rule.

- **The measure** is the rank correlation (Spearman's) between the adjusted score and the target.
- **Its interval** is the 95 % percentile interval of 10,000 draws of whole families, as in the colour model.
- **Points the right way:** the interval lies wholly above zero. **Points the wrong way:** wholly below zero.
  **We could not tell:** it holds zero.
- **Too few to read:** under 100 people with a score and a schooling class, or under 50 with a score and a typed
  IQ. Then that target is not read at all and says so.
- Two scores and two targets make four readings, and no correction is made for that. All four are reported.
  Schooling decides the verdict.

## A check that the method can see anything at all

A method that answers "could not tell" must first be shown able to answer "points the right way". So the same
people, the same filling and the same code read one score that is known to work: **PGS002991, a height score that
just-prs grades High**, the highest-graded height score under 100,000 places in `index/prs_grades.csv` on the day
this was written, against the column "Height".

- A height answer counts where it gives one height in centimetres, metres, or feet and inches, between 140 and
  210 cm after conversion. Anything else is left out and counted.
- The height score is adjusted as the others are, and height itself is adjusted for sex before the read, because men
  are taller and a score cannot know that. It takes the same floor of one half.
- **If the height score does not point the right way, every verdict on the intelligence scores is "unknown":** the
  method was then not shown to see a score that works, and "could not tell" would mean nothing.

## What is published with the result

The number of people at each step and why each was left out; the share of each score's places that counted; the
correlation and interval for each reading; the height check; and, in the first lines, the verdict in words. Where
the answer is "we could not tell", it says that, and never "no effect" or "equal".

## What would change this document

Only a fault found before the read, written here with its date and reason, as the colour model's rules were amended.
After the read nothing here is changed.

## Amended 2026-12-27, before any score was summed and before any file was filled

Read against what the colour model's run actually holds, and each change is above in its place.

- **The people are the 1,684 of the colour model's design**, because only they have prepared files: people who gave an
  eye or hair colour. Of them, 199 in the European group gave any schooling answer, 86 any IQ answer and 877 any
  height, counted from the answers alone. So the first paragraph's "about 250" became "about 160". Preparing the files
  of the other people who gave their schooling would be a second set and a second read, never pooled into this one.
- **One set of places for everyone.** The first wording left a place out group by group, which would give people
  with different chips different sums and make a chip look like a trait.
- **The floor is the module's own**, one half, for the height score too. "Nine tenths where it names none" would have
  held the control to a stricter rule than the scores it vouches for.
- **Height is adjusted for sex**, which the first wording forgot.
