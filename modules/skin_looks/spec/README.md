# Skin and looks, version 0.5.5

A module about how skin, hair and eyes look, and about some common skin conditions. Each row says whether a person's version of a DNA spot went, on
average, with a little more or less of a trait in a large study's participants, and how strong the evidence is. **Most
associations are small. A few spots have stronger links to eye colour, red hair or melanoma. No single result predicts your colouring.** Since version 0.5.0 the module also carries a small model that gives the probability of each eye colour and each hair colour; how far to trust it is said below, under "Predicted eye and hair colour". Two limits matter most. For people who described their eyes as neither blue nor brown, the most likely colour matched their answer only about a third of the time. For hair, the model is seldom better than calling everyone brown. Not a diagnosis.

Curated in just-dna-curation from `modules/skin_looks/`: what the module reports and what counts as evidence are in
its `REQUIREMENTS.md`, each variant's reading in `rows/`, the order of work in `PROGRESS.md`. Wrinkles come in a later version.

Some results name "the gene it most likely acts on". That is a prediction by Open Targets, a public database, from
everything known about the region. No experiment tested it, and it can be wrong.

## What each trait is

Each entry says what the trait is, which study the rows come from, and the main limit. The report lists one section per
trait.

- **Skin colour (European):** This section is about how light or dark a person's skin is. The rows come from the Rotterdam Study, 5,857 Dutch adults. Sun
  exposure changes skin colour far more than any spot here.
- **Skin colour (East Asian):** This section is about how light a person's skin is, in 48,433 people of East Asian ancestry in South Korea. Its
  findings may not carry over to people of other ancestries.
- **Tanning (European):** This section is about how easily a person's skin tans in the sun, as they reported it, in about 121,000 UK Biobank
  participants. Skin that tans poorly burns more easily; sun protection matters for everyone.
- **Eye colour:** This section is about the colour of the iris, from blue to brown, as reported by about 157,000 people of European ancestry. A few
  spots near HERC2 and OCA2 have large effects; together they still do not predict a person's own eye colour exactly.
- **Hair colour:** This section is about hair colour, from blonde to black, as reported by about 279,000 people of European ancestry in 23andMe and UK Biobank.
  Hair often darkens with age.
- **Red hair:** This section is about red hair, as reported by about 300,000 UK Biobank participants of white British ancestry. Most red hair comes
  from versions of the MC1R gene; the results here say which versions you carry, not whether your hair is red. A few rare
  versions have a strong link: the strongest shown in this section goes with about 8 times the odds of red hair. The best known red hair
  version, R151C (MC1R rs1805007), has a stronger link still, about 11 times the odds, and is shown under Hair colour.
- **Melanoma:** This section is about melanoma, the most serious kind of skin cancer, which starts in the cells that make skin pigment. The rows come from a
  meta-analysis of about 412,000 people, 36,760 of them with melanoma, mostly of European ancestry. Sunburn, many moles and
  family history matter more than any spot; a doctor checks a changing mole.
  Eight melanoma spots are shown under a pigment trait instead, each with its melanoma study: hair colour (TMEM38B
  rs10739220, MC1R rs1805007, DSTYK rs2369633), eye colour (TYR rs1126809, SLC45A2 rs16891982) and tanning (AHR
  rs117132860, HERC2 rs12913832, RALY rs6059655). Look there too.
- **Atopic dermatitis (eczema):** This section is about dry, itchy, inflamed skin that often starts in childhood and comes
  and goes. The rows come from about 865,000 people of European ancestry in 40 cohorts. It often runs with asthma and hay fever.
- **Hand eczema:** This section is about red, itchy, cracked skin on the hands, often from water, soap or chemicals at
  work. The row comes from 19,128 Dutch Lifelines participants, 2,879 with it. The researchers report finding the link
  again in a separate group, but we could read only the summary of their paper, which does not give the size of the effect there, so this result counts as found in one
  study only.
- **Acne:** This section is about spots on the face, chest or back from blocked and inflamed skin pores, common in the
  teens. The rows come from about 399,000
  people in Estonia, Finland and the Netherlands, 34,422 with acne. Hormones, age and skin care matter far more.
