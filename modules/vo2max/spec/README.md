# VO2max / athletic performance (version 3.0.7)

This module reads places in your DNA linked to cardiorespiratory fitness (VO2max, how much oxygen your body can use in
hard exercise), to how much fitness rises with training, and to being an endurance athlete.

Read it out of curiosity. All 160 fitness spots of the main study together explained about 1 % of the differences in
fitness between people in a second study. Training, age, sex and body composition matter far more. A 2026 review of 204
studies found this kind of evidence insufficient for spotting talent or planning training. Nothing here is a diagnosis.

## What each section is

The report lists one section per entry below.

- **Fitness level:** how much oxygen the body can use in hard exercise (its name in sport science is VO2max), estimated
  from a cycle test in 69,416 ordinary adults of the UK Biobank (Cai 2023), per kg of body weight without its fat. The 14 spots
  here passed the strict standard that large studies use.
- **Fitness level (weak evidence):** how much oxygen the body can use in hard exercise (VO2max), estimated from a cycle
  test in 69,416 adults of the UK Biobank. These 123 spots were chosen because they affect the heart rate at rest, not
  because they passed the strict standard for fitness itself. Each says so.
- **Response to training (weak evidence):** how much a person's oxygen use in hard exercise rose after a training
  programme, in HERITAGE, a family training study of about 470 people, and in smaller training studies. None is confirmed in a large independent group.
- **Athlete status:** being someone who competes in sport, from pooled studies that compared athletes with other
  people. Two spots, in the genes ACTN3 and PPARGC1A. This is weak evidence about any one person: the studies measured
  no oxygen use, and ACTN3 shows no link with endurance.

## How to read the evidence letter

- **Tiers.** The letter says how well a spot's link is supported, never how large its effect is. **B**: it passed the
  strict standard in one large study of fitness. **C**: it did not pass that standard for fitness, or it rests on small
  studies. **D**: contradicted, or tested again and not found.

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
| Response to training (weak evidence) | about 47 % (from families in a training study called HERITAGE, who all followed the same 20-week programme) | not yet found | Moderate for the gain itself. The spots in this section are weak evidence, and this figure does not make them stronger |
| Fitness level | about 72 % (from twin and sibling studies of children and young adults, pooled; fitness there is the most oxygen the body can use per minute at full effort, called VO2max, per kg of body weight, while the studies in this section count it per kg of body weight without its fat) | not yet found | High for fitness itself, from everything inherited. Together the 14 spots here explained about half of 1 % of the differences in fitness in a separate test group |
| Fitness level (weak evidence) | about 72 % (from twin and sibling studies of children and young adults, pooled; fitness there is the most oxygen the body can use per minute at full effort, called VO2max, per kg of body weight, while the studies in this section count it per kg of body weight without its fat) | not yet found | High for fitness itself. The spots in this section are weak evidence, and this figure does not make them stronger |
| Athlete status | about 66 % (from British women twins; an athlete there is someone who competed at county or national level) | not yet found | High for having been a competing athlete, from everything inherited. The two spots here are weak evidence |

## What changed in 3.0.7

- **Sixteen spots now count their less common version.** The version counted before is on 88 % or more of chromosomes, so nearly everyone
  read, for example, "Higher fitness: 2 C" (rs142556838). The figures are the same, told from the other version.
- **Two training results say more plainly what was found.** At rs17602729 (AMPD1) the headline says that the difference is unclear. At rs11715829 (ZIC4) it
  says who gained less.
- Some study details are in plainer words. No spot was added or removed.

Version 3.0.6 was made by the registry itself when its file format changed. It has the same content as 3.0.5.

## What changed in 3.0.5

- The heritability notes are written for a reader, and "high" is said of fitness itself and never of the weak spots. The
  evidence letters are explained above.
Versions 3.0.3 and 3.0.4 are the registry's own recompiles of 3.0.2, with its content unchanged.

- **At three spots the result was read the wrong way round, and it is now right.** If you read an earlier report, look at
  these again. Each is a place where some people's DNA lacks a few letters. The earlier versions took the shorter form for
  the ordinary one, so a person's file was matched to the wrong line or to none. At the first place, most people were told they carry no copy
  of a version that they in fact carry twice. The places are
  on chromosome 10 at 110,813,930 (before: rs770537744), chromosome 6 at 45,986,774 (rs765227758) and chromosome 14 at
  91,118,477 (rs769062995). The size of each effect and the studies behind it are unchanged.
