# Gut, liver and teeth (version 0.3.17)

This module reads places in your DNA linked to fifteen traits of the gut, the gullet, the liver and the teeth: common
complaints such as haemorrhoids and gallstones, measures such as liver fat, and a few conditions a doctor treats.

Nothing here is a diagnosis. Almost every effect is small: diet, body weight, alcohol, smoking, age and dental care matter far
more than any spot here. A doctor or a dentist finds these conditions by examination, a scan or a test.

## What is in it

| Section | Trait | Variants | Tiers | Source |
|---|---|---|---|---|
| Gut | Diverticular disease | 133 | A 2, B 131 | Wu 2023 (PMID 37492107) |
| Gut | Haemorrhoids | 100 | B 100 | Zheng 2021 (PMID 33888516) |
| Gut | Inguinal hernia | 71 | A 29, B 42 | Fadista 2022 (PMID 35680855) |
| Gut | Stool frequency | 12 | A 1, B 11 | Bonfiglio 2021 (PMID 34957435) |
| Gut | Irritable bowel syndrome | 5 | A 5 | Eijsbouts 2021 (PMID 34741163) |
| Gullet | Barrett's oesophagus or gullet cancer | 17 | B 17 | Schröder 2023 (PMID 35882562) |
| Gullet | Eosinophilic oesophagitis | 10 | B 10 | Chang 2022 (PMID 34506852) |
| Liver | Gallstones | 56 | S 1, A 28, B 27 | Fairfield 2022 (PMID 34651315) |
| Liver | Primary biliary cholangitis | 38 | A 8, B 30 | Cordell 2021 (PMID 34033851) |
| Liver | Fatty liver | 17 | B 17 | Chen 2023 (PMID 37709864) |
| Liver | Liver fat estimated from blood tests, lower confidence | 82 | C 82 | Miao 2022 (PMID 35047847) |
| Liver | Alcohol-related cirrhosis | 4 | B 4 | Schwantes-An 2021 (PMID 32853455) |
| Liver | Liver iron | 3 | A 3 | Wilman 2019 (PMID 31226389) |
| Liver | Blood bilirubin | 1 | A 1 | Coltell 2019 (PMID 30621171), Johnson 2009 (PMID 19414484) |
| Teeth | Tooth decay | 2 | B 2 | Shungin 2019 (PMID 31235808) |
| Teeth | Tooth decay or dentures (self-reported), lower confidence | 41 | C 41 | Shungin 2019 (PMID 31235808) |
| Teeth | Tooth development in children | 1 | B 1 | Grgic 2023 (PMID 36437532) |
| Teeth | Tooth development with baby-tooth counts, lower confidence | 2 | C 2 | Grgic 2023 (PMID 36437532) |

Every variant is a genome-wide significant lead of its study. S: the odds at least double, and another group confirms it.
A: confirmed in an independent sample, same version and direction. B: not confirmed that way, and the text says so.
C: lower confidence, shown in a section of its own whose title says so, and never counted in any total of raised or lowered risk.

## What each trait is

Each entry says what the trait is, what the study measured, and the main limit. The report lists one section per trait.

**Gut**

- **Diverticular disease:** small pouches in the wall of the large bowel that can become inflamed. The study compared 78,399
  people with the disease with 645,973 without, in UK Biobank, FinnGen and BioVU. Pouches are common with age, and most
  people never have symptoms.
- **Haemorrhoids:** swollen veins in and around the back passage that can bleed or itch. The study pooled five large groups,
  23andMe and UK Biobank among them. Mild ones are very common and often never recorded.
- **Inguinal hernia:** tissue pushing through a weak spot in the belly wall near the groin, far more common in men. The study
  used UK Biobank and groups in Finland, Estonia and Denmark. A doctor assesses a hernia.
- **Stool frequency:** how many times a day a person opens their bowels, as they reported it themselves. Each spot shifts this
  by a tiny fraction; diet, fluids and medicines matter far more.
- **Irritable bowel syndrome:** IBS for short, a long-lasting bowel complaint, belly pain with diarrhoea, constipation or both, with no
  visible damage. The study compared 53,400 people with IBS, by symptom questionnaire, their own report of a diagnosis or
  health records, with 433,201 without.
  Its causes are not well understood, and twin studies disagree on how much genes matter.

**Gullet**

- **Barrett's oesophagus or gullet cancer:** in Barrett's oesophagus the lining of the lower gullet changes after years of acid reflux. The study took
  11,208 people with it together with 5,582 people who had one type of gullet cancer (adenocarcinoma), and compared them with 32,476 people who had neither. So every figure here is for having either
  condition, never for one of them alone. Barrett's oesophagus slightly raises the chance of gullet cancer, so doctors may
  watch it with repeat camera tests.