- **Rough scaly patches from years of sun, which can turn into a skin cancer:** This section is about actinic keratosis,
  the rough, scaly patches that years of sun leave on the face, scalp, ears and hands. A few of them turn into a skin
  cancer. The rows come from a 2026 study of 166,553 people with the diagnosis and 1,179,021 without it. Sun exposure and
  light skin matter far more than any spot here, and a doctor looks at a patch that bleeds, grows or will not heal.
  An evidence grade of A means the spot was tested again in people who took no part in finding it, and the link held;
  B means it was not confirmed that way. Of the 77 spots, 35 held. At 31 the link did not show up, and at one it pointed the other way.
  At nine a neighbouring spot was tested instead, and one could not be tested. The text of each result says which.
  Twelve of the study's places are shown under another trait of this module instead and are not repeated here: tanning
  (IRF4 rs12203592, the strongest; AHR rs117132860; RALY rs6059655), eye colour (TYR rs1126809, SLC24A5 rs1426654,
  SLC45A2 rs16891982, TPCN2 rs72928978), hair colour (BNC2 rs12350739, ATXN7L1 rs2529369), skin colour in East Asians (OCA2
  rs74653330), melanoma (TP53 rs78378222) and acne (ERRFI1 rs80293268). Those rows carry the study of their own trait.

## How common is it

How many people have or get each condition, so that "higher odds" means something. Each figure is for the people named beside it, and it may
differ where you live. "Have it now" and "get it in their lifetime" are different questions. Do not multiply a percentage here by the odds of a
DNA spot: the answer would be wrong. A section with no line has no figure we could use, or measures something that everyone has.

| Report section | How common | Population | Source |
|---|---|---|---|
| Melanoma | 6 in 100 white men and 4 to 5 in 100 white women are diagnosed in their lifetime | United States, 2018, the earliest stage included; by the authors' estimate half or more would never have caused harm | PMID 38242569 |
| Hand eczema | about 15 in 100 have had it; 4 in 100 have it now | 66 studies of the general population | PMID 33548072 |
| Acne | about 69 in 100 pupils said that they had ever had acne; after the age of 25, 12 in 100 women and 3 in 100 men have it | pupils in Tirana, Albania, 16 years old on average; 749 adults examined | PMID 32259879, PMID 10495379 |
| Atopic dermatitis (eczema) | 11 in 100 children and teenagers and 6 in 100 adults have it now | worldwide, 310 studies | PMID 39134072 |
| Rough scaly patches from years of sun, which can turn into a skin cancer | 49 in 100 men and 28 in 100 women at an average age of 72 | Rotterdam, aged 45 and over | PMID 23510990 |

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
| Melanoma | 43 to 73 % (Nordic twins; point estimate 58%, the range is its 95% interval) | not yet found | High (genes overall; common spots not yet found) |
| Atopic dermatitis (eczema) | about 80 % (twins, approximate) | about 6 % | High from twins, low from common spots: the spots here see little of what is inherited |
| Acne | at most 85 % (twins; the highest value twin studies give) | about 9 % (a share of the underlying risk, if 30 % of people have acne) | High from twins, low from common spots: the spots here see little of what is inherited |
| Hair colour | 73 to 99 % (twins, Dutch twin families; range across five hair colour comparisons) | not yet found | High (genes overall; common spots not yet found) |
| Tanning (European) | not yet found | about 45 % (ease of tanning, UK Biobank, as cited by Visconti 2018) | Moderate |
| Eye colour | 74 % (502 twin families, from one stretch of chromosome 15 that holds the OCA2 gene, with a further 18 % from other spots, so almost all of it is inherited) | not yet found | High: 74 % from one stretch of chromosome 15 alone, and more with other spots; the often-quoted 53 % is what the lead spots explain, a different measure |
| Red hair | about 73 % (twins, Dutch twin families, red versus non-red, narrow sense) | not yet found | High (genes overall; common spots not yet found) |
| Skin colour (East Asian) | 82 % (59 families in Mongolia, on skin that the sun never reaches) | 23 to 24 % (East Asian study) | High overall: common spots see about a quarter of the differences |
| Skin colour (European) | not yet found | not yet found | Unknown, because it depends on the patch of skin: in one study of 134 twin pairs, genes mattered most on the upper arm, less on the forearm and not at all on the forehead, where sun made the difference |
| Hand eczema | about 41 % (Danish twins, after allowing for atopic dermatitis) | not yet found | Moderate (genes overall; common spots not yet found) |
| Rough scaly patches from years of sun, which can turn into a skin cancer | not yet found | not yet found | Unknown: the study these rows come from measures no inherited share of its own, and its risk runs largely through skin colour and skin cancer. Of the skin cancers, this module reports only melanoma |

