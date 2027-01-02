# Sleep, rhythm and quirks, version 1.0.22

A curiosity module: common DNA variants associated with everyday traits of sleep, timing and small oddities. Each
row says whether a person's version of a spot went, on average, with a little more or a little less of a trait in a
large study's participants, and how strong the evidence is. **Every effect is small**: no single variant says
anything useful about one person, and habits, health and chance matter far more. Insomnia and restless legs are
health complaints; a doctor assesses them, not a DNA file. Not a diagnosis.

Curated in just-dna-curation from `modules/sleep_rhythm_quirks/`: what the module reports and what counts as
evidence are in its `REQUIREMENTS.md`, each variant's reading in `rows/`, the order of work in `PROGRESS.md`. A new
module: no earlier version, no seed. 1.0.0 was built and reviewed on two genomes, never published; 1.0.1
carried the review's text fixes (gene labels, strand and chrX wording, tier priorities); 1.0.2 names the trait in
every heterozygote headline and gives each line its trait as `category`, by which a report can group the rows. 1.0.2
was the first published version (test registry); 1.0.3 says that rs113851554's insomnia link largely reflects
restless legs, with a small residual (Zimmerman 2026, PMID 42186847), and is built with just-dna 0.11. 1.0.4 gives
real values in every label and conclusion: the effect allele, its copy count and the study's per-copy value, and the
anchor's P, in place of "in between" headlines. 1.0.5 is the test registry's own format-0.11 recompile of
1.0.4, content unchanged. 1.0.6 names the trait and a plain unit in every headline (`Napping: 1 A (+0.021
points/copy)`, `Insomnia: 1 G (OR 1.05/copy)`), a genotype with no copy of the effect allele reads `0 A copies`, and each
study line carries its effect unit; same variants, values and tiers. 1.0.7 says the direction in every headline (`Higher odds: 1 G (OR 1.05)`,
`Lower odds`, `More napping`), with the endpoint in the category; handedness is split into left-handedness and
ambidexterity. Where the paper states no dosage model (insomnia, handedness, restless legs; 121 variants) the row says so
and makes no per-copy claim; same variants and values. For insomnia and handedness that was our mistake, corrected in 1.0.21.

## What changed in 1.0.22

- **Two tables for the reader.** "How common is it" says how many people have insomnia, restless legs or the habit of napping, or write
  with the left hand, each with the people it was counted in and its source. "What the evidence letters mean" gives one plain sentence for each letter
  printed beside a result; it replaces the shorter note on letters that stood here.
- **The 108 left-handedness texts say more plainly where their figure comes from.** The multiple of the odds for each copy comes from the participants of the
  company 23andMe alone, and the strength of the result was measured across all the studies together. Both were said before, in a longer sentence.
- Same variants, figures, headlines and letters as 1.0.21.

## What changed in 1.0.21

- **The figures for insomnia, for left-handedness and for using both hands are for each copy, and now say so,** in the headlines and in the texts. This concerns 56 insomnia spots and
  40 handedness spots. Both studies state that they counted copies. Earlier versions of this module said that they do not say so, which was wrong.
- **The restless legs headlines no longer seem to give one copy and two copies the same figure.** At 24 spots they now give it to the version, as in
  "Restless legs: T version ×1.06 odds", because we could not find out how two copies compare with one. At rs113851554 the figure is for each copy, and the headline says so.
- No spot, figure or direction of a result changed. Version 1.0.19 is 1.0.18, rebuilt by the registry with the same content. Version 1.0.20 was a test version and was not
  released: the study lines of three insomnia spots lacked their unit.

## What changed in 1.0.18

- **Two results at spots on the X chromosome no longer count copies wrongly for men.** Two equal letters in a person's file mean two copies with two X chromosomes and one copy with
  one X, as most men have. Earlier versions told everyone "two copies". The spots are
  rs4898322 and rs764935655.
- No spot, figure or direction of a result changed.

## What changed in 1.0.17

- **Twenty-three spots now count their less common version.** The version counted before is on 88 % or more of chromosomes, so nearly everyone read,
  for example, "Slower walking: 2 A copies". The figures are the same, told from the other version, and each text says that most
  people carry two copies of the common one.
