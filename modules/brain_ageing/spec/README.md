# Brain ageing, version 0.1.7

A module about four conditions of the brain: dementia, stroke, epilepsy and Parkinson's disease. Each row says which
version of a DNA spot was, on average, a little more or a little less common among people with the condition. **None of
it says whether a person will have one of them.** Most of these spots move the odds by less than a tenth per copy, and
most people carry some that raise the odds and some that lower them. Not a diagnosis.

**The APOE gene is not in the findings here.** It is the strongest common inherited factor known for Alzheimer's disease,
and reading it takes two spots together. A module of its own, `apoe_epsilon`, does that. So a dementia section with little
in it says nothing about APOE.

**What a person can do matters more than any spot listed here.** For stroke that is blood pressure, smoking, an irregular
heartbeat, diabetes, weight and exercise. For dementia it is blood pressure, hearing, physical activity, smoking and
education. Sudden weakness on one side, a drooping face or speech that will not come is an emergency: call an ambulance.

Some results name "the gene it most likely acts on". That is a prediction by Open Targets, a public database, from
everything known about the region. No experiment tested it, and it can be wrong.

## What each section is

The report lists one section per entry below.

- **Dementia: common spots, not counting the APOE gene:** Alzheimer's disease and the dementias related to it, in which
  memory and thinking slowly fail. 89 spots, from a study of European ancestry with 128,681 cases. Many of those cases do
  not have dementia themselves: they told the study that a parent, a brother or a
  sister had it. So the figures describe that mixed group.
- **Stroke: a blood clot or a bleed that cuts the brain's blood supply:** a stroke happens when part of the brain loses
  its blood supply, most often because a clot blocks a vessel. 39 spots, from the large 2022 stroke study (GIGASTROKE) of
  five ancestry groups. Each row
  says whether its figure is for any stroke or only for the kind caused by a clot.
- **Stroke from a furred-up large artery: a clot on a narrowed vessel in the neck or head:** the kind of stroke in which
  a clot forms where fatty deposits have narrowed a large artery. 3 spots. The large 2022 stroke study (GIGASTROKE) looked at three kinds of
  clot apart, because they have different causes, and this is one of them.
- **Stroke from a clot that travelled from the heart, which an irregular heartbeat can throw:** the kind of stroke in
  which a clot forms in the heart and is carried up to the brain. 5 spots, from the large 2022 stroke study (GIGASTROKE) that
  all the stroke sections use.
- **Stroke in one of the brain's smallest vessels, which leaves a small deep scar:** the kind of stroke in which one of
  the fine vessels deep in the brain is blocked. 5 spots, from the large 2022 stroke study (GIGASTROKE).
- **Epilepsy of any kind: repeated seizures a doctor diagnoses:** epilepsy is a tendency to have seizures, which are
  bursts of abnormal electrical activity in the brain. 4 spots. One large study found the places and published no
  figure for the size of the effect, so a headline here gives a direction and no size. Where a text quotes a
  figure, it comes from a second study, in Finland, and may differ elsewhere.
- **Generalised epilepsy: seizures that take in the whole brain from the start:** the form of epilepsy in which a seizure
  begins on both sides of the brain at once. 20 spots, from the same large study as the section on epilepsy of any
  kind. It published no figure for the size of the effect, so a headline here gives a direction and no size.
- **Parkinson's disease: common spots:** a disease that slowly affects movement, with shaking, stiffness and slowness.
  47 spots. 38 come from a study of European ancestry with 37,688 people who have the disease and 18,618 who have a
  close relative with it. They are only the spots that were new in that study; 52 others that it reports are not here
  yet. Nine come from a later study of four ancestry groups (European, East Asian, Latin American and African), with
  49,049 people who have the disease and 18,618 who have a close relative with it. That study includes the first one, so its people are not extra to the first
  study's, and it cannot confirm the first 38. Rare changes in genes such as LRRK2 and GBA have larger effects and are
  not in this module.

## What the evidence letters mean

The letter says how well a result is supported, never how large its effect is.

| Letter | What it means |
|---|---|
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. |
| B | Found in one very large study at the strict standard such studies use; a check in a separate group of people was not made, or pointed the same way without being strong enough to confirm it. |
| C | Reported, but below the strict standard that large studies use: a weaker signal, one seen only in people whose parent had the illness, or a small study's finding. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |

For some stroke spots a follow-up group pointed the same way, but weakly, and they have the letter B.

## The score for Alzheimer's disease