## What the evidence letters mean

The letter says how well a result is supported. Only S also says that the effect is large.

| Letter | What it means |
|---|---|
| S | A strong effect that matters by itself and is well confirmed: the spots that studies use to predict eye colour. No result in this module has this letter yet. |
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. |
| B | Found in one very large study, at the strict standard such studies use, and not yet confirmed in a separate group of people. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. No result in this module has this letter yet. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |

## Predicted eye and hair colour

**What this is.** A guess at eye colour (blue, intermediate or brown) and hair colour (blond, brown, red or black)
from a few places in your DNA: four for eyes and sixteen for hair. The places are those of a published model. We
fitted them again on other people. For hair we could not tell our version from the published one. The eye model leaves out
one place of the published model, which many DNA files do not hold, and it was not compared with the published one.

**Who it was fitted on.** People who shared their DNA file and described themselves on openSNP, a public site that
has since closed. They wrote their colour in their own words, and we sorted those words into classes by a rule
written before any model was fitted. "Intermediate" means neither plainly blue nor plainly brown. For hair we took
the adult colour, and any answer naming red counts as red.

**Who it was tested on.** For hair, 272 people set aside and looked at once. For eyes, 995 people, each predicted by a model
that had not seen them; this is a weaker test than the one for hair. Nearly all of these people are of
European descent (911 of the 995, for eyes). Every other group had too few people, 34 at most, so for them the guess is as good as untested.

**How often it is right, by the colour people said they have.**

| Trait | Colour | People | The model said the same |
|---|---|---|---|
| Eyes | blue | 287 | 257 (90 %) |
| Eyes | intermediate | 376 | 124 (33 %) |
| Eyes | brown | 332 | 285 (86 %) |
| Hair | blond | 47 | 0 (0 %) |
| Hair | brown | 177 | 173 (98 %) |
| Hair | red | 26 | 5 (19 %) |
| Hair | black | 22 | 10 (45 %) |

Over all colours it agreed with 67 % of people for eyes and 69 % for hair. For hair that is little: 65 % of the
training people have brown hair, so calling everyone brown would do almost as well, and the model's single best
guess was never right for a blond person. The probabilities it gives say more than its single guess, so a
result shows each colour's probability and never the single guess alone.

**What we could not check.** For hair, we meant to repeat the test without people related to someone in the training group.
The method marked almost everyone as related, which reflects shared European ancestry and not family, and too few
people were left to compute anything. So we do not know whether the hair figures above are flattered by relatives. For eyes, close relatives were kept together, so nobody was predicted by a model fitted on a close relative. More distant relatives were not looked for.

**What is not claimed.** That the hair model is better than the published one: the difference was too small to tell either
way. Anything about how the eye model compares with the published one. That it works outside European descent. Anything about skin colour, for which no model was fitted.

**What you need in your file.** The model reads all of its places together. Where a file lacks one of them, the format this module is built in gives no probability for that trait, and nothing is guessed in its place.

**How it sits beside the rows.** The rows of this module each report one DNA spot from a large study, and they are not added up. The model is separate: it is the only part of the module that combines places into a probability.

## How accurate is it

This section is about the predicted eye and hair colour only; the rows of the module are not a prediction.
For eyes, the most likely colour matched what 67 % of 995 people said about themselves. Each of them was predicted by a model that had not seen them.
It matched for 90 % of people with blue eyes, 86 % with brown eyes and 33 % in between. This is a weaker test than the one for hair, which used people set aside beforehand.
The hair model was tested once, on 272 people set aside beforehand. Nearly all the people in both tests are of European descent, and outside that group nothing is measured.
For hair, the most likely colour matched for 69 % of people. That is little, because 65 % of the training people have brown hair, so calling everyone brown would do almost as well.
It matched for 98 % of people with brown hair and for 45 % of people with black hair. It matched for 19 % of people with red hair and for none of the 47 blond people.
These figures were measured with a missing DNA place filled in by the training people's average. A result here is given only when every place was read, so the figures describe it only roughly.

## What changed in 0.5.5

- **31 spots now name the gene they most likely act on.** Many spots sit beside a gene and not inside one. For these 31, each
  result says after its first sentence which gene that is, and that it is a prediction from the region which no experiment tested.
  The prediction is by Open Targets, a public database. At 2 of the spots it names another gene than the one the study printed.
