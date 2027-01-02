# Bones, joints and pain, version 0.1.11

A module about painful joints, long-lasting back pain, migraine, a squeezed nerve at the wrist, broken bones and
fingers that curl into the palm. Each row says which version of a DNA spot went, on average, with higher or
lower odds of a condition among the participants of a large study, and how strong the evidence for that is.
**Almost every effect here is small**, and nothing in this module predicts whether a person will get any of
these conditions. The strongest osteoarthritis spot changes the odds by about a fifth. Dupuytren's disease is
the exception: two rare spots there more than double the odds per copy, which is still far from telling one
person what will happen to them. Not a diagnosis. Weight, activity, injuries and age matter far more than any
spot listed here.

It reports eleven of the twelve conditions its plan covers, in fourteen sections,
because osteoarthritis is reported at the hip, at the knee and across all joints, and a broken bone is reported
at the forearm and at the hip as well as at any site. The twelfth, how likely a person is
to fall, is not in the module yet.

Some results name "the gene it most likely acts on". That is a prediction by Open Targets, a public database, from
everything known about the region. No experiment tested it, and it can be wrong.

Curated in just-dna-curation from `modules/bones_joints_pain/`: what the module reports and what counts as
evidence are in its `REQUIREMENTS.md`, each variant's reading in `rows/`, the order of work in `PROGRESS.md`.

## What each trait is

Each entry says what the condition is, which study the rows come from, and the main limit. The report lists one
section per entry.

- **Osteoarthritis in any joint: joint wear that brings pain and stiffness:** This section is about the common form of joint disease, in which the smooth cartilage covering the
  ends of the bones wears away and the joint becomes stiff and painful. The rows come from a study that
  pooled 87 datasets of several ancestry groups: up to 489,975 people with osteoarthritis at any joint and 1,472,094
  without. Each result gives the count for its own spot.
  Because that count pools every joint, a spot here may act at one joint and not at another.
- **Osteoarthritis of the hip: joint wear that brings pain and stiffness:** This section is about osteoarthritis counted only at the hip, in the same pooled study that is described under osteoarthritis in any joint. Hip osteoarthritis
  is the kind most often ending in a joint replacement.
- **Osteoarthritis of the knee: joint wear that brings pain and stiffness:** This section is about osteoarthritis counted only at the knee, in the same pooled study that is described under osteoarthritis in any joint. Carrying extra
  weight raises the risk at the knee more than at any other joint, and far more than a spot in this section does.
- **Long-lasting back pain:** This section is about back pain that has lasted three months or more. The rows come from a study of 553,601
  United States veterans, almost all of them men, of whom 294,723 had such pain. Back pain has many causes, most of them
  nothing to do with genes, and a doctor assesses new or worsening pain.
- **Carpal tunnel syndrome: a squeezed nerve at the wrist:** This section is about pressure on the nerve that passes through a narrow
  channel in the wrist, causing numbness, tingling and pain in the hand, often worst at night. The rows come from a
  study across Iceland, the United Kingdom, Denmark and Finland, in which 48,843 people had the condition. Repetitive
  hand work, pregnancy, diabetes and thyroid disease all raise the risk, and a doctor assesses numbness that persists.
- **Migraine headaches:** This section is about recurring headaches, often on one side and often with sickness or a dislike of light.
  Some people see flickering lights or blind spots first, which is called aura. The rows come from a study of
  873,341 people of European ancestry, of whom 102,084 had migraine. The results here are for migraine of
  any kind and do not say whether a spot acts in the kind with aura or the kind without.
- **Breaking a bone:** This section is about any bone broken at any site, as the records of a large volunteer study hold it. The rows
  come from a study of the UK Biobank in which 53,184 people had broken a bone and 373,661 had not, and each
  spot was then tested again in a separate cohort. The study also measured bone density, which this module does
  not report. A broken bone is mostly a matter of a fall, an injury, age and bone strength.
- **Pain in several places at once:** This section is about how many of seven body sites hurt — the head, the face, the neck or
  shoulder, the back, the stomach, the hip and the knee. The rows come from one study of 387,649 people in the
  UK Biobank, which had no second sample to test its signals in, so every row here says the evidence rests on
  that one cohort. The effect is counted in painful sites, and it is very small: a copy of one of these versions
  goes with between 0.014 and 0.049 of a site, so a whole extra painful place would take at least twenty copies.
