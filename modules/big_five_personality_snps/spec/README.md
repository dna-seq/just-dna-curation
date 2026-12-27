# Big Five Personality SNPs, version 3.2.20

Common DNA variants associated with the five broad personality traits (extraversion, agreeableness,
conscientiousness, neuroticism, openness to experience). Each row says whether a person's version of a spot was
linked to slightly higher or lower scores on a trait, compared with the other version, and how strong the evidence
is. **Every effect is tiny**: common variants together explain 4.8-9.3 % of the variance in a trait (Schwaba 2026),
and no single variant says anything useful about one person. Upbringing, life experience and chance matter far
more. Not a diagnosis, not a psychological assessment.

Curated in just-dna-curation from `modules/big_five_personality_snps/`: what the module reports and what counts as
evidence are in its `REQUIREMENTS.md`, each variant's reading in `rows/`, the order of work in `PROGRESS.md`.

## What each section is

The report lists one section per entry below. Every effect is tiny; none of these says anything useful about one person.

- **Neuroticism:** the tendency to feel worry, sadness, irritability or tension, measured by a personality questionnaire.
  Most spots come from Schwaba 2026 (up to 1.14 million people); some from earlier studies of the same trait. Each spot makes only a tiny difference.
- **Extraversion:** how outgoing, talkative and energetic a person is, by questionnaire. From Schwaba 2026 and earlier
  studies. Each spot makes only a tiny difference.
- **Conscientiousness:** how organised, careful and dependable a person is, by questionnaire. From Schwaba 2026.
  Each spot makes only a tiny difference.
- **Openness:** curiosity and openness to new ideas, art and experience, by questionnaire. From Schwaba 2026, except one
  spot, rs2146180, from an earlier study of 1,089 young Korean women that was not confirmed in a second group. Each spot makes only a tiny difference.
- **Agreeableness:** how trusting, kind and cooperative a person is, by questionnaire. From Schwaba 2026, which found the
  fewest spots for this trait. Each spot makes only a tiny difference.
- **Worry:** a single questionnaire item, not a full personality score. Each study asked one of two questions, whether
  people generally worry or whether they worry too long after an embarrassing experience. Each spot makes only a
  tiny difference.
- **Mood instability:** answering yes to a single questionnaire item on whether one's mood often goes up and down, in
  UK Biobank. Each spot makes only a tiny difference.
- **Wellbeing:** how people describe their own wellbeing: satisfaction with life, positive feelings, happiness or a sense
  of meaning in life, depending on the study. Each spot makes only a tiny difference.
- **Loneliness:** how often people say they feel lonely, from earlier studies of self-reported loneliness. Each spot makes only a
  tiny difference.

## How to read the evidence letter

- **Tiers.** The letter says how well a spot's link to the trait is supported, never how large its effect is.
  **A**: found by the 2026 study of 600,000 to 1.1 million people, and reported before by an earlier study that
  shared some of its participants. **B**: found for the first time by the 2026 study. **C**: found by an earlier,
  smaller study of the trait or of a related mood trait, and not among the 2026 study's own leading spots.
  **U**: listed in a public catalogue for a study whose own table could not be read, so no direction is given.

## How heritable is it

One row per report section. **Genes overall** (twin or family studies) says how much of the differences between people
comes from genes at all. **Common DNA spots** says how much of it spots like the ones in this module can see. When that
share is low, most of what genes do for that trait lies outside spots like these. Both figures describe differences across a
population: neither says how much one spot, or this module, tells about one person. "Not yet found" means no published
figure has been read yet for that exact measure; a figure for a related measure is labelled "related:" and never stands in for it. Each figure is for the section's own trait. A few spots in a section also carry a study of another trait,
because they lead two traits at once; that other trait's figure is in its own section or module, never this one. Where a
section holds rows of more than one trait, its row names each.