- **A new table, "What the evidence letters mean",** gives one plain sentence for each letter printed beside a result.
- No spot, figure, direction or letter changed.

## What changed in 0.5.4

- **The main limit of the eye prediction now stands in the introduction:** for people who described their eyes as neither blue nor brown, the most likely colour matched their answer only about a third of the time (124 of 376).
- **The two models are named "eye colour" and "hair colour"** in the module's tables, where they were named "refitted eye" and "refitted hair". A report shows these names.
- No figure of the models and no row changed.

## What changed in 0.5.3

- **Two sentences about the eye test are corrected.** Close relatives were kept together in it, so nobody was predicted by a model fitted on a close relative; 0.5.2 said relatives were not checked at all.
  And of the 995 people, 911 are of European descent and the largest other group has 34, so outside European descent the guess is as good as untested.
- The model, every row and every figure are those of 0.5.2.

## What changed in 0.5.2

- **The eye model reads four DNA places, where it read five.** It no longer needs rs1393350, which lies in a stretch of chromosome 11 that many DNA files say nothing about.
  With five places, a person whose file lacked that one got no eye colour at all. Fitted on the same people, the four places did as well within the limit we had set beforehand.
- **The eye figures are new and come from a weaker test.** The people set aside had tested the five-place model, and a second model may not be tested on them.
  So each of 995 people was predicted by a model that had not seen them. The four places name "intermediate" less often than the five did.
- The hair model and every row are as they were.

## What changed in 0.5.1

- **New section "How accurate is it"**, in sentences, so that a report can show it beside the predicted colours. It holds the figures of the table above and no new ones.
- Nothing else changed: the model, every row and every figure are those of 0.5.0.

## What changed in 0.5.0

- **New: the probability of each eye colour and each hair colour.** A model of five DNA places (four since 0.5.2) gives the probability of blue, intermediate and brown eyes. A model of sixteen places gives the probability of blond, brown, red and black hair. The section "Predicted eye and hair colour" says who it was fitted and tested on and how often it is right. For hair that is seldom more often than calling everyone brown.
- **A result shows every colour's probability, never the single most likely colour alone.** The single guess was right for none of the 47 blond people it was tested on.
- No row changed: every spot, figure and text of 0.4.14 is as it was.

## What changed in 0.4.14

- **The 23 acne headlines no longer seem to give one copy and two copies a figure of their own.** They now give it to the version, as in "More acne: A version ×1.07 odds".
  The study does not say which model it ran, so nobody can tell how two copies compare with one, and each text says so.
- **The hand eczema result now says that its figure is for each copy.** The program behind it, a version of SAIGE, counts copies. Five more results, for melanoma, red
  hair and atopic dermatitis, were already per copy, and all their headlines now say so.
- **The melanoma result at rs149617956 (MITF) says when to talk to a doctor.** This is worth doing where melanoma, kidney cancer or pancreatic cancer runs in the family.
  The evidence is thin: one hospital followed 12 carriers for about two years (PMID 40623218).
- No spot, figure or direction of a result changed. Version 0.4.13 is 0.4.12, rebuilt by the registry with the same content.

## What changed in 0.4.12

- **Skin colour in East Asian people now has a figure from twins or families,** where the table said "not yet found".
- **A new table says how common each condition is,** with the people each figure comes from.
- No spot, figure or direction of a result changed.

## What changed in 0.4.11

- **Sixteen results no longer contradict themselves.** Their headline gave a direction, and their text said that none is given.
- **Each result for sun patches says what the repeat test found.** At 32 of the 77 spots the link did not show up again or pointed the other
  way, and the texts did not say so.
- **Three sun-patch spots count their less common version now** (rs17879961, rs117744081, rs11571833), so that the usual result no
  longer reads as "more patches" or "fewer patches".
- The eight pigment spots that the melanoma introduction points to now say what was found for melanoma.
- The tanning headlines say what the odds are of, for example "Lower poor-tanning odds" where they said "Tans better".
- The introductions to red hair and hand eczema are more exact, and some study cells are in plainer words.
- No spot was added or removed.

Version 0.4.10 was made by the registry itself when its file format changed. It has the same content as 0.4.9.

## What changed in 0.4.9