- **Breaking a bone in the forearm:** This section is about a break of the radius, the ulna or the wrist, the commonest break of all
  and often the first one a person has. The rows come from a study of 50,471 people with such a break and 969,623
  without one, in five cohorts in Sweden, Norway, Estonia, Finland and the United Kingdom, which then
  tested every signal again in Iceland and in Denmark, so each row here passed that second test. A spot that
  leads both this section and the section on breaking any bone is kept here when the evidence for the forearm is the stronger,
  which is why the all-site section holds fewer rows than its source study reports. A forearm break usually
  follows a fall on an outstretched hand, and thin bones make it likelier.
- **How many health problems add up with age:** This section is about a count of how many of 49 health problems a person has, from
  symptoms and disabilities to diagnosed diseases, which is the usual way of measuring frailty. The rows come
  from a study of 164,610 people in the UK Biobank and 10,616 Swedish twins. The scan itself ran on that count
  after it had been stretched into a normal shape, which nobody can picture, so every row gives the plain
  figure instead: the effect on the count of problems out of 49. The largest is about 0.15 of one problem per
  copy, at the immune stretch of chromosome 6.
- **Breaking a hip:** This section is about a broken hip, the break that most often ends an older person's independence. The rows
  come from a study of 11,516 people with a broken hip and 723,838 without one, in five biobanks in Norway,
  Sweden, the United Kingdom, Estonia and Finland. Three further spots from that study were already rows here under another condition, so the hip finding is listed among those rows' studies instead of being repeated here and this section reports two
  variants of its own. One of the two, rs4142680, could be read in only three of the five biobanks, so its own result counts
  8,401 people with a broken hip. A broken hip follows a fall, and bone strength, balance and eyesight bear on it far more
  than any spot here.
- **A weak grip in later life:** This section is about a hand grip weak enough to count as weakness at 60 and over, measured with a
  gauge that the person squeezes. It is read as a sign of how the muscles are faring with age rather than as a
  disease of the hand. The rows come from a study of 256,523 people in that age group. A weak grip follows
  from illness, inactivity and age far more than from any spot here.
- **A finger that catches or locks:** This section is about a finger that sticks as it bends and then snaps straight, because the
  cord that moves it no longer slides freely through its sheath. The rows come from one study of the UK
  Biobank, in which 2,908 people had been treated for it and 436,579 had not; two of the five spots were
  confirmed in Finland and three were not. Diabetes and repeated gripping both raise the risk, and a hand
  surgeon treats a finger that locks.
- **Dupuytren's disease: fingers that slowly curl into the palm:** This section is about a thickening of the tissue just under the
  skin of the palm, which over years pulls one or more fingers towards the palm so that they will not
  straighten. The rows come from six studies read together, with 11,320 people who had the condition and 47,023
  who did not, all of European ancestry. Age, being male, diabetes, smoking and heavy drinking all bear on it,
  and a hand surgeon assesses a finger that no longer straightens.

## What the evidence letters mean

The letter says how well a result is supported. Only S also says that the effect is large.

| Letter | What it means |
|---|---|
| S | A strong effect that matters by itself, at least double the odds for each copy, and well confirmed. |
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. |
| B | Found in one very large study, at that study's own strict standard, and not yet confirmed in a separate group of people. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. No result in this module has this letter yet. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |

One spot here has the letter S. Where a second group was asked and did not confirm a result, or its results conflict, the text
says so. For 69 migraine spots a later study of American veterans also found a signal. It printed no direction, so nobody can
tell from it whether the two agree.

## How heritable is it

One row per report section. **Genes overall** (twin or family studies) says how much of the differences between
people comes from genes at all. **Share explained by common DNA spots** says how much of it spots like the ones in this
module can see. When that share is low, most of what genes do for that condition lies outside spots like these. Both
figures describe differences across a population: neither says how much one spot, or this module, tells about
one person. "Not yet found" means no estimate has been published, or none has been read yet, for that exact measure: it never means that no DNA spots were found.