- **Eosinophilic oesophagitis:** an allergic inflammation of the gullet that makes swallowing hard, often in children and
  young adults. The study compared 1,930 diagnosed people with 13,634 without; it is small, and its findings are not yet
  confirmed elsewhere.

**Liver and gallbladder**

- **Gallstones:** hard lumps that form in the gallbladder from bile; many cause no symptoms. The study compared 28,627 people
  with gallstones in UK Biobank with 348,373 without, and checked the leads in FinnGen.
  About a third of the spots stood out only when the two were read together: 43,639 people with gallstones and 506,798 without.
- **Primary biliary cholangitis (PBC):** a rare long-term condition in which the body's own immune system slowly damages the
  small bile ducts in the liver; it mostly affects women. The study compared 8,021 diagnosed people with 16,489 without.
  Even with risk versions, very few people develop it.
- **Fatty liver:** fat building up in the liver, the condition once called NAFLD and now MASLD. The 17 spots were found in
  people with fatty liver seen on a CT or MRI scan or recorded as a diagnosis; the size given for each is how much more or
  less liver fat went with it on an MRI scan in UK Biobank. That amount is a measure, not a diagnosis.
- **Liver fat estimated from blood tests, lower confidence:** spots from a study in which nobody's liver was scanned:
  28,396 UK Biobank participants were classed as having fatty liver, and 108,652 as not, from a score built on blood tests
  and body measures. A score like that misclassifies many people, so these spots are lower confidence and shown apart.
- **Alcohol-related cirrhosis:** scarring of the liver from heavy drinking. The study compared heavy drinkers who developed
  cirrhosis (2,071) with heavy drinkers who did not (10,444). Without heavy drinking these spots say little.
- **Liver iron:** the amount of iron stored in the liver, measured by a magnetic resonance imaging (MRI) scan in 8,289 people. Too much iron over
  years can harm the liver; a blood test of iron and ferritin checks it.
- **Blood bilirubin:** bilirubin is the yellow pigment left when old red blood cells are broken down; the liver clears it
  with the enzyme the UGT1A1 gene makes. One spot near that gene, measured in 430 people in Spain, who
  all had metabolic syndrome, and confirmed in 9,464 in
  the USA, the Netherlands and Iceland. Gilbert's syndrome is a common and harmless tendency to higher bilirubin, usually
  caused by a change in UGT1A1 itself. This spot is a marker that often travels with that change; it cannot confirm or
  rule out the condition. Fasting, illness, alcohol and some medicines change bilirubin too.

**Teeth**

- **Tooth decay:** the number of decayed, missing and filled tooth surfaces a dentist counted, in 26,792 people. Brushing,
  fluoride, sugar and dental visits matter far more than these spots.
- **Tooth decay or dentures (self-reported), lower confidence:** spots found only when dentist-counted decay was combined
  with UK Biobank participants saying whether they wear dentures (77,714 did, 383,317 did not). Dentures have many causes
  besides decay, such as gum disease and injury, so these spots are lower confidence and shown apart.
- **Tooth development in children:** how far a child's teeth have formed for their age, scored on a dental X-ray in 2,793
  children aged about 10 in Rotterdam. It was measured in children only and says nothing about adult teeth. The one spot
  was not confirmed on its own in a second group of children, only through baby-tooth counts.
- **Tooth development with baby-tooth counts, lower confidence:** spots that passed the genome-wide bar only when the
  X-ray study was combined with counts of how many teeth infants had (in two other studies), so they are shown apart.

## The largest effects

- **ABCG8 rs11887534 (D19H), gallstones:** 2.01 times the odds per copy in UK Biobank, 2.29 in FinnGen.
- **PNPLA3 rs2294915, alcohol-related cirrhosis:** 2.07 times the odds per copy, in heavy drinkers.
- **RHOG rs147702004, eosinophilic oesophagitis:** 1.95 times the odds per copy, in one study not yet confirmed elsewhere.
- **HFE rs1800562 (C282Y), liver iron:** 0.41 standard deviations more liver iron per copy. Two copies are the commonest
  cause of hereditary iron overload; two blood tests, ferritin and transferrin saturation, check it.
- **UGT1A1 rs6742078, blood bilirubin:** one copy of T goes with about 27 % more bilirubin, two copies with about 61 % more,
  in 9,464 people. The marker often travels with a change linked to Gilbert's syndrome, but cannot confirm or rule it out.