> This rank includes APOE, the strongest known gene for Alzheimer's disease. The findings below leave APOE out;
> it has a module of its own.

A polygenic score adds up many spots into one number and places a person within a reference group. It is for research only.

| What it adds up | Score | Spots it reads | Tested in |
|---|---|---:|---|
| Alzheimer's disease | PGS004008 (Monti 2024) | 5,663 | three groups of European ancestry, 655,143 people |

**The score is weak, even with APOE in it.** Pick one person with the disease and one without: the first has the higher score
in 60 to 66 of 100 such pairs, where chance gives 50. The spots around APOE carry most of its weight. It was built and
tested in people of European ancestry only, so it says less about anyone else. Some of the spots it adds up are also listed one by one in the dementia section, so the score and that section are not two separate pieces of evidence. It is shown only when at least half of its
spots can be read. The other sections have no score yet.

## How common is it

How many people have or get each condition, so that "higher odds" means something. Each figure is for the people named beside it, and it may
differ where you live. "Have it now" and "get it in their lifetime" are different questions. Do not multiply a percentage here by the odds of a
DNA spot: the answer would be wrong. A section with no line has no figure we could use, or measures something that everyone has.

| Report section | How common | Population | Source |
|---|---|---|---|
| Dementia: common spots, not counting the APOE gene | about 42 in 100, from age 55 to 95 | United States; more in women | PMID 39806070 |
| Stroke: a blood clot or a bleed that cuts the brain's blood supply | about 25 in 100 women and 25 in 100 men, from age 25 on | worldwide, 2016; 18 in 100 by a clot and 8 in 100 by a bleed | PMID 30575491 |
| Epilepsy of any kind: repeated seizures a doctor diagnoses | about 8 in 1,000 have had it, 6 in 1,000 have it now | worldwide | PMID 27986877 |
| Generalised epilepsy: seizures that take in the whole brain from the start | records identified about 1 in 1,000 adults; the researchers estimated about 3 in 1,000 after adjusting for age | the Danish island of Funen; only the kind with no other known cause (idiopathic) | PMID 31838768 |
| Parkinson's disease: common spots | 5 to 6 in 100 women and 6 to 7 in 100 men, from age 45 on | France, 2010; male doctors in the United States | PMID 30145805, PMID 19188574 |

## How heritable is it

One row per report section. **Genes overall** (twin or family studies) says how much of the differences between people
comes from genes at all. **Common DNA spots** says how much of it spots like the ones in this module can see. Both figures
describe differences across a population: neither says how much one spot, or this module, tells about one person. "Not yet
found" means that no figure that can be read as a share for people in general has been found yet: it never means that genes play no part.

| Report section | Genes overall (twin or family studies) | Common DNA spots | What it means |
|---|---|---|---|
| Dementia: common spots, not counting the APOE gene | not yet found | not yet found | Unknown: the study behind these spots gives a figure only on a scale that depends on how many patients it included, so it is no share for people in general. This does not mean that genes play no part |
| Stroke: a blood clot or a bleed that cuts the brain's blood supply | 17 to 32 % (Danish twins; the higher figure is for dying of a stroke) | not yet found | Low to moderate: the study behind these spots gives a figure only on a scale that depends on how many patients it included, so it is no share for people in general |
| Stroke from a furred-up large artery: a clot on a narrowed vessel in the neck or head | not yet found | not yet found | Unknown: the study behind these spots gives a figure only on a scale that depends on how many patients it included, so it is no share for people in general. This does not mean that genes play no part |
| Stroke from a clot that travelled from the heart, which an irregular heartbeat can throw | not yet found | not yet found | Unknown: the study behind these spots gives a figure only on a scale that depends on how many patients it included, so it is no share for people in general. This does not mean that genes play no part |
| Stroke in one of the brain's smallest vessels, which leaves a small deep scar | not yet found | not yet found | Unknown: the study behind these spots gives a figure only on a scale that depends on how many patients it included, so it is no share for people in general. This does not mean that genes play no part |
| Epilepsy of any kind: repeated seizures a doctor diagnoses | 70 to 88 % (Danish twins, two studies) | about 17.7 % (15.5 to 19.9 %) | High overall: common spots explain about a fifth of the differences together, and the spots here only a part of that |
| Generalised epilepsy: seizures that take in the whole brain from the start | not yet found | about 39.6 % (34.3 to 44.6 %) | Moderate; this is what common spots explain together, and the spots here explain only a part of it |
| Parkinson's disease: common spots | 27 to 34 % (twins in the United States and Sweden) | about 22 % (18 to 26 %, in patients examined by a clinician) | Moderate: in the United States twin study, the inherited share was 83 % where the disease was found by the age of 50, and 19 % where it was found later. The 47 spots here explain only a part of it |