- **The opening no longer says that every effect outside eye colour is small.** Six red hair spots have a stronger link,
  from two to about eight times the odds. The results themselves always showed this.
- The tanning table names the people the spots were found in and the people they were tested in again.
- The module says that each trait comes from a large study, and no longer from the largest one.
- No spot was added or removed, and no result changed.

## What changed in 0.4.8

- Seven study details had a word missing, and they are whole again. No result changed.

## What changed in 0.4.7

- **Four small polygenic scores: melanoma, red hair, black hair, and skin that never tans.** A polygenic score adds up
  many spots into one number and ranks a person within a reference group. It is for research only. It does not say that
  you have, or will get, the trait it is named for.

  | What a higher score means | Score | Spots it reads | Tested in |
  |---|---|---:|---|
  | Melanoma is more common | PGS003382 | 672 | 273,786 people of European ancestry |
  | Red hair is more common | PGS001098 | 1,621 | 67,286 people of European ancestry |
  | Black hair is more common | PGS001092 | 1,649 | 67,286 people of European ancestry |
  | Skin that burns and never tans is more common | PGS001247 | 3,159 | 66,187 people of European ancestry |

  All four were built in people of European ancestry, and they say less about anyone else. Our score catalogue grades
  each of them well enough to use.
- **Why there is no figure for how heritable European skin colour is** is now said: it depends on which patch of skin is
  measured.
- **How 53 studies were done is said in plainer words.** The 426 spots, what they show and how strong the evidence is are
  as in 0.4.6.

## What changed in 0.4.6

- Every section's introduction opens with a whole sentence saying what the trait is, and the report title says what the
  module covers.

- **A new section for the rough, scaly patches the sun leaves (actinic keratosis)**, 77 spots from Eecen 2026. Tier A, 35
  spots, means the lead spot was tested again in people who took no part in finding it, and held. Tier B, 42 spots, says
  which of three things happened instead: a neighbouring spot stood in for it, the link did not hold, or it could not be
  tested. No inherited share has been found for it yet. Every other section is unchanged.
- Versions 0.4.4 and 0.4.5 were the registry's own recompiles of 0.4.3 and carried no change of ours.

## What changed in 0.4.3

- **Odds in words.** Tanning, acne, eczema and melanoma headlines read "1.12× odds" instead of "OR 1.12", and no text names
  OR or HR. Same variants, values and tiers as 0.4.2.

## What changed in 0.4.2

- **Headlines give the direction, not a coefficient.** Where a study measured its trait in standard deviations or on its
  own scale, the headline now says only which way and how many copies ("Lighter hair: 2 A"); the study's value stays in the
  details and in the report's bar. Odds ratios stay in their headlines.

## What changed in 0.4.1

After the model-reviewer's read of 0.4.0 on two genomes:

- **MITF rs149617956** no longer suggests skin checks from one spot: a doctor weighs moles, sunburns and family history.
- **Hand eczema** says its odds are computed from the study's published summary statistics.
- **Melanoma** names the eight spots shown under a pigment trait (above).
- Each trait has a short description, under "What each trait is".

## What changed in 0.4.0

Skin conditions join, 150 new variants, 349 in all. Published before the model-reviewer's pass on these rows; fixes follow as
0.4.1 and later.

- **Atopic dermatitis (eczema):** 81 variants of Budu-Aggrey 2023 (PMID 37794016), 77 at tier A, the same direction found in
  23andMe. Odds ratios per copy.
- **Acne:** 23 variants of Teder-Laving 2023 (PMID 36922633), tier B. The paper states no dosage model, so no "per copy".
- **Hand eczema:** one variant of Rosenberg 2024 (PMID 38924601), tier B, its odds computed from the published data.
- **Melanoma:** 45 new variants of Landi 2020 (PMID 32341527), tier B, odds ratios per copy; eight more variants already here
  gain it as a second study. MITF rs149617956 is rare and stronger than the rest (2.56 per copy): in 0.4.0 its text told carriers
  to ask a doctor about regular skin checks (dropped in 0.4.1).

These rows say whether the odds are higher or lower. They never say that a person has or will get a condition.

## What changed in 0.3.2