- **TM6SF2 and PNPLA3, fatty liver:** 0.28 and 0.20 standard deviations more liver fat per copy.
- **The rest:** two more spots for eosinophilic oesophagitis, rs61894547 and rs143457388, change the odds by about 1.8 times.
  Every other spot changes them by at most 1.6 times per copy, most by under 1.2 times.

No result here is added up with another. The one polygenic score, for gallstones, is a published one and stands apart.

## How common is it

How many people have or get each condition, so that "higher odds" means something. Each figure is for the people named beside it, and it may
differ where you live. "Have it now" and "get it in their lifetime" are different questions. Do not multiply a percentage here by the odds of a
DNA spot: the answer would be wrong. A section with no line has no figure we could use, or measures something that everyone has.

| Report section | How common | Population | Source |
|---|---|---|---|
| Haemorrhoids | about 1 in 4 have had them | 150 studies worldwide; clinic patients and pregnant women are among them, so probably fewer in people at large | PMID 41450176 |
| Diverticular disease | over 5 in 100 are in hospital with an inflamed pouch once in their lifetime | New Zealand, aged 30 and over; many more have pouches without knowing | PMID 31396759 |
| Fatty liver | about 30 in 100 adults have it now; 37 in 100 men and 26 in 100 women over all ages | worldwide, not caused by alcohol | PMID 39094335 |
| Gallstones | 8 in 100 women and 5 in 100 men have them now; at 60, 25 and 15 have or had them | worldwide; at 60, 556 people in Stockholm | PMID 38382725, PMID 8578175 |
| Irritable bowel syndrome | 12 in 100 women and 9 in 100 men by one definition; 4 in 100 overall by a stricter, newer one | adults, more than 30 countries | PMID 32702295 |
| Inguinal hernia | 27 to 43 in 100 men and 3 to 6 in 100 women have an operation for it in their lifetime | Oxford, England, 1976 to 1986, and one county in Minnesota, 1989 to 2008 | PMID 8921464, PMID 23388353 |
| Primary biliary cholangitis | about 2 in 10,000 | 25 countries | PMID 40398833 |
| Barrett's oesophagus or gullet cancer | about 1 in 100 without risk signs and 6 in 100 over 50 have Barrett's | worldwide, seen through a camera; the cancer is not counted here | PMID 31152737 |
| Tooth decay | about 28 in 100 have untreated decay in their adult teeth now | worldwide, 2021, all ages | PMID 40024264 |
| Eosinophilic oesophagitis | about 4 in 10,000 | 15 countries; found more often in recent years | PMID 37331411 |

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
| Liver fat estimated from blood tests, lower confidence | not yet found | not yet found | Unknown: no figure for liver fat estimated from blood tests; the twin figure is for liver fat measured by MRI |
| Haemorrhoids | 56 to 61 % (2,060 pairs of women twins in the United Kingdom) | about 5 % | Moderate to high overall: common spots together explain about 5 % of the differences |
| Gallstones | about 29 % (symptomatic gallstones, one family study) | not yet found | Low to moderate (genes overall; common spots not yet found) |
| Inguinal hernia | not yet found | about 12 % (a share of the underlying risk; the paper's other two methods give lower values) | Low to moderate |
| Diverticular disease | 36 to 46 % (family studies, from brothers and sisters; the best single figure is about 41 %) | about 11 % (European) | Low to moderate |
| Stool frequency | not yet found | about 7 % | Low |
| Primary biliary cholangitis | not yet found, though among identical twins both are affected in 63 % of pairs, so what is inherited is far larger than what common spots see | 21 % (a share of the underlying risk, from common spots in a Japanese sample; this module's rows come from European studies) | Moderate |
| Tooth decay or dentures (self-reported), lower confidence | not yet found | about 9 % (decayed or filled tooth surfaces combined with denture use) | Low |
| Fatty liver | about 52 % (twins, liver fat measured by MRI; the true figure could be from 31 to 73 %) | not yet found | Moderate (genes overall; common spots not yet found) |
| Barrett's oesophagus or gullet cancer | not yet found | Barrett's oesophagus: about 17 % (a share of the underlying risk, if 1.6 % of people get it in their lifetime); Gullet cancer: about 12 % | Low to moderate |
| Liver iron | not yet found | about 7 % | Low |
| Eosinophilic oesophagitis | 14.5 % (63 affected twins and triplets) | about 19 % | Low: what the family shared explained 81 % in that small study, far more than genes |
| Tooth decay | 49.1 % to 62.7 % (up to 41,678 Swedish twins aged 7 to 97, their decay read from dental records) | not yet found for decay alone, and the same twin study says the known spots account for under 2 % of it | High overall, and common spots see very little of it |
| Irritable bowel syndrome | 0 to 57 % (twins, twin studies disagree widely) | about 6 % | Uncertain: studies disagree |
| Alcohol-related cirrhosis | 50 % (15,924 twin pairs followed into their seventies; most of what is inherited is the liability to alcoholism itself rather than to the liver damage) | not yet found | Moderate |
| Blood bilirubin | about 49 % (family studies, Framingham families; much of it sits at the UGT1A1 gene) | not yet found | Moderate (genes overall; common spots not yet found) |
| Tooth development with baby-tooth counts, lower confidence | not yet found | about 25 % (number of baby teeth in infancy, the lower-confidence measure; for development seen on X-rays a small twin study gives about 43 %) | Low to moderate |
| Tooth development in children | about 43 % (58 pairs of twins, teeth read from X-rays; what the twins shared at home explained about half; one small study from 1997, read from its abstract) | not yet found | Uncertain: one small twin study |

Where a share from common DNA spots is known, it is low: most of the differences between people come from something
other than these spots. Most family and twin figures are higher because they count all inherited influences. For eosinophilic oesophagitis the twin figure is lower: it comes from only 63 twins and triplets. Bilirubin is
the exception: much of its inherited part sits at the one gene this module reads.

## What changed in 0.3.17

- **209 results now say that their figure is for each copy.** They are the results for diverticular disease, inguinal hernia and irritable bowel syndrome that show a figure. Before,
  someone with two copies saw the same figure as someone with one, and the text said that the study does not state how the two compare. The studies name the
  programs they used, BOLT-LMM and SAIGE, and the programs' own manual and paper say that they count copies. The articles do not say it in a sentence.
- No spot, figure or direction of a result changed.

## What changed in 0.3.16

- **Two results now have their next step marked.** For people with two copies of the version at rs1800562 (C282Y) or rs28929474 (the Z version of alpha-1 antitrypsin), the
  report can list the result among those to confirm with a doctor, with the step beside it: two blood tests for iron at the first, and a blood test for
  alpha-1 antitrypsin at the second.
- No spot, figure or direction of a result changed.

The public version 0.3.15 is 0.3.14, rebuilt by the registry with the same content.

## What changed in 0.3.14

- **One statement was out of date and is corrected.** At rs1799945 (H63D), earlier versions said that this HFE version helps to cause inherited iron overload.
  The European liver guideline of 2022 no longer counts it as a cause on its own.
- **Four results now say what a guideline says about them:**
  - rs1800562 (C282Y), two copies: which two blood tests diagnose iron overload, that early treatment prevents harm, and that relatives can be tested.
  - rs28929474 (the Z version of alpha-1 antitrypsin): what one copy and two copies mean, and that relatives can be offered a test once a test confirms the version.
  - rs6742078 (UGT1A1): a proper gene test should be offered before the cancer medicine irinotecan, and this marker cannot take its place.
  - rs738408 (PNPLA3): the European guideline does not yet use this gene to decide anyone's care.
- **Six hernia results at spots on the X chromosome no longer count copies wrongly for men.** Two equal letters in a person's file mean two copies with two X chromosomes and one copy with
  one X, as most men have. Earlier versions told everyone "two copies". The spots are
  rs35318931, rs56976399, rs5905042, rs5934505, rs6608476 and rs7890102.
- No spot, figure or direction of a result changed.

Version 0.3.13 was a test build and was never released.

## What changed in 0.3.12

- **Haemorrhoids and eosinophilic oesophagitis now have a figure from twins or families,** where the table said "not yet found".
- **A new table says how common each condition is,** with the people each figure comes from.
- No spot, figure or direction of a result changed.

## What changed in 0.3.11

- **Repeat tests are told more fully.** Seven gallstone spots say what a separate Finnish group found. Four spots for stool
  frequency say what a later study of 100,640 East Asian people showed. Forty-two hernia spots say how the four follow-up groups pointed.
- **Tooth development seen on X-rays has a figure from twins,** about 43 %, from one small study.
- No spot, figure or direction of a result changed.

## What changed in 0.3.10

- **The Barrett's section says that it covers two conditions.** Its study counted people with Barrett's oesophagus and people with gullet
  cancer together, so the section and its headlines now say "either condition". Earlier headlines named only Barrett's.
- No figure or direction changed.

Version 0.3.9 was made by the registry itself when its file format changed. It has the same content as 0.3.8.

## What changed in 0.3.8

- **Several statements about the studies were false and are corrected.** No result changed its direction.
  - Barrett's oesophagus: the study's 16,790 people were 11,208 with the condition and 5,582 with gullet cancer.
  - Liver fat estimated from blood tests: people were classed by a score from blood tests and body measures, and not by a diagnosis.
  - Diverticular disease: 37 study lines rest on two biobanks and not three, so they count fewer people with the disease.
  - Groin hernia: 19 spots now say where one of the follow-up groups had no result.
  - rs2186797, haemorrhoids: a sentence on how many groups agreed is gone, because the study's own table contradicts itself there.
- **Every gallstone headline with a figure says "/copy".**
- The gallstone score's note says that it was built and tested in the same biobank.
- No spot was added or removed.

## What changed in 0.3.7

- **At thirty spots your file cannot always settle the result, and the headline now says so.** The two letters at these spots mirror
  each other on the two strands of DNA. For two of the same letter the headline reads "cannot be matched". Someone with one of
  each letter carries one copy either way, and keeps their result. Three of the thirty are newly marked: rs11601860, rs12419634
  and rs2912053.
- **Liver fat estimated from blood tests:** the headlines give the direction and the number of copies, without a figure. The study
  does not say how two copies compare with one, so the report no longer doubles its figure.
- The headlines name eosinophilic oesophagitis and irritable bowel syndrome in full, and those for eosinophilic oesophagitis
  and biliary cholangitis say "higher" or "lower".
- The texts no longer print P values, and the study details name no software.
- No spot was added or removed, and no study's figure changed.

## What changed in 0.3.6

- **One spot could give the wrong result, and is corrected.** It is on chromosome 10 near the VSTM4 gene, for
  diverticular disease, and was listed as rs5784791. People there differ by one added letter. Earlier versions listed
  that change and also its reverse, which nobody was found to carry, so a report could match a person to the wrong one.
  The study's figure is unchanged. If you read an earlier report, look at this one again.
- **One small polygenic score, for gallstones: PGS001174.** A polygenic score adds up many spots into one number and
  ranks a person within a reference group. This one reads 970 spots. It was built in
  269,704 people of European ancestry in UK Biobank and tested in 67,425 others from the same biobank, so it may do less well
  elsewhere and says less about anyone else. A higher score means gallstones are more common. It is for
  research only, and it does not say that you have them or will get them.
- **How each study was done is said in plainer words.** The versions between 0.3.3 and this one were the registry's own recompiles and carried no change of ours.

## What changed in 0.3.3

0.3.2 was held in review and never released; 0.3.3 carries its additions with the bilirubin marker worded as a marker.

- **Blood bilirubin**: UGT1A1 rs6742078, tier A, a marker that often travels with the change linked to Gilbert's
  syndrome; its headline in mg/dL of blood bilirubin per copy.
- **Tooth development in children** (IRX5, tier B) and a lower-confidence section of two spots found with baby-tooth
  counts (IGF2BP3, PAX9, tier C), from Grgic 2023.

## What changed in 0.3.1

- **Headlines give the direction, not a coefficient.** Where a study measured its trait in standard deviations or on its
  own scale, the headline now says only which way and how many copies ("Lighter hair: 2 A"); the study's value stays in the
  details and in the report's bar. Odds ratios stay in their headlines.

## What changed in 0.3.0

- Two lower-confidence sections, each apart and counted in no total: liver fat estimated from blood tests (82 spots, Miao
  2022) and tooth decay or dentures as people reported them (41 spots, Shungin 2019).
- Primary biliary cholangitis is spelled out in its headlines.

## What changed in 0.2.0

- Nine traits added: gallstones, irritable bowel syndrome, inguinal hernia, primary biliary cholangitis, Barrett's
  oesophagus, eosinophilic oesophagitis, stool frequency, alcohol-related cirrhosis and tooth decay (215 variants).
- Five spots that are leads for two of the module's traits carry both studies and say so.
- Tooth decay shows only the two spots found where a dentist counted the decay.

## Limits

- The studies were done almost entirely in people of European ancestry.
- For fatty liver, the size of each effect is the MRI liver fat in UK Biobank, not a diagnosis of fatty liver disease.
- Thirty spots have a letter pair that reads the same on both DNA strands, and are marked so.
- Tooth development was measured in children only, on dental X-rays; it says nothing about adult teeth.

Made with AI help; no human has reviewed the rows.