| Report section | Genes overall (twin or family studies) | Common DNA spots | What it means |
|---|---|---|---|
| Neuroticism | about 41 % (twins, one study using a standard personality questionnaire) | about 8.3 % (the 2026 study; older, smaller studies gave 9 to 15 %) | Low to moderate |
| Worry | not yet found | not yet found | Unknown: no figure for worry alone; common variants explain 8-12% across all neuroticism items, worry among them |
| Mood instability | about 31 % (twins and their brothers and sisters, three countries, on a scale of quick, strong shifts of mood; most likely between 27 and 35 %) | about 9 % (UK Biobank) | Low to moderate |
| Wellbeing | about 36 % (twins and families, several studies pooled; most likely between 34 and 38 %) | 5 to 10 % (from genotyped unrelated people, as cited by Bartels 2015) | Low to moderate |
| Extraversion | about 53 % (twins, one study using a standard personality questionnaire) | about 9.3 % (the 2026 study) | Moderate |
| Loneliness | 37 to 55 % (twins, twin and family studies, as cited by Gao 2017) | 4.2 to 8.1 % (two of the large studies behind this section, of up to 452,302 and 511,280 people; an early study of 10,760 people aged 50 and over gave 14 to 27 %, far less certain) | Moderate |
| Conscientiousness | about 44 % (twins, one study using a standard personality questionnaire) | about 7.1 % (the 2026 study) | Low to moderate |
| Openness | about 61 % (twins, one study using a standard personality questionnaire) | about 7.4 % (the 2026 study) | Moderate |
| Agreeableness | about 41 % (twins, one study using a standard personality questionnaire) | about 4.8 % (the 2026 study) | Low to moderate |

## How common is it

How many people feel lonely, so that a result means something. Each figure is for the people named beside it, and it may differ where you
live. Do not multiply a percentage here by the effect of a DNA spot: the answer would be wrong. The other sections have no line, because
a score on a questionnaire is something that everyone has.

| Report section | How common | Population | Source |
|---|---|---|---|
| Loneliness | about 3 in 100 adults under 60 in northern Europe and 8 to 10 in eastern Europe; from age 60 about 5 and 21 | national surveys in Europe, one question on loneliness | PMID 35140066 |

## What changed in 3.2.20

- **Four results at spots on the X chromosome no longer count copies wrongly for men.** Two equal letters in a person's file mean two copies with two X chromosomes and one copy with
  one X, as most men have. Earlier versions told everyone "two copies". The spots are
  rs151765, rs5937809, rs5985963 and rs6633421.
- No spot, figure or direction of a result changed.

Versions 3.2.18 and 3.2.19 were test builds and were never released.

## What changed in 3.2.18

- **Mood instability now has a figure from twins,** about 31 %, where the table said "not yet found".
- A new table says how common loneliness is.
- The introduction of openness says that one of its spots comes from an earlier, small study.
- No spot, result or figure of a spot changed.

## What changed in 3.2.17

- **Common spots explain less of loneliness than this page said:** 4.2 to 8.1 %, from the two large studies behind the section.
  The earlier 14 to 27 % came from one small study.
- Six spots now say that most people carry two copies of the version they count.
- At 80 spots for mood, wellbeing, worry or loneliness, the texts say that the newest study did not measure those traits. Its silence
  says nothing for or against them. At 12 more, the texts say that it links the spot to a personality trait.
- Five spots give the newest study's real number of people for their trait: about 660,000 for extraversion and 612,000 for openness.
- At rs6481128, the study details now say what an added group found.
- No spot was added or removed, and no result changed its direction or size.

## What changed in 3.2.16

- **Fourteen results, 13 for neuroticism and one for worry, now say that one of their studies disagrees.** The table of Hill 2020 points the opposite way to the main
  study there, and it may name the two versions the other way round. Its lines no longer count as agreeing. The results keep the main
  study's direction.
- At rs74338595 one study line no longer names a version, because its paper does not say which one it counted.
- Four extraversion study lines say more carefully what the added groups showed.
- The share of neuroticism that common spots explain comes from the 2026 study now, as for the other four traits.
- No spot was added or removed.

Version 3.2.15 was made by the registry itself when its file format changed. It has the same content as 3.2.14.

