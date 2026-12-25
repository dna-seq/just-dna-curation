# Module queue

Highest priority first. A curator session takes the first module with no holder, writes its seat
name (`curator`, `curator-2`) in `holder`, and clears it when it stops (done, blocked, or the person moved it). One module,
one curator at a time: two sessions writing one module's rows would overwrite each other.

| Priority | Module | Holder | State |
|---|---|---|---|
| 1 | coronary | | 2.4.4 in production, a few headlines contradict their result; 2.4.8 corrects them and is cleared (25 Dec, ae27cc1e8); the production publish waits on Anton, https://github.com/longevity-genie/desk/issues/251 |
| 2 | big_five_personality_snps | | 3.2.8 in production (just-dna-seq, 20 Dec, d58d07d6), review passed on both genomes; 1,568 variants in ten plainly named sections |
| 3 | sleep_rhythm_quirks | | 1.0.8 in production (just-dna-seq, 20 Dec, c99f08c8), review passed on both genomes; 1.0.9 rebuilt on the polygon 24 Dec, its page held by the reviewer on the template's heritability labels |
| 4 | skin_looks | curator | 0.4.6 rebuilt on the polygon 24 Dec (36ecf09271ad, twelve places named in the sun-patch intro), its page held on a template link; 0.4.3 in production (just-dna-seq, 20 Dec, c99f08c8), review passed on both genomes; review fixes only — wrinkles settled, no section (1bee3752: the paper that could have reopened it reports perceived facial age, not wrinkling) |
| 5 | eyes_ears | curator | 0.3.0 in production (just-dna-seq, 21 Dec, 4c0b8a4d), reviewed on both genomes: eyes, ears and corneal biomechanics (Anton approved it 20 Dec and sent the supplement himself); the first module rebuilt on format 0.12 |
| 6 | gut_liver_teeth | curator | 0.3.3 in production (just-dna-seq, 19 Dec: bilirubin, tooth decay, liver iron); every first-release trait and both deferred ones written (liver iron 18 Dec, 3 rows, Wilman 2019); the research queue remains, recorded and not released |
| 7 | bones_joints_pain | curator | 0.1.0 in production (24 Dec) with three results reversed; 0.1.2 cleared (25 Dec); the production publish waits on Anton, https://github.com/longevity-genie/desk/issues/251 |
| 8 | heart_vessels | curator | 0.1.1 on the polygon (25 Dec), blood pressure only, 113 variants, its page being rendered; never in production; the other traits follow |
| 9 | brain_ageing | curator | written, 212 variants; 0.1.0 on the polygon (25 Dec, 52ad5f0b6), held: 11 epilepsy rows to correct, two of them reversed |
| 10 | mood_mind_habits | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 11 | immune_inflammation | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 12 | metabolism_kidneys | curator | 0.1.0 on the polygon (25 Dec), urate only, 348 variants, its page asked; never in production; the other traits follow |
| 13 | cancer_risk | | ready (requirements drafted 2026-12-13, Anton reads after, defaults in force); new, no published version; spec: no table yet |
| 14 | lipidmetabolism | | 3.0.10 rebuilt on the polygon 24 Dec (bf27f26dc693), never in production, its page held on the template's heritability labels; 3.0.6 in production (just-dna-seq, 20 Dec, 74a67a56: plain section names, no OR), replacing 3.0.4; review passed on both genomes |
| 15 | thrombophilia | | 3.0.2 in production (20 Dec, just-dna-seq, review passed on both genomes; the first version went out 16 Dec ahead of review on Anton's word); review fixes follow as patches |
| 16 | vo2max | | 3.0.3 in production with three deletions written backwards (rs770537744, rs765227758, rs769062995); 3.0.5 on the polygon held for them and for three training-gain headlines (25 Dec); 152 variants, weak evidence flagged |
| 17 | risk_impulsivity_snps | | not assessed: antonkulaga/risk_impulsivity_snps 2.0.4 on the main registry (474 variants); pull, check against the shared standard, re-curate |
| 18 | longevitymap | | 3.0.1 in production (just-dna-seq, 16 Dec), re-curated; reports on both genomes checked by the model-reviewer 14 Dec; open: the evidence-tier legend |
| 19 | cognitive_intelligence | | pulled and read (d367992f), Anton's "build on top of cognitive intelligence": 32 variants, 96 genotype rows, 32 papers, one per variant; 81 of 89 study lines GWAS, 8 candidate-gene with no p, no effect size and no population; hand-set weights on 60 rows (D9), conclusion_lay empty on all 96, no corpus note for any paper. RM35 |
| 20 | aggression_anger_snps | | not assessed: antonkulaga/aggression_anger_snps 2.0.4 (28 variants) |
| 21 | bodybuilding | | 2.0.3 in production (data of 2.0.1); 2.0.6 cleared, 244 variants; the production publish waits on Anton, https://github.com/longevity-genie/desk/issues/251 |
| 22 | superhuman | | not assessed: just-dna-seq/superhuman 2.4.3 |
| 23 | smell | | not assessed: antonkulaga/smell 0.1.3 |
| 24 | statin_response | curator | 0.2.1 in production 19 Dec as just-dna-seq/statin_response (dc1bce65), reviewed on both genomes and three test cases (model-reviewer 651970619); next: CYP2C9 and combined advice, deferred from 0.2.x |
| 25 | drug_response | curator | 0.1.2 in production, no result for most CYP2C19 *2 carriers; 0.1.3 on the polygon repairs it and adds *38 (25 Dec, 21 pairs over three contexts, 63 lines), its page in review; the other eleven panels are seeded and wait on vocab.yaml release_drugs |
| 26 | dog_traits | curator | the first module of another species (RM48), started 24 Dec on Anton's "go all in ... in parallel"; evidence by `docs/NON_HUMAN_MODULES.md`, not the human ladder; positions on CanFam3.1, confined to chromosomes 1-22 until the wider contig set ships with format 0.14; cannot be published until then, because a module cannot yet state its species |

States: `waits for REQUIREMENTS.md`, `ready`, `curating`, `blocked: <why>`, `done <version>`.