## What changed in 0.1.7

- **75 spots now name the gene they most likely act on.** Many spots sit beside a gene and not inside one. For these 75, each
  result says after its first sentence which gene that is, and that it is a prediction from the region which no experiment tested.
  The prediction is by Open Targets, a public database. At 4 of the spots it names another gene than the one the study printed.
- **"What the evidence letters mean" is now a table,** with one plain sentence for each letter printed beside a result.
- No spot, figure, direction or letter changed.

## What changed in 0.1.6

- **One Parkinson's disease figure moved in its last place.** At rs28648524, each copy of T now reads 0.94 times the odds, where it read 0.93.
  The paper's own figure gives 0.94. The range around it now ends at 0.96, where it ended at 0.95.
- No spot or direction of a result changed. The public version 0.1.5 is 0.1.4, rebuilt by the registry with the same content.

## What changed in 0.1.4

- **Parkinson's disease, epilepsy and stroke now have a figure from twins or families,** where the table said "not yet found".
- **A new table says how common each condition is,** with the people each figure comes from.
- No spot, figure or direction of a result changed.

## What changed in 0.1.3

- **How inherited epilepsy is has figures now.** Version 0.1.1 said that the study behind the spots had measured no inherited share, and it had:
  about 17.7 % for epilepsy of any kind and 39.6 % for generalised epilepsy, from common spots.
- For dementia and stroke the page gives the true reason why no figure is shown.
- **Every stroke result says what the separate repeat test found.** Four of the 52 were not seen again.
  Eleven spots for one kind of stroke say that the repeat counted stroke in general, which is a weaker test of that kind.
- The 24 epilepsy results warn that some Finnish patients may be in both the main study and the Finnish repeat.
- No spot was added or removed, and no figure or direction changed.

Version 0.1.2 was made by the registry itself when its file format changed. It has the same content as 0.1.1.

## What changed in 0.1.1

- **At 23 spots the result now counts the less common version.** Before, it counted the version that most people carry twice, so
  a headline and its text could seem to point different ways. The studies' figures are the same, told from the other version.
- **rs60401382, a stroke spot near HTRA1, has evidence letter B, where it had A.** Its study shows no
  separate group of people in which the link was found again.
- The dementia texts say that part of the people counted had a parent, a brother or a sister with dementia, not only a parent.
- No spot was added or removed.

## What changed in 0.1.0

The first release: 212 places in the DNA, in eight sections, and one polygenic score.

## How the rows were chosen, for anyone checking the module's work

- **Dementia.** The European Alzheimer and Dementia Biobank consortium's 2026 meta-analysis (PMID 42237039), Supplementary
  Table 2. All 89 rows are tier B: earlier studies that found these places share samples with it.
- **Stroke.** The GIGASTROKE consortium's 2022 cross-ancestry meta-analysis (PMID 36180795), Supplementary Table 4. The tier is the
  paper's own confidence class in Supplementary Table 14: high is A, intermediate is B. Low-confidence places did not repeat
  and are not in the report. One place is an exception: rs60401382, near HTRA1, is B. The paper calls it high because rare changes
  in that gene cause a stroke disease of their own, not because the link was found again in another group of people.
- **Epilepsy.** The International League Against Epilepsy's 2023 meta-analysis (PMID 37653029), Table 1, for the places; FinnGen
  release 12 for the odds ratios. Tier A means that FinnGen points the same way at a P value under 0.05.
- **Parkinson's disease.** Nalls 2019 (PMID 31701892), Table 1, 38 rows; and Kim 2024 (PMID 38155330), Table 2, nine of its
  twelve new loci, the ones that passed in the analysis giving one effect size for all four ancestries. All 47 rows are tier B:
  no separate group of people confirms them, and Kim 2024 contains Nalls 2019.
- **No weights.** Every result is marked neutral, whichever way it points, and nothing here is added up.
- **Mirror letters.** Five spots have a letter pair that reads the same on both strands of DNA, at a frequency near one half,
  and carry `strand_unconfirmed`. Someone with two of the same letter there gets no figure.
- **Curation.** Made with AI help in just-dna-curation, `modules/brain_ageing/`. No human has reviewed the rows.