| Report section | Genes overall (twin or family studies) | Share explained by common DNA spots | What it means |
|---|---|---|---|
| Osteoarthritis in any joint: joint wear that brings pain and stiffness | not yet found: the inherited share differs by joint, so no one figure stands for all | not yet found | Unknown: one twin study that measured several joints in the same women found the inherited share differs by joint, from 28 % at the hip to 68 % at the base of the thumb, and found little sign that the same genes act at all of them, so no single figure stands for all joints. Another, of 250 pairs of women, gives 54 % for a score that adds up X-rays of the hands and knees, without the hip |
| Osteoarthritis of the hip: joint wear that brings pain and stiffness | 15 to 40 % (twins, X-rays read in 992 women) | not yet found | Moderate (genes overall; no estimate for common spots) |
| Osteoarthritis of the knee: joint wear that brings pain and stiffness | 28 to 48 % (twins, the same women) | not yet found | Moderate (genes overall; no estimate for common spots) |
| Long-lasting back pain | 26 to 35 % (twins, for lasting pain in the lower back, or pain in the back and neck) | 6.6 to 9.3 % (measured apart in three ancestry groups) | Moderate overall: common spots account for 7 to 9 %, where twin studies find about 26 to 35 % from genes overall. Single studies spread widely, from 21 to 67 % |
| Migraine headaches | 40 to 60 % (twins and families) | 10.8 to 11.6 % | Moderate overall: common spots account for about 11 %, where twin studies find 40 to 60 % from genes overall |
| Carpal tunnel syndrome: a squeezed nerve at the wrist | 46 % (twins, in women) | 16 to 34 % (measured apart in three countries) | Moderate overall, and common spots see a good part of it |
| Breaking a bone | under 20 % (twins) | not yet found | Low |
| Pain in several places at once | about 50 % (twins, for lasting pain in many parts of the body) | 10.2 % | Moderate: about half for lasting widespread pain, the nearest measure to the number of painful places, and not the same one |
| Breaking a bone in the forearm | about 50 % (twins, quoted from earlier work) | not yet found | Moderate |
| How many health problems add up with age | 30 to 45 % (twins and families) | 11 % | Moderate overall: common spots account for 11 %, where family and twin work finds 30 to 45 % from genes overall |
| Breaking a hip | 48 % (twins; it falls steeply with age) | not yet found | Moderate to high in younger old age, and much lower after 79 |
| A weak grip in later life | 48 to 55 % (twins, measured on how strongly people grip, not on gripping weakly) | 4.4 % | Low, and what is known describes the strength of a grip rather than a weak one |
| A finger that catches or locks | not yet found | 0.8 % | Very low: common spots see almost none of it, and no twin study of this condition was found |
| Dupuytren's disease: fingers that slowly curl into the palm | 80 % (twins) | 67 % of what is inherited, not of the differences between people | High, and the highest in this module |

The hip and knee figures come from one twin study of 992 women whose joints were read from X-rays. They are twin
estimates of everything inherited, not the share these spots explain, and the two kinds of figure are not
comparable with each other.

## How common is it

How many people have or get each condition, so that "higher odds" means something. Each figure is for the people named beside it, and it may
differ where you live. "Have it now" and "get it in their lifetime" are different questions. Many of these conditions are common, so do
not multiply a percentage here by the odds of a DNA spot: the answer would be wrong. How many health problems add up with age has no line,
because everyone has some number of them.

| Report section | How common | Population | Source |
|---|---|---|---|
| Osteoarthritis in any joint: joint wear that brings pain and stiffness | about 29 in 100 have it now | adults in Spain, a doctor's diagnosis; neck and lower back count too | PMID 34625149 |
| Osteoarthritis of the hip: joint wear that brings pain and stiffness | about 25 in 100 get it by age 85 | people who live to 85, one county in North Carolina | PMID 20713163 |
| Osteoarthritis of the knee: joint wear that brings pain and stiffness | about 23 in 100 have it now | people aged 40 and over, 88 studies worldwide | PMID 34505846 |
| Long-lasting back pain | about 4 to 20 in 100 have it now | adults, nine studies that define it differently; about 25 in 100 at 60 and over in one Brazilian study | PMID 26487293 |
| Migraine headaches | 43 in 100 women and 18 in 100 men get it in their lifetime | households in the United States, by survey | PMID 18644028 |
| Carpal tunnel syndrome: a squeezed nerve at the wrist | about 4 in 100 have it now | people aged 25 to 74, southern Sweden | PMID 10411196 |
| Breaking a bone | 53 in 100 women and 21 in 100 men, from age 50 on | England and Wales, 1988 to 1998 | PMID 11728921 |
| Pain in several places at once | about 11 in 100 have it now | adults, 25 studies; for widespread pain, the nearest measure and not the same one | PMID 26270591 |
| Breaking a bone in the forearm | 22 in 100 women and 5 in 100 men, from age 45 on | Malmö, Sweden | PMID 11095169 |
| Breaking a hip | 12 in 100 women and 5 in 100 men, from age 50 on | Canada, 2007 to 2008; about twice that in Malmö, Sweden | PMID 21557096, PMID 11095169 |
| A weak grip in later life | almost half of people at age 80 | Great Britain, twelve studies; a mark close to the one this section uses (32 kg for men, 19 kg for women) | PMID 25474696 |
| A finger that catches or locks | about 2 in 100 have been diagnosed with it | patients of health systems in the United States, 2015 to 2023 | PMID 42357875 |
| Dupuytren's disease: fingers that slowly curl into the palm | 12 in 100 at age 55, 21 at 65 and 29 at 75 | Western countries, ten studies, early signs included | PMID 24263394 |

