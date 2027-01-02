# Skin and looks: curation progress

The curator's order of work for this module, and why that order.

## Next

- **The sun-patch section waits on the README**, which is the module seat's: `curate check rows skin_looks` fails
  on one line until its heritability table gains a row for the new section, and `curate export` refuses with it.
  Nothing else in the module is held by that.


- Facial wrinkles, Hamer 2018 (PMID 29555444), read 2026-12-16 (corpus/pmid-29555444.md): one genome-wide spot,
  rs10476781, and only in the meta-analysis of 4,112 people (replication P 0.08, minor allele 6 %, imputation 0.5). **Decided
  2026-12-16: no wrinkles section**, the default asked of the model-reviewer (650557217), who had not answered by the
  12:00 CET reply-by; an objection reopens it. Oh Kim 2021 (PMID 35349426, Korean) is abstract-only and not open access. The scout (bf5493ed) found no
  larger GWAS; Liu 2016's replicated MC1R facial-age result (PMID 27133870) was the one alternative. **Read
  2026-12-20 (corpus/pmid-27133870.md), and it does not reopen the section: it is not a wrinkles result.** The paper ran
  two scans, one on perceived facial age and one on wrinkling; only perceived facial age gave a signal, and wrinkling
  then appears as the sun-damage covariate that signal survives. So the wrinkles decision stands on its own evidence,
  and nothing is now waiting to reopen it.

  What the paper does hold is a perceived-facial-age claim, and it is **held, not dropped**, for two reasons that are
  both outside this module's reach today. Its replicated marker is a compound-heterozygosity construct over four
  functional MC1R variants, not a single variant: the row format cannot key a claim on a pair of gene versions yet
  (the same blocker as drug_response, RM27). And the four variants are not named in the abstract, which is all that
  could be fetched — `curate fetch` and the literature tools return the abstract, curl on the publisher PDF gives 403,
  headless Chromium meets a Cloudflare challenge, and no repository copy exists; its open access is bronze, free to
  read with no reuse grant. When the allele-pair format lands, this needs the full text before any row, and asking a
  person for it is the next fetch step.
- Atopic dermatitis, Budu-Aggrey 2023 (PMID 37794016), 2026-12-16 (the curator's skin/ad.py;
  corpus/pmid-37794016.md): the 81 European loci of Tables 1 and 2, its own section. Odds ratio per copy (within-cohort
  logistic regressions on allele dosage, Supplementary Methods). 23andMe Europeans (2.9 million, not a discovery cohort,
  Supplementary Data 2) replicate all 81 on the same side of 1: 77 at A; 4 at B where the table marks a 23andMe
  imputation batch effect (rs61816766, rs67766926, rs35570272, rs629326). Headline `Higher eczema odds: k E (×x/copy)`.
  Not taken: the 44 secondary signals (P < 1e-5) and Table 3's multi-ancestry loci.