## What changed in 3.2.14

- **Nine spots now give a direction.** They had evidence letter U, because the table of their study had not been read. It has been
  read since, so they have letter C and say which version went with higher or lower scores.
- **Four of these nine quoted the neuroticism part of a table for a result about wellbeing.** They now quote the wellbeing part.
- One spot, rs7554469, still has letter U.
- No spot was added or removed.

## What changed in 3.2.13

- **A text now speaks of the same version as its headline.** In 151 rows the headline counted one version and the text the
  other. Both were true, and now they agree.
- **The three scores say how weak they are**: each ranks a pair of people only a little better than a coin toss.
- **Four traits have a figure for common DNA spots**: extraversion, openness, conscientiousness and agreeableness, from
  about 4.8 to 9.3 %.
- Texts and study details are in plain words. They print no figure without a unit, and each section says that a single
  spot makes only a tiny difference.
- No spot was added or removed, and no result or direction changed.

## What changed in 3.2.12

- **Headlines give the direction and the number of copies.** They read "Lower neuroticism: 1 G" and no longer add a figure per
  copy, because the figure is on a study's own score scale and says little to a reader. It stays in the study details.
- **Sixty-seven spots no longer give a result that your file cannot settle.** Their two versions are letters that mirror each other
  on the two strands of DNA (A and T, or C and G), so two of the same letter cannot be matched to the version the study counted.
  The headline now says so. Someone with one of each letter keeps their result.
- At eleven other spots of that kind the warning is gone, because Europeans carry only the study's own two letters there.
- The texts no longer print P values.
- No spot was added or removed, and no effect or direction changed.

## What changed in 3.2.11

- **Three polygenic scores stay and eight are gone.** A polygenic score adds up many spots into one number and ranks a
  person within a reference group. The eight that left, six for neuroticism and two for happiness, are graded Low by our
  own score catalogue. The three that stay each read fewer than 10,000 spots:

  | What it ranks | Score | Spots it reads | Tested in |
  |---|---|---:|---|
  | Loneliness | PGS001091 | 660 | 66,472 people of European ancestry |
  | Feelings of worry or anxiety | PGS001021 | 9,747 | 65,798 people of European ancestry |
  | Worrying too long after an embarrassment | PGS001022 | 7,714 | 64,908 people of European ancestry |

  All three come from one study (Tanigawa 2022) and were built in people of European ancestry. On its own, each tells
  people who say yes to these questions from people who say no barely better than a coin toss: of 100 pairs of one who says
  yes and one who says no, the loneliness score ranks about 52 the right way and the two worry scores about 56 and 55, where
  chance gives 50 (PGS Catalog, Europeans). With age and sex added the figures are 58, 62 and 60.
- **The spot rs2146180 is now under Openness.** The entry for 3.2.8 said it had moved, but the results still showed it
  without a trait. It rests on one study of 1,089 women, and the same group did not find it again in 2,090 others.
- Five spots that another of our modules also reports now name it. The other 1,567 spots, what they show and how strong
  the evidence is are as in 3.2.8. The versions between were the registry's own recompiles and carried no change of ours.

## What changed in 3.2.8

- **Section names are the trait alone.** Worry, Mood instability, Wellbeing and Loneliness no longer carry "(earlier
  studies)". The one spot whose catalogue entry named no trait is now reported under Openness, because the paper's own
  table names it: the section that stood in for an unnamed trait is gone.
  These rows come from studies listed in the GWAS Catalog rather than the main personality studies; each row's text names
  its own study. Same variants, values and tiers as 3.2.7.

## What changed in 3.2.7

- **One wrong allele fixed.** rs4269101 listed A and T, but the two versions people carry are G and T, so carriers of G got
  no result. It now reads G/T, still without a direction.
- **rs1400867 has its source.** The study's own table was reached (Turley 2018, Supplementary Table 14): A goes with higher
  wellbeing scores. It moves from unverified (U) to tier C.