- Ninety-three spots on walking pace, keeping time to a beat and reaction time name their less common version. Before, the text said that
  the study does not say which it is.
- No spot was added or removed.

Version 1.0.16 was made by the registry itself when its file format changed. It has the same content as 1.0.15.

## What changed in 1.0.15

- **The number of people asked about insomnia is right now.** Version 1.0.14 said about 238,000 people. About 453,000 were asked, and the
  238,000 are those who answered either "usually" or "never or rarely".
- No spot was added or removed, and no result changed.

## What changed in 1.0.14

- **Three sentences about the studies were wrong and are corrected.** The insomnia comparison covers about 238,000 people,
  129,270 of them with frequent insomnia; the module gave the first number as people who have it. The evidence letter C no longer
  says that such a spot may be chance, because an earlier study had found each of them clearly. The module no longer
  calls its sources the largest studies, because larger ones now exist for restless legs and for insomnia.
- The unit of five reaction-time spots says "how much their reaction times vary", so that a plus does not read as steadier.
- One leftover sentence is gone from the text of rs10984506.
- No figure, direction or headline changed.

## What changed in 1.0.13

- **A text now speaks of the same version as its headline.** In 103 spots the headline counted one version and the
  text described the other, so a reader had to turn one round. Both were true; now they agree.
- The units of napping, walking pace and reaction time read as words after a figure, for example "steps on a
  three-step scale of daytime napping (never or rarely to usually)".
- No figure, direction or headline changed.

## What changed in 1.0.12

**Twenty-two spots no longer give a result that your file cannot settle.** At these spots the two versions are letters that
mirror each other on the two strands of DNA (A and T, or C and G), and both versions are common. A file can name either one,
so two copies of the same letter cannot be matched to the version the study counted. 1.0.11 still counted copies in the
headline there, and mentioned the doubt only in the text. The headline now says "cannot be matched", and the text says that
the result means nothing for you. Someone with one of each letter keeps their result, because it reads the same on either
strand. The spots are in napping, insomnia, restless legs, walking pace, keeping time and left-handedness.

Every other result, and every study's figure, is the same as in 1.0.11.

## What changed in 1.0.11

Versions 1.0.9 and 1.0.10 in production are the registry's own recompiles of 1.0.8 to newer formats, with its content unchanged. 1.0.11 carries these changes:

- **Each section says who did the measuring.** Seven of the eight traits are people describing themselves (how often
  they nap, which hand they write with), so the section names now say so; only reaction time was a test someone gave.
- Each section's description opens with a full sentence saying what the trait is.
- **Headlines give the direction and the number of copies**, never a raw figure on a made-up scale. The napping and
  walking figures stay in each result's text, in the words it already used; reaction-time headlines now count the copies.
- The section on keeping a beat is called "Keeping time", which is what its headlines say.
- The heritability notes and the study notes are written in plain words rather than a curator's shorthand.
- Same variants and tiers as 1.0.8.

## What changed in 1.0.8

- **Odds in words.** Headlines and texts write an odds ratio as its multiple ("Higher odds: 1 G, 1.05×"), never "OR".
- Where a study states no dosage model (insomnia, handedness, restless legs), the text now says the study did not say how
  the effect depends on the number of copies. Same variants, values and tiers as 1.0.7.

## What it holds

Each trait's rows are the genome-wide significant independent lead variants (P < 5e-8) of one large study of that
trait, read from the study's own tables. Some leads are left out; for napping, 9 of the 123:

| Trait | Source study | Variants | A | B | C |
|---|---|---:|---:|---:|---:|
| daytime napping | Dashti 2021, PMID 33568662 | 114 | 87 | 27 | |
| insomnia symptoms | Lane 2019, PMID 30804566 | 56 | 13 | 43 | |
| restless legs | Didriksen 2020, PMID 33239738 | 25 | 3 | 14 | 8 |
| walking pace | Timmins 2020, PMID 33128006 | 75 | | 75 | |
| musical beat synchronization | Niarchou 2022, PMID 35710621 | 70 | | 70 | |
| left-handedness, ambidexterity | Cuellar-Partida 2021, PMID 32989287 | 40 | | 40 | |
| reaction time variability | Wootton 2023, PMID 37864076 | 5 | | 5 | |
| all | | 385 | 103 | 274 | 8 |

