# Your genes and medicines (version 0.1.3)

How inherited differences in the genes that switch a medicine on, or clear it away, change what that medicine does.
This first release answers one question: **what this test can say about clopidogrel**, the anti-clotting medicine, and
what is worth discussing with whoever prescribes it.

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

## How heritable is it

One row per report section. Most sections of most modules give a heritable share: how much of the difference between
people comes from genes. This one gives none, and the reason is not a gap in the reading.

| Report section | Genes overall (twin or family studies) | Common DNA spots | What it means |
|---|---|---|---|
| Clopidogrel: how well your body switches it on | not applicable | not applicable | This report interprets a tested allele pair. It does not estimate how much response varies across a population |

## What is in it

| Section | Gene | Versions of the gene this test can tell apart | Pairs answered | Evidence |
|---|---|---|---|---|
| Clopidogrel: how well your body switches it on | CYP2C19 | *1, *2, *3, *4, *17, *38 | 21 | the CPIC guideline for CYP2C19 and clopidogrel, 2022 update (PMID 35034351) |

Each of the twenty-one pairs is answered in all three clinical settings, so the section holds sixty-three answers:
twenty-seven where the guideline's advice is strong, twenty-one where it is moderate, and fifteen where the guideline
gives no advice at all and says why.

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

- **The prescribing advice** is CPIC's, read from the 2022 update of its CYP2C19 and clopidogrel guideline, by
  clinical setting, and quoted in each row's source note.
- **The gene version definitions and the pair-to-result tables** are CPIC's and PharmVar's, as published.
- No finding here is this project's own measurement.

## What it does not cover

Statins are answered in the separate statin response module, and SLCO1B1 is not read here. Other medicines and other
genes follow in later versions, each added only once its evidence has been read whole.