## What changed in 0.1.11

- **258 spots now name the gene they most likely act on.** Most spots here sit beside a gene and not inside one. For these 258, each
  result says after its first sentence which gene that is, and that it is a prediction from the region which no experiment tested.
  The prediction is by Open Targets, a public database. At 25 of the spots it names another gene than the one the study printed.
- **"What the evidence letters mean" is now a table,** with one plain sentence for each letter printed beside a result.
- **A count of people is corrected** in the texts of the broken-bone results from one UK Biobank study: 373,611 people had not broken
  a bone, where earlier versions said 373,661.
- No spot, effect figure, direction or letter changed. Version 0.1.10 was the registry's own rebuild of 0.1.9 after a format change, with
  no change of content.

## What changed in 0.1.9

- **Two migraine results at spots on the X chromosome no longer count copies wrongly for men.** Two equal letters in a person's file mean two copies with two X chromosomes and one copy with
  one X, as most men have. Earlier versions told everyone "two copies". The spots are
  rs1507220 and rs4403550.
- No spot, figure or direction of a result changed.

## What changed in 0.1.8

- **Pain in several places has a nearer figure from twins,** about 50 % for lasting pain in many parts of the body. Its line reads "Moderate".
- Long-lasting back pain is 26 to 35 % from twins, and its line says how widely single studies spread.
- **A new table says how common each condition is,** with the people each figure comes from.
- No spot, figure or direction of a person's result changed.

## What changed in 0.1.7

- **Seventy-two migraine results now name a later study of United States veterans.** It found a signal at the same spots. For 69 of them it
  printed no direction, so nobody can tell whether it agrees; for three it found the same.
- **Long-lasting back pain has a figure from twins,** so its line reads "Moderate" where it read "Low".
- At rs429358, near the APOE gene, the text says that the other version goes with more broken hips.
- Fifteen spots for a weak grip and a broken hip say that nobody has checked them in a separate group.
- No spot, figure or direction of a result changed.

## What changed in 0.1.6

- **Ninety-seven results now say that a repeat test did not confirm them.** They are for migraine, back pain, Dupuytren's disease, trigger
  finger and the count of health problems. The earlier texts did not say so.
- **Forty-three spots now count their less common version.** The version counted before is on 88 % or more of chromosomes, so nearly everyone read
  that their odds were higher, or lower. Two copies of the common version is now a neutral result.
- Four Dupuytren's spots say that the repeat study's table gives conflicting results, so nobody can tell from it whether the link was confirmed.
- The osteoarthritis texts no longer call their study the largest one.
- No spot was added or removed.

Version 0.1.5 was made by the registry itself when its file format changed. It has the same content as 0.1.4.

## What changed in 0.1.4

- **Two sentences about the studies were wrong and are corrected.** The osteoarthritis study had up to 489,975 people with
  the condition, and not roughly 100,000. The section on migraine said that
  fourteen rows tell migraine with aura from migraine without; none of them does.
- The study details of 14 frailty rows say that the same result is counted in health problems, out of 49.
- The module says that each condition is read from a large study, and no longer from the largest one.
- No spot was added or removed, and no figure, direction or headline changed.

## What changed in 0.1.3

- **The study details of 30 rows say how the study was done in plain words.** The grip rows say that 22 groups of
  people were pooled, each weighted by how precise its own estimate was. The frailty rows say how uncertain their
  second figure is. The row near the FGFRL1 gene names no computer program.
- Two osteoarthritis spots, rs429358 and rs13107325, are marked as also carried by the kidney module.
- No spot was added or removed, and no figure, direction or headline changed.

## What changed in 0.1.2

- **Thirty-one results that your file cannot settle are no longer marked as raising or lowering anything.** The two letters at
  these spots mirror each other on the two strands of DNA. For two of the same letter the headline already read "cannot be
  matched", but the result beside it still carried a direction. Now neither does.