| Tier | Holds when |
|---|---|
| A | a lead of the source study that replicated: in its own independent replication sample, or genome-wide significant in a later study of the trait with an independent sample, same allele and direction |
| B | a lead of the source study, genome-wide significant there only (the later studies searched found no independent genome-wide significant replication) |
| C | not genome-wide significant for the trait (a suggestive lead the study lists) |

Left out (REQUIREMENTS, Decisions): REM sleep behaviour disorder (offered to brain_ageing), bitter taste (the taste
module), the Ebbinghaus illusion (its one study is paywalled; https://github.com/longevity-genie/desk/issues/117's default).

## What each section is

The report lists one section per entry below. Every effect is small; none of these says anything useful about one person.

- **Napping: how often people said they nap during the day:** This section is about how often people say they nap
  during the day, answered on a three-step scale (never or rarely, sometimes, usually) by about 453,000 participants of
  the UK Biobank study (Dashti 2021). A step on that scale is not a number of naps or days per week.
- **Insomnia: trouble sleeping, as people described it themselves:** This section is about frequent trouble falling
  asleep or waking in the night. About 453,000 UK Biobank participants were asked. The study compared the 129,270
  who usually have it with the 108,357 who never or rarely do, and left out those who answered "sometimes" (Lane 2019).
  Twelve of the spots are for any trouble sleeping, usual or only sometimes, in all 453,000 people; their texts say so.
  Insomnia itself is a health complaint that a doctor assesses.
- **Restless legs: an urge to move the legs, from a diagnosis or a questionnaire:** This section is about an urge to
  move the legs, mostly in the evening or at night, studied in about 481,000 people, 10,257 of them with restless legs
  syndrome (Didriksen 2020). A doctor diagnoses the syndrome.
- **Walking pace: how fast people said they usually walk:** This section is about whether people describe their usual
  walking pace as slow, steady or brisk, in about 451,000 UK Biobank participants (Timmins 2020). A step on that scale is
  not a measured speed.
- **Keeping time: whether people said they can keep a beat:** This section is about answering yes to "Can you clap
  in time with a musical beat?", asked of about 607,000 customers of the 23andMe testing company (Niarchou 2022).
- **Left-handedness: which hand people said they write with:** This section is about being left-handed rather than
  right-handed, as people reported it (Cuellar-Partida 2021).
- **Using both hands equally well, as people described it:** This section is about saying you can use either hand
  equally well, as people reported it in the study of handedness described under left-handedness (Cuellar-Partida
  2021).
- **Reaction time: how steady a person was on a short timed test:** This section is about how much a person's reaction
  times vary from one try to the next on a simple computer task, in about 404,000 UK Biobank participants (Wootton
  2023). It is the spread of the times, not the average speed.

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
| Insomnia: trouble sleeping, as people described it themselves | 22 to 25 % (family studies, which the insomnia study quotes rather than measures) | about 17 % (an earlier reading of UK Biobank, which the insomnia study quotes) | Low to moderate |
| Left-handedness: which hand people said they write with | about 26 % (thirty-five twin studies read together, as the handedness study quotes them) | 3 to 6 % | Low |
| Keeping time: whether people said they can keep a beat | not yet found | 13 to 16 % (a share of the underlying tendency, which depends on how common the trait is taken to be) | Low to moderate |
| Walking pace: how fast people said they usually walk | not yet found | about 13 % (about 9 % once body weight is taken into account) | Low to moderate |
| Napping: how often people said they nap during the day | about 65 % (a twin study, which the napping study quotes rather than measures) | about 12 % | Low to moderate |
| Restless legs: an urge to move the legs, from a diagnosis or a questionnaire | about 54 % (British adult twins who described their own symptoms; the range of uncertainty runs from 44 to 63 %) | not yet found | Moderate (genes overall; common spots not yet found) |
| Reaction time: how steady a person was on a short timed test | 28 to 50 % (twins) | about 3 % | Low |
| Using both hands equally well, as people described it | not yet found | 12 to 15 % (a share of the underlying tendency, from two methods) | Low to moderate |

## How common is it

How many people have each trait or complaint at all, so that "higher odds" means something. Each figure is for the people named beside it, and it may
differ where you live. Do not multiply a percentage here by the odds of a DNA spot: the answer would be wrong. Keeping time, reaction time, using both
hands equally well and walking pace have no line: no figure for those exact measures has been read yet.

| Report section | How common | Population | Source |
|---|---|---|---|
| Insomnia: trouble sleeping, as people described it themselves | about 12 in 100 by interview, 16 in 100 by their own answers | adults, 47 studies | PMID 40369835 |
| Left-handedness: which hand people said they write with | about 11 in 100 | worldwide | PMID 32237881 |
| Restless legs: an urge to move the legs, from a diagnosis or a questionnaire | about 5 in 100 women and 3 in 100 men | adults, 33 countries | PMID 36600470 |
| Napping: how often people said they nap during the day | about 5 in 100 nap usually and 38 in 100 sometimes | 452,633 British adults of European ancestry, aged 40 to 69 when asked | PMID 33568662 |

## What the evidence letters mean

The letter says how well a result is supported, never how large its effect is.

| Letter | What it means |
|---|---|
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. |
| B | Found in one very large study, at the strict standard such studies use, and not yet confirmed in a separate group of people. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |

## No weights

The module carries **no per-variant weights** (its vocabulary's one scale is `none`): each row shows the direction of
its trait association and its evidence tier. The traits are separate, and summing small, correlated effects into a
number would read as a score it is not.

## Reading the rows

- Effect sizes are as each study reports them: an odds ratio per allele for a yes/no trait (insomnia, restless legs,
  beat synchronization, handedness), a beta on the study's scale otherwise; `effect_allele` names the allele it is for.
- A strand-ambiguous pair (A/T, C/G) near a frequency of 0.5 carries `strand_unconfirmed` (22 variants): a genotype
  file may name the two versions the other way round, so two of the same letter read "cannot be matched" and show no effect.
- A variant leading two of the module's traits carries `locus_overlap:` (2); one also in another just-dna module
  carries `also_in:` (11: Big Five, lipid metabolism, VO2max).
- The gene named is a label for the spot (the paper's, else Ensembl VEP 116; where that is a pseudogene or an
  unnamed transcript, the nearest protein-coding gene), never a causal claim.
- Tier sets each row's `priority`: A high, B medium, C low.
- Ancestry: every source study is of European-ancestry participants, mostly UK Biobank and 23andMe, which recur across
  traits. Transfer to other populations is not established.

## Quotes, and what checked them

The 642 study rows quote 617 distinct lines (a few rows share one). All but one are a line of a table, the row of a lead
variant as its study prints it: 591 in a supplementary table, 25 in a main-text table (Didriksen 2020's Table 1). The
last is a sentence of Zimmerman 2026. `curate check quotes` located each in the
cached article or named supplement (`../quote_sources.csv`). The enricher's
literature pass, run on an early version, found none of the table lines: it reads an article's text and not its
supplements. That says how far the pass reaches, and not that the quotes are wrong. It was not run for this version.

Licences: six sources are CC BY. Two record none: Lane 2019 (an author manuscript in PMC, 171 quoted rows) and
Cuellar-Partida 2021 (not open access, 56 quoted supplement rows). The module declares CC-BY-4.0, and the module owner keeps it
with these quotes (2026-12-13, https://github.com/longevity-genie/desk/issues/114, option 1); the two papers' own
terms still apply to their text.

## Files

| Table | What it holds |
|---|---|
| `variants.csv` | 385 variants x 3 genotypes (1,155 lines) |
| `studies.csv` | 642 study rows, each with its table, verbatim quote and ancestry |
| `resolution.csv`, `literature.csv` | enricher-shaped and committed: coordinates and the citation checks travel with the module |

`verification.json` names the enricher and its version, and what it checked for this version.
