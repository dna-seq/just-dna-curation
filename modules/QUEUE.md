# Module queue

Highest priority first. A curator session takes the first module with no holder, writes its seat
name (`curator`, `curator-2`) in `holder`, and clears it when it stops (done, blocked, or the person moved it). One module,
one curator at a time: two sessions writing one module's rows would overwrite each other.

| Priority | Module | Holder | State |
|---|---|---|---|
| 1 | coronary | | 2.4.19 in production, 351 spots (29 Dec), with three next steps marked |
| 2 | big_five_personality_snps | | 3.2.20 in production (27 Dec) |
| 3 | sleep_rhythm_quirks | | 1.0.22 in production (just-dna-seq, 2 Jan): the README says how common the conditions are and what the evidence letters mean, and the left-handedness texts are reworded; before it 1.0.21 (30 Dec) |
| 4 | skin_looks | curator | 0.5.5 on the test registry (2 Jan): 31 spots name the gene they most likely act on; waiting for its page and review; 0.5.4 in production (just-dna-seq, 1 Jan) with the predicted eye and hair colour: seven of seven people get an eye colour, six a hair colour; before it 0.4.14 (29 Dec); no wrinkles section: the paper that could have reopened it reports perceived facial age (1bee3752) |
| 5 | eyes_ears | curator | 0.3.14 in production, 643 spots (29 Dec), with two next steps marked |
| 6 | gut_liver_teeth | curator | 0.3.17 in production (29 Dec), with two next steps marked and "per copy" in the headlines at 209 more spots |
| 7 | bones_joints_pain | curator | 0.1.11 on the test registry (2 Jan): 258 spots name the gene they most likely act on; waiting for its page and review; 0.1.9 in production (27 Dec) |
| 8 | heart_vessels | curator | 0.1.8 on the test registry (2 Jan): 35 spots name the gene they most likely act on; waiting for its page and review; 0.1.7 in production (just-dna-seq, 2 Jan): blood pressure and atrial fibrillation, its README now with how common each condition is and what the evidence letters mean; the other traits follow |
| 9 | brain_ageing | curator | 0.1.7 on the test registry (2 Jan): 75 spots name the gene they most likely act on; waiting for its page and review; 0.1.6 in production (1 Jan): one Parkinson's figure reads 0.94; before it 0.1.4 in production (26 Dec) |
| 10 | mood_mind_habits | curator | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 11 | immune_inflammation | curator | on hold on Anton's word (28 Dec: the chart's figures and the cat and dog reports come first); was ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 12 | metabolism_kidneys | curator | 0.1.8 on the test registry (2 Jan): 122 spots name the gene they most likely act on; waiting for its page and review; 0.1.7 in production (just-dna-seq, 2 Jan): urate, kidney stones and type 2 diabetes, its README now with how common each condition is and what the evidence letters mean; the other traits follow |
| 13 | cancer_risk | curator | 0.1.1 in production, its first public version (just-dna-seq, 28 Dec), a research report: prostate cancer only, each result a study's estimate; the other cancers follow |
| 14 | lipidmetabolism | | 3.0.19 in production (2 Jan): the README says how common the conditions are and what the evidence letters mean, the tables unchanged; before it 3.0.18 (1 Jan): two copies of the two PCSK9 stop changes print no figure; before it 3.0.17 in production (29 Dec), with the step marked at two results |
| 15 | thrombophilia | | 3.0.17 in production (1 Jan): one figure reads 1.038; before it 3.0.16 in production (just-dna-seq, 29 Dec): two results with their next step marked, and headlines that say what each figure counts |
| 16 | vo2max | | 3.0.7 in production (just-dna-seq, 26 Dec), the three deletions written backwards corrected; 152 variants, weak evidence flagged |
| 17 | risk_impulsivity_snps | | not assessed: antonkulaga/risk_impulsivity_snps 2.0.4 on the main registry (474 variants); pull, check against the shared standard, re-curate |
| 18 | longevitymap | | 3.1.0 in production (just-dna-seq, 28 Dec): the report explains the evidence tiers; rows as re-curated in 3.0.1; not pulled into this repository yet |
| 19 | cognitive_intelligence | | 3.0.6 in production (26 Dec) |
| 20 | aggression_anger_snps | | not assessed: antonkulaga/aggression_anger_snps 2.0.4 (28 variants) |
| 21 | bodybuilding | | 2.0.9 in production, 244 variants (26 Dec) |
| 22 | superhuman | | not assessed: just-dna-seq/superhuman 2.4.3 |
| 23 | smell | | not assessed: antonkulaga/smell 0.1.3 |
| 24 | statin_response | curator | 0.3.10 in production (just-dna-seq, 2 Jan): the README says what the evidence letters mean, two study units made exact (0.3.9 was the registry's own rebuild); next: the direction of the SLCO1B1 medicine rows |
| 25 | drug_response | curator | seven medicines through CYP2C19 in production (0.2.1 of 27 Dec, republished by the registry as 0.2.2); no new release: on seven real genomes CYP2D6 cannot be read and TPMT gives no called pair, so their thirteen medicines wait (0.3.3 on the test registry is the record); 0.3.4 waits for Anton's answer; 0.3.5, which adds fluorouracil and capecitabine at three places of DPYD, is on the test registry; its report passed the review on 30 Dec, and production waits for Anton's answer on places a file leaves out (https://github.com/longevity-genie/desk/issues/292) |
| 26 | dog_traits | curator | 0.1.15 in production (2 Jan): 163 places in 142 genes, with the seventeenth batch, five new sections on the blood and how it clots; 0.1.17 with the eighteenth and nineteenth batches (185 places in 149 genes: four new sections on storage illnesses, eight places in the dystrophin gene) is on the test registry (2 Jan), waiting for its page and review; 0.1.16 gets no page of its own; read on 24 public dogs, five of which carry a change at a place added in 0.1.13 and none at one added since; 0.1.11 (1 Jan) corrected the Sloughi blindness place, which versions up to 0.1.9 missed |
| 27 | cat_traits | curator | 0.1.4 in production 29 Dec (38 places, 26 genes; 0.1.3 was the first release the same day), cleared on a run of six real cats |
| 28 | reproductive_health | | on hold on Anton's word (28 Dec: the chart's figures and the cat and dog reports come first); then waits for REQUIREMENTS.md: endometriosis, uterine fibroids, polycystic ovary syndrome, heavy periods, prolapse and enlarged prostate fit no module (the scout, 28 Dec); studies in `scout/leads/largest-study-per-illness.tsv`; the name is a working one |

States: `waits for REQUIREMENTS.md`, `ready`, `curating`, `blocked: <why>`, `done <version>`.