- **The study details are whole again.** In 0.1.1 some words were cut short, such as "87ts" for "87 datasets".
- The texts on pain in several places now say how large an effect is in plainer words: about a twentieth of a painful place per
  copy for the largest one.
- The study details for one hip fracture spot, rs4142680, now say that three biobanks could read it.
- The headline of one spot, rs10888692, now says that its figure is per copy.
- No spot was added or removed, and no study's figure changed.

## What changed in 0.1.1

**Three spots gave some people the wrong result, and are corrected.** They are rs5800113 (forearm fracture), and rs9340850
and rs77651711 (back pain). At each one, people differ by a single added or missing letter, and 0.1.0 named the change
the wrong way round. Someone with the ordinary version could be shown the result that belongs to the other one. The
studies' figures are unchanged. If you read a 0.1.0 report, look at these three again.

Thirty-two headlines now say that their odds are per copy, as the others already did.
Each heritability figure now comes with a few words instead of its whole source, so the report can show it as a bar.
The sourcing is kept in full in the section for anyone checking the module's work.
Each section's description now opens with a full sentence saying what the condition is.
Most study details now say in plain words how the study was done.
The descriptions of the back pain, forearm and hip sections now give the right numbers of people studied.
The result for one hip fracture spot, rs4142680, now says that its figure is odds.
The other spots show the same results as in 0.1.0.

## What changed in 0.1.0

The first release: 765 spots in fourteen sections.

## How the rows were chosen, for anyone checking the module's work

- **One independent signal, one row.** Each lead variant the source paper calls independent is a row. A variant
  reported only as correlated with a lead is not a row.
- **Which rows hold which letter.** Tier A is a lead that replicated: in the paper's own independent replication sample, or genome-wide
  significant in a later study of the same condition whose sample does not overlap the source's, with the same
  allele and the same direction. Tier B is a lead significant in the source study alone. Tier C is not released.
  Tier D is contradicted by a larger study of the same condition and ancestry. Tier S asks for an effect at
  least twice the baseline odds together with a replication, and one row reaches it: a Dupuytren's disease spot
  whose odds ratio is 2.04 per copy. A second Dupuytren's spot has the larger effect, 2.59, and stays at tier B
  because it did not replicate. Outside that condition the largest effect
  is a trigger finger spot, rs10203066: 0.75 times the odds per copy, or 1.33 times for the other version.
- **Migraine replication.** The source study ran no replication of its own, so each of its 123 leads was looked
  up in a later study of more than 433,000 United States veterans whose participants did not contribute to the
  source. That study prints a p-value without an allele for most variants, so the direction could be confirmed
  for three leads only, and those three are the module's only tier A migraine rows. Five of the migraine rows were not tested there. Where a study line for the
  veterans study is given on another row, it says what that study found and that the direction there could not be checked.
- **Effect alleles are not re-oriented.** The effect allele is exactly the one the source paper prints, except that a spot
  whose counted version is on 88 % or more of chromosomes, in the study and in European reference data alike, counts the rarer version, with the figure turned round. The row says which, with the frequency the source
  itself reports. Re-orienting by a European frequency from Ensembl would fill a value from the same source that
  later checks it.
- **Insertions and deletions are keyed on their position, not an rs number.** Eighteen rows name the
  chromosome, the position and both spellings instead. At several of those places the public databases file one
  rs number under two or three different events, so the position is the only name that says which event the row
  is about. One more row, a single-letter change at chromosome 9, position 137,357,006, is keyed on its position too.
- **Flags** mark a spot that leads another of this module's conditions, a spot already carried by another
  just-dna module, an A/T or C/G pair at a frequency too close to half for the strand to be certain, a study
  whose own test finds the effect differs between its cohorts, and the migraine subtype findings.

### Where each heritability figure comes from

The table above gives each figure with a few words. The full sourcing, as the vocabulary records it:

