# openSNP questions that match a call a shipped module makes (RM39 candidates)

For the lead, who asked on 2026-12-24 (654671461) which openSNP questions with enough answers match a call that a
shipped module actually makes. The scout lists candidates and the lead runs the checks. Counted 2026-12-25 from
`phenotypes_202504070100.csv` in the final openSNP dump.

**These counts are raw.** They are answers before any class rule is applied, before duplicate accounts are reduced
to one per person, and before the requirement that the person also uploaded a genotype file. Each class rule is
written before anything is counted, as for lactose. "Shipped" means the module has an export
(`quote_sources.csv`). A trait checked here may never also be described from this data (D43).

## Left out on purpose

- Eye colour, hair colour, tanning, freckling and skin: these are RM38's training labels (D43).
- Lactose intolerance: the lead has already checked it.
- Questions with no matching call in a shipped module:
  - Wake up preference (463) and the MEQ chronotype (110): sleep_rhythm_quirks has no chronotype trait.
  - The Alzheimer's parent question (291): brain_ageing is not shipped.
  - Coffee, earwax, cilantro and photic sneeze: the curiosity and food modules are not shipped.

## Candidates, most runnable first

**The variants each check rests on are in `check_variants.csv`** beside this file: one line per openSNP question,
module, report section and variant, 1,334 lines, read on 2026-12-25 from each module's exported `spec/variants.csv`.
The openSNP side rests on the same variants as they appear in each person's uploaded file. How many of them a typical
upload carries is not counted here: for lactose that coverage, not the call, was the finding.

| openSNP question | Answers | Raw split, as printed | Module and trait | Variants | Read |
|---|---|---|---|---|---|
| Handedness | 1,618 | 1,105 right-handed, 137 left-handed, the rest mixed or ambidextrous | sleep_rhythm_quirks, handedness | 36 left-handedness, 4 both hands | runnable: the most answers here; the expected effect per row is very small |
| Migraine, and Migraine frequency | 276; 368 | 112 no, about 123 yes in three aura classes; 147 none | bones_joints_pain, migraine | 119 | runnable: two questions, so one class rule must say how they combine for a person |
| Irritable Bowel Syndrome | 295 | 125 no, about 144 yes in four classes | gut_liver_teeth, ibs | 5 | runnable on answers; only five rows, so it can say little |
| Academic degree, and Highest Education | 322; 162 | degrees written as free text | cognitive_intelligence, how long people stayed in education | 6 | runnable once degree text is put into years or levels; openSNP contributors are far above average in education, which shrinks the range |
| Restless leg syndrome | 95 | 51 yes, 24 no, 15 possibly | sleep_rhythm_quirks, restless legs | 25 | small; "yes" outnumbers "no", so who answered is selected |
| Abnormal Blood Pressure | 242 | normal, low, prehypertension, hypertensive, in about six spellings | heart_vessels, systolic and diastolic pressure | 40; 42 | weaker: our rows predict a measured pressure, and the answer is a category, treated or not |
| Cholesterol; Hypertriglyceridemia | 163; 83 | high, normal, borderline, some figures | lipidmetabolism, LDL and triglycerides | 378; 425 | weak: "cholesterol" does not say which fraction, and statin use is not asked |
| Severe Acne; eczema | 45; 72 | mostly no or mild | skin_looks, acne and atopic dermatitis | 23; 81 | too few cases (these are not colour traits, so D43 does not exclude them) |
| Dupuytren's disease | 67 | 55 no, about 8 yes | bones_joints_pain, Dupuytren's disease | 84 | too few cases |
| Otosclerosis | 91 | 85 no, 4 or 5 yes | eyes_ears, otosclerosis | 27 | too few cases |
| Keratoconus Disease | 57 | 39 no, about 2 yes | eyes_ears, keratoconus | 34 | too few cases |
| Clotting disorder | 72 | 54 none; the rest a mixture (von Willebrand, factor V, DVT) | thrombophilia, the well-known inherited clotting changes | 5 | too few cases, and mostly not the conditions the module calls; "factor V" is answered twice |

**Recommendation:** handedness, migraine and IBS first. These are the three with a clear question, hundreds of
answers, and a trait our rows actually call. Education is next, once its text is classed.