- **Strand cautions** corrected in the texts of eleven variants and added as flags on others whose two letters look alike
  from the other DNA strand.
- The module has a logo. Every other value is as in 3.2.6.

## What changed in 3.2.6

Headlines say the direction in words, a higher or lower study score of the row's trait, beside the number per copy. Wording
only, same values, variants and tiers as 3.2.5.

## What changed in 3.2.5

Measured headlines name their unit: `Neuroticism · 1 G (+0.0103 score/copy)`, a change in the study's trait score per
copy of the effect allele. The texts keep the caveat that the exact score scale differs between studies. Wording only,
same values, variants and tiers as 3.2.4.

## What changed in 3.2.4

Each row's category is its trait (Neuroticism, Extraversion, Conscientiousness, Openness, Agreeableness, and the
earlier studies' mood traits under their own names), so a report can show the trait beside each result. A genotype with
no copy of the effect allele reads `0 G copies`, its study estimate in the expanded text only, and each study line
carries its effect unit. Same values, variants and tiers as 3.2.3.

## What changed in 3.2.3

Every headline names its trait: `Neuroticism · 1 G (−0.0169 each)`, the reference genotype `Neuroticism · 0 G (reference)`, and direction-only and unverified rows under the trait's name too. The number is a beta per copy on that trait's scale as the source study measured it (questionnaires and units differ between studies), so numbers are comparable within one row, not across traits or studies. Same values, variants, tiers and texts as 3.2.1. (3.2.2 on the test registry is the registry's own format-0.11 recompile of 3.2.1, content unchanged, so this version is 3.2.3.)

## What changed in 3.2.1

Every label and text now counts the study's effect allele, the one the report highlights, with its own per-copy value and the other allele as the comparison; 3.2.0 sometimes counted the opposite allele in the label. Same values, variants and tiers.

## What changed in 3.2.0

Real values in every text: each label names the effect allele, how many copies a person carries and the study's per-copy value, and each conclusion gives the anchor study's P, in place of "in between" and "very slightly" headlines. Two sample sizes are said as what they are: rs72833342's 100,928 is a participation-weighted effective sample size, and rs13213152's 2.4 million are observations from overlapping samples. Same variants, tiers and sections as 3.1.0.

## What changed in 3.1.0 (two sections; every variant read)

The owner's call (2026-12-13): the five traits stay the module's core, and the earlier module's mood-related variants
(worry, mood instability, wellbeing, loneliness) become a separate group at the evidence their own studies support.
Every line now carries a `category`: "Big Five personality" (1,476 variants) or "Related mood traits (earlier
studies)" (92), by which a report shows them as two sections. The 24 variants 2.1.2 had left as written now have rows:
12 at tier C from their own studies' tables (8 mood, 4 extraversion from Lo 2017 Table 1) and 12 at a new tier **U**,
"source table unverified": the GWAS Catalog records a study for them, but the study's own table could not be reached
or does not name them, so they carry no direction and say so. No variant is at D.

## What changed in 3.0.1

The fixes from 3.0.0's run on two open genomes: rs7720482 dropped (the anchor's ID puts it on chromosome 1, Ensembl
116 maps the rsID to chromosome 5); tier A rows say the variant was reported before, in partly shared participants,
and tier B rows say it is new; a variant leading two traits names the second; strand-ambiguous rows say "possibly";
near 50 % the text says "slightly less (more) common". Built with just-dna 0.11, `resolution.csv` re-derived. 24
variants still carry 2.1.2's text (their source tables unreachable); the next version keeps the mood-related variants
as a separate group at the evidence their own studies support (the owner, 2026-12-13).

## What changed in 3.0.0 (a rework, not an update)

2.1.2 held 330 variants from the GWAS Catalog, almost all for neuroticism and related affective traits (worry, mood
instability, wellbeing, loneliness), 4 for extraversion and none for agreeableness, conscientiousness or openness. They
had been cut by two filters with no evidence behind them (protein-coding loci only, a normalised |weight| >= 1.0), and
weighted on a scale made by z-normalising betas of different units.