| Report section | Genes overall (twin or family studies) | Share explained by common DNA spots | What it means |
|---|---|---|---|
| Osteoarthritis in any joint: joint wear that brings pain and stiffness | not yet found | not yet found | Unknown: one twin study that measured several joints in the same women found the inherited share differs by joint, from 28 % at the hip to 68 % at the base of the thumb, and found little sign that the same genes act at all of them, so no single figure stands for all joints. Another, of 250 pairs of women, gives 54 % for a score that adds up X-rays of the hands and knees, without the hip |
| Osteoarthritis of the hip: joint wear that brings pain and stiffness | 15 to 40 % (992 female twins, hips read from X-rays; the best estimate is 28 %, and the study's range of uncertainty runs from 15 % to 40 %) | not yet found | Moderate (genes overall; no estimate for common spots) |
| Osteoarthritis of the knee: joint wear that brings pain and stiffness | 28 to 48 % (the same twins, knees read from X-rays; the best estimate is 37 %, and the range of uncertainty runs from 28 % to 48 %) | not yet found | Moderate (genes overall; no estimate for common spots) |
| Long-lasting back pain | 26 to 35 % (26 % in 1,598 adult twins, where the true figure could be from 9 to 42 %, and 32 % in 105 Australian twin pairs, both for lasting pain in the lower back; about 35 % for back and neck pain in a review of 56 papers; a review of 27 twin studies of low back pain of any length found 21 to 67 %; read from the studies' abstracts) | 6.6 to 9.3 % (9.3 % in European, 7.5 % in African and 6.6 % in Hispanic participants of the source study; a share of the underlying risk of having the condition, which is how such shares are compared between conditions of different rarity) | Moderate overall: common spots account for 7 to 9 %, where twin studies find about 26 to 35 % from genes overall. Single studies spread widely, from 21 to 67 % |
| Migraine headaches | 40 to 60 % (twin and family studies, quoted by the source study rather than estimated by it) | 10.8 to 11.6 % (a share of the underlying risk of having migraine, worked out on the assumption that migraine affects 16 % of people) | Moderate overall: common spots account for about 11 %, where twin studies find 40 to 60 % from genes overall |
| Carpal tunnel syndrome: a squeezed nerve at the wrist | 46 % in women, and 17 to 39 % of cases run in families (quoted by the source study rather than estimated by it) | 16 to 34 % (measured apart in each country: 19 % Iceland, 34 % United Kingdom, 16 % Denmark; a share of the underlying risk of having the condition) | Moderate overall, and common spots see a good part of it |
| Breaking a bone | under 20 % (33,432 Swedish twins followed from the age of 50; the same study gives 27 % for the breaks typical of thin bones and 48 % for the hip alone, and the hip figure falls steeply with age) | not yet found | Low |
| Pain in several places at once | about 50 % (for lasting pain in many parts of the body, from a review of 56 papers on twins and pain, which calls its figures somewhat uncertain; two studies of women in one UK twin registry give more, above 60 % and 77 %; all ask whether a person has widespread pain, not in how many places; for lasting pain of any kind an Italian study of 750 twin pairs gives 36 %; read from the studies' abstracts; the source study quotes 16 % for any long-lasting pain and 30 % for severe long-lasting pain from family studies, neither of which measures the count of painful places) | 10.2 % (from common spots in 387,649 people of the UK Biobank) | Moderate: about half for lasting widespread pain, the nearest measure to the number of painful places, and not the same one |
| Breaking a bone in the forearm | about 50 % (twin studies of the two commonest breaks outside the spine, the hip and the forearm, against 24 % for the spine; the source study quotes these figures from earlier work rather than estimating them) | not yet found | Moderate |
| How many health problems add up with age | 30 to 45 % (family and twin work, quoted by the source study rather than estimated by it) | 11 % (from common spots in 175,226 people, give or take about half a percentage point) | Moderate overall: common spots account for 11 %, where family and twin work finds 30 to 45 % from genes overall |
| Breaking a hip | 48 % (33,432 Swedish twins followed after the age of 50; the range of uncertainty runs from 28 % to 57 %, and it falls steeply with age, from 68 % before 69 to 3 % after 79) | not yet found | Moderate to high in younger old age, and much lower after 79 |
| A weak grip in later life | not yet found for gripping weakly; the nearest measure is 48 to 55 % for grip strength as a number, in 1,757 male twin pairs aged 45 to 96, which the source study says is not the same thing | 4.4 % (from common spots in 256,523 people aged 60 and over, give or take about three tenths of a percentage point) | Low, and what is known describes the strength of a grip rather than a weak one |
| A finger that catches or locks | not yet found | 0.8 % (from common spots in 2,908 people treated for the condition and 436,579 without it, give or take about a tenth of a percentage point) | Very low: common spots see almost none of it, and no twin study of this condition was found |
| Dupuytren's disease: fingers that slowly curl into the palm | 80 % (quoted by the source study from earlier work rather than estimated by it) | 67 % (common spots account for two thirds of the 80 % that is inherited, as the source study quotes from earlier work); the 85 spots that study reports account for up to 38.1 % of the variation | High, and the highest in this module |
