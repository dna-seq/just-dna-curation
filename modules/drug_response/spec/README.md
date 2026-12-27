# Medicines (version 0.2.1)

How inherited differences in the genes that switch a medicine on, or clear it away, change what that medicine does.
This version answers for seven medicines that one gene, CYP2C19, helps to handle: the anti-clotting medicine **clopidogrel**, the stomach-acid
blockers **omeprazole, lansoprazole, pantoprazole and dexlansoprazole**, and the antidepressants **citalopram and escitalopram**. It says what this
test can tell about each of them, and what is worth discussing with whoever prescribes it.

**Not medical advice.** Nothing here decides whether somebody takes, changes or stops a medicine. That is the
prescriber's to decide, with the whole picture in front of them. Nothing here is added up: each medicine, and each
reason a medicine is given, is its own separate answer.

## What each section is

- **Clopidogrel: how well your body switches it on:** clopidogrel arrives switched off, and the body has to switch it
  on before it can thin the blood. The gene CYP2C19 does most of that work. This section reads the two copies of
  CYP2C19 as a pair, because one working copy and one that does not work say something different from two of either,
  and gives the prescribing advice of the guideline for CYP2C19 and clopidogrel, 2022 update, written by the
  international group that writes prescribing guidelines (CPIC). The advice differs
  by the reason the medicine is given, so each result is answered three times: once for a heart attack, unstable chest
  pain, a stent or a balloon opening of a heart artery; once for another heart or circulation reason; and once for a
  stroke, a mini-stroke or a procedure on the arteries of the brain or neck. Where the guideline gives no advice for a
  pair in one of those settings, the section says so, rather than carrying another setting's advice across.
- **Stomach-acid blockers: how fast your body clears them:** here CYP2C19 does not switch the medicine on, it breaks it down. When the enzyme works fast, less
  of the medicine stays in the blood and it may work less well. When it works slowly, more stays: the medicine is more likely to work, and long use may
  carry more side effects. The advice is CPIC's of 2020. Each result is answered once, and the answer says where the advice
  depends on the reason, such as treating the stomach bacterium H. pylori.
- **Citalopram and escitalopram: how fast your body clears them:** CYP2C19 breaks these antidepressants down too. The section gives CPIC's advice of 2023
  for each pair, among them when the prescriber may consider another antidepressant or a lower dose. Each result is answered once.

## How heritable is it

One row per report section. Most sections of most modules give a heritable share: how much of the difference between
people comes from genes. This one gives none, and the reason is not a gap in the reading.

| Report section | Genes overall (twin or family studies) | Common DNA spots | What it means |
|---|---|---|---|
| Clopidogrel: how well your body switches it on | not applicable | not applicable | This report interprets a tested allele pair. It does not estimate how much response varies across a population |
| Stomach-acid blockers: how fast your body clears them | not applicable | not applicable | This report interprets a tested allele pair. It does not estimate how much response varies across a population |
| Citalopram and escitalopram: how fast your body clears them | not applicable | not applicable | This report interprets a tested allele pair. It does not estimate how much response varies across a population |

## What is in it

| Section | Gene | Versions of the gene this test can tell apart | Pairs answered | Evidence |
|---|---|---|---|---|
| Clopidogrel: how well your body switches it on | CYP2C19 | *1, *2, *3, *4, *17, *38 | 21 | the CPIC guideline for CYP2C19 and clopidogrel, 2022 update (PMID 35034351) |
| Stomach-acid blockers: how fast your body clears them | CYP2C19 | *1, *2, *3, *4, *17, *38 | 21 for each medicine | the CPIC guideline for CYP2C19 and the acid blockers, 2020 (PMID 32770672) |
| Citalopram and escitalopram: how fast your body clears them | CYP2C19 | *1, *2, *3, *4, *17, *38 | 21 for each medicine | the CPIC guideline for these antidepressants, 2023 update (PMID 37032427) |

For clopidogrel, each of the twenty-one pairs is answered in all three clinical settings, so that section holds sixty-three answers:
twenty-seven where the guideline's advice is strong, twenty-one where it is moderate, and fifteen where the guideline
gives no advice at all and says why. The six other medicines have twenty-one answers each, and the guideline gives advice for every one of them.

## What changed in 0.2.1

- **Clopidogrel's results are in plain words in the comparison table,** for example "Clopidogrel switched on much less". The table used to show the guideline's own technical sentence.
- No answer and no advice changed.

## What changed in 0.2.0

- **Six more medicines are answered,** all through the gene CYP2C19 that the module already read: omeprazole, lansoprazole, pantoprazole, dexlansoprazole,
  citalopram and escitalopram. Each has an answer for all twenty-one pairs.
- No answer for clopidogrel changed.

## What changed in 0.1.3

- **Most people who carry *2, the commonest version that does not work, now get their result.** Until this version
  they were told that the module does not list their combination, and saw no answer for clopidogrel. No wrong result
  was given; the result was withheld.
- The cause was in our copy of the gene version table. CPIC defines *2 with either of two letters at three places,
  among them rs3758581, where about nineteen copies in twenty hold the letter G. Our copy had no line for *2 at those
  places, which the software reads as "the reference letter", A. Both letters are now written at each of the three
  places, as CPIC allows, and likewise at the one such place of *4.
- No advice changed, and no result text of the fifteen earlier pairs beyond that sentence. Versions 0.1.1 and 0.1.2 in the catalog hold the same content as
  0.1.0.
- **One version is new: *38.** It holds the letter A at rs3758581 and none of the other changes, and CPIC counts it
  as working normally. A carrier of it got no result before. It adds six pairs, each answered in the three settings.
- The result texts no longer say how many places the test reads.

## What this test cannot see

This test reads seven places in CYP2C19 and can tell apart six versions of the gene: *1, *2, *3, *4, *17 and *38. Five
of the places tell the versions apart. The other two are read because the *2 version may hold either letter there. Other
versions exist, including rare ones that stop the gene working, and this test cannot see any of them.

So a result of *1/*1 means **none of the tested changes was found**, not that the gene is known to work normally.
Every such result says that in those words.

A genome file usually lists only the places where a person differs from the reference genome. So when one of those five
places is missing from a file, it may hold the reference letter, or it may not have been read at all. The tables here mark
all five as places that must be shown to have been read, and the report software handles a missing one as follows:

- In a whole-genome file, where other DNA close by was read and the place is not in a stretch that is hard to read, the
  place is taken to hold the reference letter. The report marks it **assumed**, says so beside the result, and says that
  a lab test can confirm it. An assumed place can be wrong: if a copy of *2 was missed there, the true result would be a
  less active one, and for a heart attack or a stent the guideline's advice would be different.
- Otherwise the result is **unknown**, and no pair of versions and no advice is given.

One of the five places, rs3758581, is a spot where most people differ from the reference genome, which is why "missing"
is never simply read as "ordinary".

## Where the evidence comes from

- **The prescribing advice** is CPIC's, quoted in each row's source note. It is read from the 2022 update of the guideline for clopidogrel, by clinical
  setting, from the 2020 guideline for the acid blockers, and from the 2023 update of the guideline for the antidepressants.
- **The gene version definitions and the pair-to-result tables** are CPIC's and PharmVar's, as published.
- No finding here is this project's own measurement.

## What it does not cover

Two other acid blockers, esomeprazole and rabeprazole, depend less on this gene, and the guideline gives no advice by genotype for them. Statins are answered in the separate statin response module, and SLCO1B1 is not read here. Other medicines and other
genes follow in later versions, each added only once its evidence has been read whole.