3.0.0 is built on the lead variants of Schwaba et al. 2026, *Nature*, PMID 42686911 (46 cohorts, 611k to 1.14M
people, Supplementary Tables 6-10), and re-reads every 2.1.2 variant against it or its own GWAS:

| Tier | Holds when | Variants |
|---|---|---:|
| A | a lead variant of Schwaba 2026 (P < 5e-8) its table marks Replicated (reported by an earlier GWAS; cohorts partly shared) | 433 |
| B | a lead variant of Schwaba 2026 its table marks Novel | 815 |
| C | genome-wide significant in its own earlier GWAS (a Big Five trait, or neuroticism's related mood traits), not a lead in the anchor | 308 |
| U | a 2.1.2 variant the GWAS Catalog records for a study whose own table could not be reached or does not name it; no direction (3.1.0) | 12 |

Lead variants by trait (a variant leading two traits counts in both): neuroticism 704, extraversion 258,
conscientiousness 131, openness 126, agreeableness 39. The tier C rows are the earlier module's neuroticism, worry,
mood instability, wellbeing and loneliness variants, each now citing its own study's table (Nagel 2018, two papers;
Luciano 2018; Baselmans 2019; others), and naming the anchor lead whose signal it sits in where the anchor lists it
(`in_lead_set:`). The earlier module's alleles were wrong for several variants and its orientation for others; each
fix is in the row. Every batch of rows went through a second model's review on a sample.

## No weights

The module carries **no per-variant weights** (its vocabulary's one scale is `none`): each row shows the direction
of the trait association and the evidence tier. Summing tiny, correlated, partly double-counted effects into a
number would read as a personality score it is not. An aggregate, where a reader wants one, comes from a published,
validated polygenic score (`pgs.csv`), computed by the consumer.

No line of this module carries a weight.

## Reading the rows

- Effect sizes are betas per allele on each trait's scale as the source study reports it; `effect_allele` names the
  allele the beta is for.
- A strand-ambiguous pair (A/T, C/G) whose orientation no reference record can confirm carries
  `strand_unconfirmed`; a genotype file may name the two versions the other way round, so two of the same letter
  read "cannot be matched".
- "Replicated" in the anchor means reported before, partly in the same cohorts, not independently confirmed.
- The gene named is a label for the spot (Ensembl VEP 116), never a causal claim.
- Ancestry: the anchor's lead variants come from its EUR-like, transancestry and (few) AFR-like analyses, the row
  saying which; the earlier GWAS are European-ancestry. Transfer to other populations is not established.

## Quotes, and what checked them

Of the module's 2,297 study lines, 2,291 carry a verbatim quote and 6 have none: for five the
paper could not be obtained, and for one its table, so they rest on the GWAS Catalog's record and say so. 2,273 of the quotes are lines of a supplementary table, and the others are in the article's main text.
`curate check quotes` located them in the cached article or named supplement (`../quote_sources.csv`). The
enricher's literature pass reads main text only, so it reports the supplement lines as not found. That is the reach of
the pass, not a fault of the quotes.

The anchor (Schwaba 2026) is licensed CC BY-NC-ND: its 1,257 quoted table lines are publisher text in this module,
which declares CC-BY-4.0. The module owner keeps CC-BY-4.0 with these quotes (2026-12-13,
https://github.com/longevity-genie/desk/issues/114, option 1); the anchor's own terms (CC BY-NC-ND) still apply to
its text, and a commercial distribution has to answer for those lines.

## Files

| Table | What it holds |
|---|---|
| `variants.csv` | 1,568 variants x 3 genotypes (4,704 lines) |
| `studies.csv` | 2,297 study rows, each with its table, verbatim quote and ancestry |
| `pgs.csv` | 3 published polygenic scores (loneliness, worry), built in people of European ancestry |
| `resolution.csv`, `literature.csv` | enricher-shaped and committed: coordinates and the citation checks travel with the module |
| `licensing.csv` | the sources and the terms each was used under |

`verification.json` names the enricher and its version, and what it checked for this version.