- Acne, Teder-Laving 2023 (PMID 36922633), 2026-12-16 (the curator's skin/ac.py): its correction (PMID 37076744) changes
  only Fig. 3B's axis labels. Table 1's 23 loci (19 known, 4 novel), all tier B: one meta-analysis of EstBB, FinnGen
  and Lifelines (34,422 cases), no separate replication, the known loci's earlier GWAS not shown independent. No
  dosage model stated: `Acne risk: 1 C (OR 1.17)`, never per copy. rs12321 (C/G, 0.58 in 1000 Genomes) strand
  unconfirmed.
- Hand eczema, Rosenberg 2024 (PMID 38924601), 2026-12-16 (the curator's skin/he.py): one row, rs6011058 (20q13.33), tier
  B. The full text was refused to curl, the literature tools and headless Chromium (Cloudflare, 403); the figures come from
  the study's public summary statistics (GCST90429795, discovery): T, beta 0.2, P 2.957e-11, OR 1.22 computed as
  exp(beta) (SAIGE, case-control) and said so. The abstract says it replicated, without figures: A waits for the full
  text. The requirements' FLG rs61816761 is the paper's atopic dermatitis signal, not a hand eczema one: no row. Next:
  melanoma.
- Melanoma, Landi 2020 (PMID 32341527), 2026-12-16 (the curator's skin/mel.py): the direct melanoma GWAS (36,760 cases) in
  place of the requirements' Liyanage 2022 (PMID 34813871), a multi-trait analysis built on it; the plan review wants
  direct evidence. 54 loci: 45 new rows, all tier B (no separate replication sample); 8 variants shown for hair, eye or
  tanning keep their trait and gain the study and `locus_overlap:melanoma`, with no melanoma sentence in their text (asked
  of the model-reviewer); rs12523094 out (P 1.74e-6 by random effects). Odds ratio per copy, stated. Rows are written for
  the less common allele (`oriented_from`, 1/OR), so MITF rs149617956 reads `Higher melanoma odds: 1 A (×2.56/copy)`
  rather than "lower" for nearly everyone. Next: wrinkles (default: no section; settled 2026-12-20, see above).
- Eye colour (Simcoe 2021, PMID 33692100), 2026-12-14: the 50 autosomal Table 1 leads written, tier B (the
  curator's skin/eye.py; corpus/pmid-33692100.md). The scale is the paper's own Methods: self-rated 0 (blue) to 6
  (dark brown), positive beta browner (q1); headline `Browner eyes: k E (b points/copy)`. Desk
  https://github.com/longevity-genie/desk/issues/188 withdrawn: Anton uploaded the supplement (649792830), but per-SNP
  replication (table ST4) is a separate file not among it, so tier A waited for ST4 (read 2026-12-14, the Done list below). Open: tier S for the HERC2 spot
  (rs1129038, -2.605 per T) needs a source giving its predictive OR; the two X-chromosome leads (rs78542430,
  rs5957354) wait until the display for men's single copy is settled. Next for 0.2.0: tanning (Visconti 2018), its own
  section, then Liu 2015 skin colour in Europeans (scale and replication checked first), hair colour (Hysi 2018), MC1R.
- Red hair, second pass on Morgan 2018, 2026-12-15 (the curator's skin/red2.py, run after red.py). Its Methods fit a
  (log) additive model to every hair colour (corpus/pmid-30531825.md q19), so the first pass's "dosage model unknown" was
  wrong: the MC1R rows now say the OR is per copy; their headline without a value is the reviewer's to revisit. D84E
  rs1805006 resolved to A (Supplementary Tables 4 and 7) and added. Of the eight loci outside chromosome 16: new rows
  POMC rs76645364, ORAOV1 rs638640, TSPAN10 rs9747347, SIK1 rs672948 (A/T, strand unconfirmed); PKHD1 rs9463733 moved
  from hair colour (A) to red hair (B), the smaller P; RALY rs6059655 carries it as secondary evidence. Held: HERC2
  rs1129038 (printed A is the minor allele on neither strand) and MSX2 rs6876712 (printed T fits the reverse strand
  only). Still held from the first pass: V60L rs1805005, I182Hfs rs555179612, D294H rs1805009. All at B: UK Biobank only.
- Red hair, Morgan 2018 (PMID 30531825), 2026-12-14 (the curator's skin/red.py, run last after hysi.py): the MC1R
  variants of Table 2 (marginal, unconditioned OR) that are conditional signals in Supplementary Table 1 (the selection,
  its own conditional OR and P, a separate study) with the OR on the same side of 1 (model-reviewer 649882362, 649882910, 649892676): 6 new rows, tier B,
  `Red hair association: 1 T copy`, the OR only in the text as the study's comparison, effect_model unknown, no
  percentages or combined prediction. rs1805007 (R151C) is already a tier A hair colour row: Morgan added there as
  secondary evidence (`locus_overlap:red_hair`), the hair colour row kept primary since both P are censored bounds,
  flagged for review. Held: D84E rs1805006 (Table 2 prints A, Supplementary Table 1 T, strand unresolved), V60L rs1805005 (marginal 0.32 against conditional 3.255), I182Hfs rs555179612 (TC against
  the record's C/CC), and the Table 2 variants that are no conditional lead (rs3212379, S83P, V92M, T95M, R163Q, and
  D294H rs1805009, deferred). D84E and the non-MC1R loci: the second pass, above.
- Hair colour, Hysi 2018 (PMID 29662168), 2026-12-14 (the curator's skin/hysi_check.py, then hysi.py, run last after
  lightness, eye, tan, liu): Supplementary Table 2 from Nature's supplement (MOESM3), 127 rows. Out: the X lead
  (rs1266744, deferred), the indel rs142402773, the significant VisiGen reversal rs13082190 (CHL1, held for triage).
  One lead per 1 Mb cluster across gene names, the smaller P kept (model-reviewer 649824475): omitted rs10051152,
  rs10139386 (RAD51B's second, deferred), rs10818214, rs12706959, rs271205, rs61881798, rs6698338, rs72656294,
  rs7672648, rs7681907. 114 clusters: 106 hair colour rows (60 A by VisiGen same sign P < 0.05, Bonferroni noted; 46 B,
  seven nonsignificant reversals said inconclusive), 7 overlaps keep their trait with Hysi secondary, TPCN2 rs72917317
  shown as hair colour keeping tanning. The printed letter is the beta's allele (the KITLG check, the note); six letters
  on the reverse strand complemented from the GRCh38 record; no frequency stated; the model not stated as per copy, so
  `Darker hair: 1 T (+0.197 SD)`; rs80293268 direction only. The correction (PMID 31150021) concerns the author list.
  Next: MC1R red hair (Morgan 2018); the X-chromosome leads (eye, hair) wait on how a man's single copy is shown.
- Headlines say the direction in all skin traits (Anton 649813209): `Eyes bluer` / `Eyes browner`, `Tans worse` /
  `Tans better`, `Skin lighter` / `Skin darker`, `Lower photo saturation` (Liu); accepted by the reviewer (649821318).
- Skin colour in Europeans, Liu 2015 (PMID 25963972), 2026-12-14, option (a) (model-reviewer 649804986; the
  curator's skin/liu.py, run after eye.py and tan.py): MC1R rs4268748 the one new row, tier B (all three cohorts were
  discovery; NCDS gives P only), effect the Rotterdam photo saturation per copy (Table S2), lower = lighter, read from
  the paper's "lighter color-associated T allele" of IRF4 (it does not define the scale). SLC45A2 rs16891982, IRF4
  rs12203592, HERC2 rs12913832, ASIP rs6059655 keep their trait and carry Liu as secondary evidence
  (`locus_overlap:skin_colour`). Cohort sizes cited from Table S2 (3,456; 2,868), the differing counts in the note.
  Next: the two X-chromosome eye leads, hair colour (Hysi 2018), MC1R red hair.
- Done 2026-12-14 (the model-reviewer's three asks, 649796400, 649796159):
  1. Eye colour tiers from ST4 (Tables S1-S9, Anton's upload 649796018; corpus/pmid-33692100.md second reading): 27 at
     A (VisiGen P < 1.04e-3, the paper's corrected threshold, same sign), 21 inconclusive at B, 2 untested at B
     (rs141318671, rs348613), each text saying which. ST4's signs agree for all 48 tested leads where the text says 47;
     recorded in the note, unexplained by the paper.
  2. Tanning at B: Table 1 gives the replication P only; the Supplementary Information, Supplementary Data 2 and 3
     (fetched 2026-12-14) give no per-cohort direction, so tier A waits. Headline `Tanning response: k E (OR x/copy)`;
     the two Table 1 intervals that do not contain their OR (SLC45A2, TYR) are left out of every field.
  3. Shared variants: rs1126809 and rs16891982 shown as eye colour with the tanning study and `locus_overlap:tanning`;
     rs12203592 shown as tanning with the eye colour studies and `locus_overlap:eye_colour`; the other trait never
     counts as replication. Run eye.py, then tan.py.
- Tanning (Visconti 2018, PMID 29739929), 2026-12-14: Table 1's 20 replicated loci written (17 first, at A, now all at B, above; five
  independent European cohorts, 55,382 people; the curator's skin/tan.py; corpus/pmid-29739929.md). Headline `Poor
  tanning: k E (OR x/copy)`, OR for a low tan response. The other allele from the GRCh38 record (1000 Genomes EUR where
  multi-allelic). Held: rs1126809 (TYR), rs16891982 (SLC45A2), rs12203592 (IRF4) are eye colour rows too; which trait
  such a row displays is asked of the model-reviewer (one row per variant, REQUIREMENTS; the plan review's "displayed
  trait follows the release question").
- East Asian skin colour (Kim B 2024, PMID 38849341): the 15 lightness (L*) leads, tier B, built as 0.1.0; a research
  preview, labelled by population (lead 649792531). Redness (a*) and yellowness (b*) leads not taken.
- Plan review. First scope: eye colour and pigmentation, the population named; acne only after its correction is checked; melanoma apart from the curiosity summary, direct melanoma evidence only; wound microbiome out.
- All four (model-reviewer's plan review, 649633018, 2026-12-13, accepted): the displayed trait follows the release question, never the smaller P across traits, and no tier passes between traits; D only on convincing contrary evidence, inconclusive findings recorded apart; first release: direct genome-wide leads only, C and MTAG-only findings in a research queue; A upgrades wait while independence is unknown. These amend REQUIREMENTS.md's rules where they differ; to fold into the draft at its first row.
## Done

- **Actinic keratosis is a section, 77 rows** from Eecen 2026 (pmid-43218619), the largest scan of it: 166,553
  people with the diagnosis against 1,179,021 without one. Thirty-five are tier A, where the lead spot itself was
  tested again in the All of Us cohort and held; forty-two are tier B, and each says whether a neighbour stood in
  for it, whether the link failed there, or whether it could not be tested. Five carry `strand_unconfirmed` and
  give no figure to a person with two copies of one letter.

  **Twelve of the paper's places already had a row here** under pigmentation or skin cancer, the strongest among
  them in IRF4. They stay where they are and this section leaves them out, so that nobody meets one spot twice
  under two names. That is written into the requirements and said in the corpus note.

  `check rows` passes on everything but the README line above, `check quotes` located 695, `check alleles` was run.
- 2026-12-25, the review of 0.4.9 (the curator's skin_review/review_0_4_9.py): 16 one-of-each texts at mirror-letter spots no
  longer say "no direction is given for you" under a headline that gives one. All 77 sun-patch rows say what the repeat test in
  All of Us found: held at 35, did not show up at 31, pointed the other way at 1 (rs73133996), a neighbouring spot tested at 9,
  not testable at 1 (rs17879961). rs17879961, rs117744081 and rs11571833 count their less common version (oriented_from).
  Smaller: a garbled analysis cell at rs6011058, seven red-hair analysis cells in plain words, the tanning texts' clause about
  a table not read, one headline. Not done: the quotes of rs11829 and rs3765755, melanoma figures at eight spots of other
  traits. Done 2026-12-26 (curator-scripts/skin_review/tanning_heads.py): the 34 tanning headlines say
  "Lower poor-tanning odds: 2 C (0.93×/copy)", which six words do hold.

## For the README: how common is it (written 2026-12-26, for the module seat)

Every figure is quoted in its paper's note in `corpus/`. Colours are scales, so no share of people has them. No row for: Eye colour; Hair colour; Red hair; Skin colour (East Asian); Skin colour (European); Tanning (European).
Nothing may multiply a percentage by an odds ratio (docs/ROADMAP.md, the item on this table).

| Report section | How common | Population | Source |
|---|---|---|---|
| Melanoma | 6 in 100 white men and 4 to 5 in 100 white women are diagnosed in their lifetime | United States, 2018, the earliest stage included; by the authors' estimate half or more would never have caused harm | PMID 38242569 |
| Hand eczema | about 15 in 100 have had it; 4 in 100 have it now | 66 studies of the general population | PMID 33548072 |
| Acne | about 69 in 100 have had it by 16; after 25, 12 in 100 women and 3 in 100 men have it | pupils in Tirana, Albania; 749 adults examined | PMID 32259879, PMID 10495379 |
| Atopic dermatitis (eczema) | 11 in 100 children and teenagers and 6 in 100 adults have it now | worldwide, 310 studies | PMID 39134072 |
| Rough scaly patches from years of sun, which can turn into a skin cancer | 49 in 100 men and 28 in 100 women at an average age of 72 | Rotterdam, aged 45 and over | PMID 23510990 |

## For the README: heritability figures that replace "not yet found" (written 2026-12-26, for the module seat)

The entries are in `vocab.yaml`; the README table follows at the next build, and `check rows` fails on these lines until it does.
Each figure is quoted in its paper's note in `corpus/`.

| Report section | Genes overall | Who was studied | Source |
|---|---|---|---|
| Skin colour (East Asian) | about 82 %, on skin that the sun never reaches | 59 families in Mongolia | PMID 22198297 |

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported. Only S also says that the effect is large. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| S | A strong effect that matters by itself and is well confirmed: the spots that studies use to predict eye colour. No result in this module has this letter yet. |
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. |
| B | Found in one very large study, at the strict standard such studies use, and not yet confirmed in a separate group of people. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. No result in this module has this letter yet. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |

## The gene a spot most likely acts on (2027-01-02)

Most spots here sit beside a gene and not inside one, and the row's gene is the label its paper prints. For every row whose text says "in or beside", Open Targets was asked which gene the spot most likely acts on (its public service, data version 26.09). A row counts as clear when every finding of the row's own trait at that place puts the same gene first, and every such score is at least 0.5.

| Answer | Rows | What happened to the text |
|---|---|---|
| Clear, and the gene the row names | 28 | all gained the sentence |
| Clear, and another gene | 5 | read one by one: 2 gained the sentence with the predicted gene, one is the same gene under a newer name and gained it, 2 keep their text |
| One gene first, but a score under 0.5 | 24 | text kept |
| The findings name different genes | 12 | text kept |
| No finding of the row's own trait | 20 | text kept |
| The place is not held there | 4 | text kept |

So 31 of 93 rows, 93 results, now say after their first sentence: "The gene it most likely acts on is X. This is a prediction from the region and was not tested in an experiment." Each of those rows' `verdict_reason` names the data version, the number of findings and the scores. No evidence letter moved, and no `gene` field moved.

The two that name another gene are TYRP1 and RHOU, at spots for sun-damaged skin whose labels are no protein-coding gene. C1orf170 is the older name of PERM1, the same gene. The spot labelled RSBN1 keeps its text: its four findings all put PTPN22 first, but the lowest score is 0.55, under the mark of the rule.

**Agreement is not proof.** The score counts the distance from the spot to the gene among its inputs, so it leans towards the nearest gene, which most of our labels are too.

### For the README (for the module seat)

> Some results name "the gene it most likely acts on". That is a prediction by Open Targets, a public database, from everything known about the region. No experiment tested it, and it can be wrong.