Red hair, second pass on Morgan 2018 (PMID 30531825). Its Methods state a log-additive model, so the MC1R odds ratios are
per copy; 0.3.1 wrongly said the paper gave no dosage model. A per-copy model suits red hair poorly (it usually needs two
MC1R variant copies), so the seven MC1R red hair rows carry the flag `dosage_model_poor`: the report shows the study's odds
ratio as reported, with no two-copy multiplier. D84E (rs1805006) joins. Four loci outside MC1R join or move to red hair at
tier B: POMC rs76645364, ORAOV1 rs638640, TSPAN10 rs9747347, SIK1 rs672948 (strand unresolved), and PKHD1 rs9463733 moves
from hair colour to red hair, where its P is smaller. RALY rs6059655 keeps tanning and gains red hair as secondary evidence.
199 variants.

## What changed in 0.3.1

Red hair joins (Morgan 2018, PMID 30531825): six MC1R variants at tier B, each with the study's odds ratio for red hair;
where the paper gives a marginal odds ratio and a separate conditional P, the two are kept as separate study lines.
R151C stays one row, and D84E is held back. 194 variants.

## What changed in 0.3.0

Hair colour joins (Hysi 2018, PMID 29662168, European participants; its Table S2 gives each lead's replication in VisiGen): 106
variants, one lead per 1 Mb cluster, 60 at tier A (replicated at the paper's Bonferroni threshold, P < 0.0004, same direction) and
46 at B. The paper codes hair colour on a scale from blond (lowest) to black (highest) and does not state a per-copy
model, so these rows say so ("dosage model unknown") and show the study's value as reported, with no per-copy bar. TPCN2
rs72917317 moves from tanning to hair colour, its tanning study kept. 188 variants.

## What changed in 0.2.3

Headlines say the direction in words: `Eyes bluer: 1 T (−2.605 points/copy)` or `Eyes browner`, `Tans worse` or `Tans
better`, `Lighter skin` or `Darker skin`, and Liu 2015's MC1R row `Lower photo saturation`, its darkness rating kept apart
in the text. Wording only, same variants and values as 0.2.2.

## What changed in 0.2.2

Skin colour in Europeans joins (Liu 2015, PMID 25963972): its one new lead (MC1R) is a row of its own, at tier B, and
four of its leads that are already rows here (eye colour or tanning) carry Liu 2015 as a secondary study, never counted as
replication. Its texts report the paper's two measured outcomes apart: the photo saturation of the skin and the
perceived darkness as rated. 83 variants.

## What changed in 0.2.1

Wording only, same variants, values and tiers as 0.2.0. Every headline names its trait and scale (`Skin lightness: 1 A
(+0.0612 SD/copy)`, `Eye colour: 1 T (−2.605 points/copy)`); a genotype with no copy of the effect allele reads `0 T
copies`, its study estimate in the expanded text only. Each study line carries its effect unit, so a report can say the
effect is per copy of the allele. The lightness texts say that a higher score meant lighter skin in the study population.

## What changed in 0.2.0

Two European sections join the East Asian skin lightness pilot of 0.1.0: eye colour and tanning response.

## What it holds

| Trait | Source study | Variants | Tier A | Tier B |
|---|---|---:|---:|---:|
| eye colour | Simcoe 2021, PMID 33692100, Table 1 (about 157,000 Europeans, 23andMe) | 49 | 26 | 23 |
| hair colour | Hysi 2018, PMID 29662168, Table S2 (Europeans) | 105 | 59 | 46 |
| red hair | Morgan 2018, PMID 30531825 | 12 | | 12 |
| tanning response | Visconti 2018, PMID 29739929, Table 1 (found in 121,296 UK Biobank participants, tested again in five other European cohorts, 55,382 people) | 17 | | 17 |
| skin colour (European) | Liu 2015, PMID 25963972, Table 1 | 1 | | 1 |
| skin lightness (East Asian) | Kim 2024, PMID 38849341, Table 1 (48,433 people) | 15 | | 15 |
| atopic dermatitis (eczema) | Budu-Aggrey 2023, PMID 37794016 | 81 | 77 | 4 |
| acne | Teder-Laving 2023, PMID 36922633 | 23 | | 23 |
| hand eczema | Rosenberg 2024, PMID 38924601 | 1 | | 1 |
| melanoma | Landi 2020, PMID 32341527, Table 2 | 45 | | 45 |
| rough scaly patches from sun (actinic keratosis) | Eecen 2026, PMID 43218619, Supplementary Data 2 and 3 | 77 | 35 | 42 |
| all | | 426 | 197 | 229 |

- **Eye colour** is on the paper's own scale, self-rated from 0 (blue) to 6 (dark brown): a negative number per copy
  means bluer, a positive one browner. Tier A: replicated in the paper's own independent sample (VisiGen, its table
  ST4, at its corrected threshold P < 1.04e-3, same sign); the other leads are B, each text saying whether their
  replication was inconclusive or not tested.
- **Tanning response** gives the odds ratio per copy for a poor tanning response, the study's outcome. All are B:
  the paper reports a combined replication P but no per-variant direction in each cohort.
- **Skin lightness** is the 0.1.0 pilot, unchanged: East Asian participants only, so it says little to a European
  reader.
- Among the leads of the eye colour and tanning studies, three sit in two traits (TYR rs1126809 and SLC45A2 rs16891982 shown as eye colour, IRF4 rs12203592 shown as
  tanning); each row carries the other trait's study and a `locus_overlap:` flag. The other trait never counts as
  replication.

## No weights

The rows carry **no per-variant weights**: each row shows the direction of its association and its tier. Summing
the rows' small effects into a number would read as a prediction it is not. The one place where DNA places are combined is the
eye and hair colour model, which has its own figures in `model_terms.csv` and its own section above.

## Reading the rows

- A strand-ambiguous pair (A/T, C/G) whose orientation no reference record confirms carries `strand_unconfirmed` (23
  variants): a genotype file may name the two versions the other way round, so two of the same letter get no direction. One of each is
  one copy either way, and keeps its direction.
- The gene named is the paper's label for the spot, never a causal claim.
- Ancestry: eye colour and tanning come from European participants, skin lightness from East Asian ones; transfer to
  other populations is not established.

## Quotes, and what checked them

Each study row quotes its line of the source paper's table (Table 1, ST4 or Supplementary Data 4). `curate check
quotes` located them in the cached articles and supplements (`../quote_sources.csv`). The enricher's literature pass
reads the articles' text, not their supplements, so it finds few of them; that is the reach of the pass, not wrong
quotes.

Licences: Kim 2024 and Visconti 2018 are CC BY (Nature Communications); Simcoe 2021 (Science Advances) is CC BY-NC,
which forbids commercial reuse of its text. The module declares CC-BY-4.0 for its own work, as Big Five does beside its
CC BY-NC-ND anchor; the eye colour rows quote Simcoe's table lines, whose own non-commercial terms still apply. Hysi 2018 (Nature Genetics) records no
licence: it is not open access, and the hair colour rows quote lines of its supplementary Table S2, whose publisher's
terms apply to that text.

## Files

| Table | What it holds |
|---|---|
| `variants.csv` | 426 variants, 1278 lines |
| `studies.csv` | the study rows, each with its table, verbatim quote and ancestry |
| `model_terms.csv` | the eye and hair colour model: one figure per DNA place and colour, and one constant per colour |
| `meta.csv` | which colours each model tells apart, and the colour the others are measured against (blue eyes, blond hair) |
| `resolution.csv`, `literature.csv` | enricher-shaped and committed: coordinates and the citation checks travel with the module |

`verification.json` names the enricher and its version, and what it checked for this version.

## The predicted colours, for anyone checking this text

This part is for people checking our work, and nothing in it is needed to read a result. The files it names are in https://github.com/dna-seq/just-dna-curation.

- The hair counts are the rows of the table headed "chosen" in `docs/COLOUR_RESULT.md`, each divided by its row's sum. The eye counts are in its last section, "The eye model without rs1393350", and are cross-validated on the training people, not held out.
- "Could not tell" is the interval of the difference in mean AUC, which holds zero for both traits; for eyes that comparison was of the five-place model and is not quoted for the four places.
- The labelling rule is `docs/COLOUR_LABELS.md`; the data and what else was read of it, `docs/COLOUR_VALIDATION.md`.
- The held-out people are not read again, so no figure here is refreshed by a rerun on them.
- The model's figures are in `model_terms.csv` as they were fitted, per copy of the named letter on the forward strand. A place is named by its rs number alone, because the fit's positions are an older genome build's. `scripts/colour_model/terms.py` wrote the table and checked it against the fitted model on 2,000 drawn genotypes.
- In the fit and in the test, a place a person's file lacked took the training people's average. A program that gives no probability when a place is missing, as this format does, was not what the figures above were measured with.