- **Three headlines on training gain no longer print a group's average.** "Training gain: 22.4% on average" read as a
  person's own gain. They now read "Training gain: 1 A, weak evidence", and the average stays in the text.
- **Headlines give the direction and the number of copies.** They read "Higher fitness: 1 C" and no longer add a unit in ml of
  oxygen per minute per kg, which said little to a reader. The size is still shown under the headline, and its unit is in
  the study details.
- **One spot no longer gives a result that your file cannot settle.** Its two versions are letters that mirror each other on the
  two strands of DNA, so two of the same letter now read "cannot be matched".
- The headline of rs8192678 no longer shows its figure, because the study compared people with two copies against everyone else.
- The texts no longer print P values, and the study details say in plain words how each study was done.
- No spot was added or removed, and no effect changed.

## What changed in 3.0.2

- **The report's title says what the page is about.** It read "VO2max / Athletic Performance" and now reads "Fitness: oxygen use and training gains". A page title stands alone with nothing beside it to explain it, and VO2max is a term a reader meets on a running watch rather than on a page heading. The word is kept where it is explained: the module's description still says "fitness (VO2max)". A reader sees it: the program that builds the report used to carry its own list of module titles and prefer it, which held the old heading in place; that was changed so a module's own title wins, and a render on a real genome now shows the heading above.
- **No result changed.** All 456 are the same, in the same sections, with the same conclusions and the same wording: 0 added, 0 removed, and the list of studies is byte-identical to 3.0.1's.
- **Three results gained a cross-reference** to bones_joints_pain, a module that did not exist when 3.0.1 was built and that reports the same spot. These links are generated, not written by hand.
- The artifact's fingerprint moves, as it does on any rebuild, while every claim stays as it was. Its attestation reads `just-dna-enricher 0.11.0`, the same producer as 3.0.1's: the tool that builds a module carries its own libraries, whatever this repository's own environment is pinned at.

## What changed in 3.0.1

- **Odds in words.** Texts that gave an odds ratio as "OR 1.30" now say "1.30 times the odds". Same variants, values and
  tiers as 3.0.0.
- Rows also found in another module name it (`also_in:`), so a reader adding up modules sees where one spot is counted
  twice.

## What changed in 3.0.0

Every row was re-read against its source, and each claim rests on a verbatim quote of the paper.

- **Weak evidence is flagged.** 137 of the 152 variants carry `weak_evidence`: they are not genome-wide significant, or
  rest on one or a few small studies. Their texts say so in plain words.
- **No per-variant weights.** Nothing is summed into a score.
- **Real values.** Each fitness spot shows the study's effect per copy, in ml of oxygen per minute per kg of fat-free mass.
- **ACSL1 rs6552828 no longer counts against you.** It was the strongest training-response spot of HERITAGE, and it failed
  in all three groups that tested it again.
- **Six training-response rows name no better version.** The old module gave them hand-set weights; the paper shows the
  direction only in figures, or not at all.
- **Two wrong alleles fixed.** CAMTA1 rs884736 and DAAM1 rs1956197 listed a version Europeans do not carry, so most people
  got no result for them. They now read C/T.
- **The two APOE rows** follow the studies, which compared APOE types and not single spots.
- **ACTN3 and PPARGC1A** are labelled athlete status: their studies compare athletes with other people and measured no
  fitness. ACTN3 shows no link with endurance.

## What is in it

| Group | Tier | Variants | Source |
|---|---|---|---|
| Fitness leads | B | 14 | Cai 2023 (PMID 37400433), UK Biobank, 69,416 people |
| Spots found through resting heart rate | C, weak | 123 | the same study, chosen in the same people |
| Response to training | C, weak | 12 | Bouchard 2011 (PMID 21183627) and small training studies |
| ACSL1 rs6552828 | D, weak | 1 | Bouchard 2011: not confirmed in three cohorts |
| PPARGC1A rs8192678 | C, weak | 1 | meta-analyses, PMIDs 41574190 and 31938000 |
| ACTN3 rs1815739 | D | 1 | meta-analyses, PMIDs 40845214 and 38609671 |

The main study covers people of European ancestry only.

## Authors

Created by Olga Borysova; rebuilt by the module-rebuild agent (2026-11); curated from its sources by claude-opus-5-5
(2026-12-16).
