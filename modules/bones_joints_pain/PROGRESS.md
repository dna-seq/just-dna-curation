# Bones, joints and pain: curation progress

The curator's order of work for this module, and why that order.

## Next

- **Done 2026-12-26, the hold of 0.1.4 (655129372; `curator-scripts/bones_review/review_0_1_4.py`):** 101 texts say in one
  sentence that a repeat test did not confirm the spot (30 back pain, 23 Dupuytren's, 3 trigger finger, 42 migraine, 3
  frailty); the 42 migraine rows carry the veterans study line; 43 rows count their less common version (20 that told nearly
  everyone "higher", 23 "protective"), with `oriented_from`; four Dupuytren's rows (rs28755830, rs8032158, rs12881869,
  rs58716951) keep B and say that the repeat study's table gives conflicting results, the reason naming whose arithmetic
  that is; no osteoarthritis text says "the largest study of it so far". **Left for the module seat:** the README's
  sentence on what letter B means, and its line on the 116 migraine rows (now 111 with a veterans line, 5 never tested).
- **Still open, does not hold:** the back pain sentence covers all 30 B spots as "not among those it reports as confirmed";
  the note cannot say which two of the 87 leads had no statistics in the repeat study. The 5 Dupuytren's spots absent from
  FinnGen and the 5 migraine spots without a veterans result have no sentence, because nothing tested them.
- **For 0.1.3, from the review of 0.1.2 (654980098):** study cells that still carry a statistician's words ("Fixed-effects
  meta-analysis of 22 cohorts" in 15 grip rows, "(GCTA) … the p-value" in one, "give or take 0.013" and "untransformed column"
  in 14). And the multisite-pain rows can now say how common each effect allele is, from the authors' deposited results
  (`corpus/db-gla-researchdata-822.md`).
- **Done 2026-12-25: the 81 unflagged mirror-letter spots are settled, each row saying what decided it.** At every one
  the study's frequency for its letter and two European reference sets sit on the same side of one half, outside 0.4 to
  0.6. The two multisite-pain spots had no usable frequency in the paper, whose MAF column is not the effect allele's
  as its footnote claims; the authors' deposited file settled them. One migraine spot, rs111404218, has no European
  reference and rests on TOPMed alone, which its row says. No flag changed, so no result a reader sees changed.
- **The reader-text faults the substitute review found, 2026-12-23 (654293167).** A reviewer of the module seat's
  read both reports in a browser under D32 and found five faults that block and a list that should be fixed. Three
  of the five and the whole list are reader's words, so they are the curator's. Done in this pass: the p-value
  removed from the 2,295 conclusions a reader meets, since "(P = 2.13e-42)" is the kind of jargon that makes a
  sentence unreadable and the figure already sits in the study details; the dangling ", more." on eight frailty
  rows; "in or beside the an unnamed long RNA gene gene"; the weak-grip headlines, which printed a multiplier
  without saying it was odds; the frailty headlines, which said only "higher" and now print the source study's
  own untransformed effect in health problems, which needed that column recorded in the rows first, as a second
  study entry per row, because a headline number the row cannot give is refused by `check rows` and rightly so;
  the three osteoarthritis section names, which never said what the disease is; and every heritability note that
  made a reader decode "liability scale", a "standard error" or a "confidence interval".
  Left for the module seat, whose file it is, with the exact wording in `drafts/README_READER_FIXES_2026-12-23.md`:
  the README's section labels, its two bullets that point at a neighbouring section, and its heritability table.
  One of those is a real error rather than a vagueness: the table says common spots see "about a tenth" of
  migraine's inherited share, where 11 % of 40 to 60 % is nearer a fifth.


- **The 292 osteoarthritis rows are written, 2026-12-21.** What the writing settled, each checked before it was
  written down:

  - **Supplementary Table 3's coordinates are GRCh37, which the paper never says.** rs12081179 is printed at
    1:2251119, and Ensembl puts that variant at 1:2319680 on GRCh38 and at 1:2251119 on GRCh37; rs143383 agrees.
    This matters only for the 13 representatives named by position: each was lifted to GRCh38 through Ensembl's
    assembly mapping and the GRCh38 reference sequence read back at the new position. **All 13 read exactly the
    bases the table calls the reference allele**, so each row is named and written on its GRCh38 position, and
    each says so in its own words.
  - **No row is tier A, because the study has no replication sample.** It is one meta-analysis, and the earlier
    osteoarthritis scans that first reported many of these loci are among its 87 datasets, so under the module's
    standing rule they do not replicate it. Every row is tier B. This is not a defect of the curation and is not
    written as one; it is what a single pooled analysis can carry.
  - **Heritability does not come from this paper.** Supplementary Table 22 turned out to be partitioned
    heritability across 24 functional lines of evidence, each a fraction of a percent, not a figure for a whole
    trait — so the note in the vocabulary calling it a gap to fill rested on a wrong reading of that table, and
    is corrected. The hip and knee spans now come from MacGregor 2009 (PMID 19153142, `corpus/pmid-19153142.md`):
    **28 % (15-40) at the hip and 37 % (28-48) at the knee**, twin estimates in 992 women whose joints were read
    from X-rays. Osteoarthritis at any joint keeps no figure, with the reason written out: that study measured
    several joints in the same women, found 28 % to 68 % across them, and found little sign of one set of genes
    acting at all of them.
  - **The rows are oriented on the allele the study prints, not on the less common European one.** The odds
    ratio is from a multi-ancestry meta-analysis while a European frequency would come from Ensembl, and
    `curate check alleles` checks rows against Ensembl: orienting by it would fill a value from the source that
    checks it. Every number on a row is now the table's own.
  - **`neutral_tiers` is empty.** Weightlessness comes from the `none` scale; the tier does not make a genotype
    neutral, so the rows keep risk and protective states and the report can draw its bar.
  - **The gene on a row is a label from Ensembl**, the gene the spot sits in or beside; where the nearest
    protein-coding gene is 100 kb or more away (20 rows), the row prints the distance instead of letting the
    reader read the spot as that gene's. rs12866004 is the far end: 587 kb from FGF9.
  - **Each of the 292 is one signal, its representative the lowest-P variant across the three outcomes**, as
    settled on 2026-12-20. The 39 further associations that sit on a chosen variant in another in-scope outcome
    are on its row as `role: other`; the 141 that name a different variant of the same signal are on no row.

- **The research queue for the osteoarthritis analyses we did not release, written 2026-12-21.** Counted from the
  cached Supplementary Table 3, with the overlap against the 292 rows computed rather than assumed, so that a later
  session can act on this without re-deriving it. "New signals" means signals no in-scope row already represents.

  | Analysis | Associations | Signals | New signals | Odds ratios |
  |---|---|---|---|---|
  | Total hip replacement | 136 | 125 | 17 | 0.782-1.249 |
  | Total knee replacement | 92 | 88 | 20 | 0.907-1.263 |
  | Total joint replacement | 101 | 94 | 5 | 0.857-1.180 |
  | Hip and/or knee osteoarthritis | 131 | 125 | 5 | 0.915-1.152 |
  | Hand | 14 | 14 | 4 | 0.915-1.088 |
  | Finger | 7 | 7 | 4 | 0.855-1.142 |
  | Thumb | 5 | 5 | 1 | 0.870-1.107 |
  | Spine | 4 | 4 | 1 | 0.938-1.061 |

  - **The three replacement analyses stay out, and the reason is the phenotype, not the evidence.** They count who
    had an operation, which depends on a health system, a surgeon's threshold and what a person could afford or
    wait for, as much as on the joint. Their statistics are as strong as the released ones — the largest effect in
    the whole paper, 0.782, is a hip-replacement row — so this is a decision about what a reader is being told,
    and it is reversible if anyone decides a reader wants it. **It would add 42 new signals** across the three.
  - **Hip and/or knee stays out for a different reason**: it is a disease endpoint, not surgery, but it pools the
    two joints the module already reports separately, so releasing it would show a reader the same finding twice
    under a third name. It holds only 5 signals the released sections do not.
  - **Hand, finger, thumb and spine are too thin for a section each** — 4, 4, 1 and 1 new signals. They are not
    dropped: a later release could carry one "osteoarthritis of the hands" section from hand, finger and thumb
    together, 10 new signals, if the model-reviewer judges that a reader is better served by a small honest
    section than by nothing. Spine has one new signal and no section is possible from it.
  - **Nothing in this queue is a tier C case.** Every line in Supplementary Table 3 clears the study's own
    threshold; these are excluded by scope, not by strength, and the queue says so, so that nobody later reads
    them as weak evidence.

- **Back pain started 2026-12-21: the source is in hand, counted, and nothing is written yet.** Stanaway 2025
  (PMID 39934103) fetched; its supplement came from Europe PMC's supplementary endpoint and the six sheets a row
  needs are cached as `pmid-39934103.supp-tables.txt`, quotable line by line. Nothing from it is committed.

  - **Who was studied, and it changes what a row may claim.** 553,601 Million Veteran Program participants,
    **72.6 % European, 19.2 % African, 8.8 % Hispanic** — the most ancestrally mixed source this module has. A
    case is somebody with **two back-pain diagnosis codes at least 90 days apart in their medical record**, not
    somebody who answered a questionnaire, which is a different phenotype from Suri 2018's self-reported chronic
    back pain and must be said in the section's opening.
  - **87 lead variants in Supplementary Data 13**, one per genomic risk locus, each with its allele pair,
    frequency, beta, standard error, P and between-cohort heterogeneity. Effects are betas on the log-odds scale
    from -0.0731 to +0.0723, frequencies 0.046 to 0.933.
  - **A discrepancy to carry rather than smooth over**: the abstract says 67 novel and 20 known loci; the
    supplement's own column counts **66 novel and 21 known**. 87 either way. Which loci moved between the two
    counts is not yet checked, and no row may describe a locus as novel or known until it is.
  - **There is a real replication, which no other trait in this module has.** 59 of the 87 leads replicate at
    nominal significance in Bjornsdottir et al., a **non-overlapping** dorsalgia meta-analysis, and 27 of those
    survive Bonferroni correction; the 27 are a subset of the 59. 57 of the 59 are leads of the 87. Under this
    module's own tier rule — P < 0.05, same allele and direction, independent cohort — **the nominal set is
    tier A**, and the allele and direction still have to be checked variant by variant before any row says so.
  - **Heritability is low and the section must lead with it.** Supplementary Data 5: common variants explain
    **9.2 % (standard error 0.3) of liability in Europeans and 7.4 % (1.0) in people of African ancestry**. That
    is a figure a reader needs before any odds ratio, and it is the clearest case yet of Anton's 2026-12-20 point.

- **Still open for this module**: the research queue for the replacement endpoints and for hand, finger, thumb
  and spine is not written; back pain and the other traits in the sources rule are not started; and the shape
  question the draft raises (292 small findings one per line) waits on the bodybuilding read, since the answer
  will apply to all three sections at once.

- **Started 2026-12-20, osteoarthritis first.** Hatzikotoulas 2025 (PMID 40205036) fetched, full text cached. Two
  facts from the first read that change how it must be curated, before any row:

  - **The 962 associations are spread over eleven phenotype analyses**, not 962 places in the genome: 175 for
    osteoarthritis at any site, 151 hip, 146 knee, 131 hip and/or knee, 136 for another, 14 hand, 7 finger, 5
    thumb, 4 spine and so on. One signal counted once per analysis it reaches is one finding, exactly as the plan
    review warned. The row count follows independent signals in the analysis a section reports, never the sum.
  - **Its significance threshold is its own, P <= 1.3e-8**, not the module's 5e-8. A variant passing 5e-8 but not
    the study's own threshold is not an association by the study that found it, and goes to the research queue, as
    vertigo's two did in eyes_ears.

  **The supplement is in hand and counted** (2026-12-20). The literature plugin could build no download pattern
  for this DOI suffix, but Europe PMC's `supplementaryFiles` endpoint served it; Supplementary Tables 3, 4 and 22
  are cached as `pmid-40205036.supp-tables.txt`, quotable line by line. Nothing from it is committed.

  Supplementary Table 3 is the association table, and it makes the plan review's warning concrete:

  - **962 associations, 731 distinct variants, 339 index signals.** The same signal is counted once per
    phenotype it reaches.
  - By phenotype: any site 175, hip 151, knee 146, total hip replacement 136, hip or knee 131, total joint
    replacement 101, total knee replacement 92, hand 14, finger 7, thumb 5, spine 4.
  - Each row carries the effect allele and its frequency, odds ratio with its interval, P, case and control
    counts, consequence and between-cohort heterogeneity, so a row can say what it rests on.

  So the row count is **not** 962, and it is not 731 either. **Settled 2026-12-20** (the lead 653330440, the
  model-reviewer 653330530, on the curator's recommendation): three sections — osteoarthritis at any site, hip
  and knee — and **one row per independent signal**, not per association and not per variant.

  The grouping, with every figure reproduced from the cached table before it was written down:

  - In scope: 472 associations over **428 distinct variants** and **292 independent signals** across 251 loci.
    Deduplicating by variant alone would still double-count signals.
  - A signal is `(Loci, Signal within loci)`. Its representative is the variant with the **lowest P among the
    three included outcomes**; there are no ties. That keeps all **202** of the paper's in-scope index leads and
    selects **90** representatives that are leads for our scope rather than the paper's, which the row says.
  - Expected split before quality checks: **96 any site, 108 hip, 88 knee**.
  - **331 of the 472 associations are on the chosen variant**; only those may appear on its row, and only with
    the allele aligned. The other **141 name a different variant in the same signal** and go to the evidence log:
    they are neither independent confirmations nor effects transferable to the lead. rs4671010, rs60558455 and
    rs17566944 share a signal and report different outcomes, and all three odds ratios must never land on one row.
  - **13 representatives have no rs number** and are named by coordinates; each needs its exact event checked, as
    eyes_ears' ZNF438 row did.

  The three replacement endpoints go to the research queue with the reason written down. `HIPKNEE` is a combined
  disease endpoint rather than surgery, and is out of this scope for overlap, not for that reason.

  **What the 292 representatives look like, profiled before writing any text**, so the section's framing is set
  by the data rather than by the first row read:

  - **Every effect is small.** Odds ratios run from 0.854 to 1.21 — no spot here is a large effect, and none may
    be written as one. That is the opposite shape to Fuchs in eyes_ears and the section must not borrow its tone.
  - Effect allele frequencies span 0.017 to 0.980, so a reader's "less common version" is sometimes the one
    almost everybody carries; each row says which, as eyes_ears' rows do.
  - Case counts per signal run from 42,084 to 489,955 depending on the outcome, so the row names its own
    sample rather than the paper's headline total.
  - 17 of the 292 have between-cohort heterogeneity at P < 0.05, which those rows say.
  - By consequence: 159 intronic, 54 intergenic, 22 downstream, 14 upstream — mostly regulatory, so no row may
    imply the spot changes a protein.

- **Sources and section rules, settled 2026-12-20 before any row** (the scout's per-trait sweep e53d4bd6, the
  lead's direction 653226651). Written down so the first curation pass does not decide them again.

  - **Take the larger source where one exists**, and name as the replication only a study independent of it:
    migraine Hautakangas 2022 (PMID 35115687, 102,084 cases, 123 loci) with the Million Veteran Program
    (Gasperi 2026, PMID 41420111) as the independent replication, since Choquet 2021 shares UK Biobank with it;
    carpal tunnel Skuladottir 2022 (PMID 35332129, 50 loci), which shares UK Biobank with Wiberg 2019; Dupuytren
    Riesmeijer 2024 (PMID 38172110, 56 loci), which contains Ng 2017's cohort and so does not replicate it, with
    a North American study (PMID 39570219) as a possible replication once its size is known. Osteoarthritis stays
    Boer 2021, replicated by the Million Veteran Program half of McDonald 2022 (PMID 36411363). Chronic pain stays
    Johnston 2019; Harlow 2026 (PMID 42209495) measures pain by long-term painkiller prescriptions and its FinnGen
    half is independent of UK Biobank. A 2.5-million migraine preprint is watched, not used.
  - **A study that shares a cohort with its predecessor does not replicate it**, even where that costs a
    replication we would like to claim. This is the standard everywhere in the module.
  - **Frailty reports a measure a reader can recognise in themselves.** Mak 2025 has the most leads (53) and is
    the trap: the hospital frailty risk score is built from how a health system coded someone's admissions, so a
    signal in it is partly a signal about using hospitals, and a reader asking whether they are likely to become
    frail cannot see themselves in it. Use the deficit index (Atkins 2021) or Fried's phenotype (Ye 2023), and
    open the section by saying what frailty means there - slower, weaker, more tired, more likely to fall, not a
    hospital code. Settled; it needs nothing from Anton unless the evidence pushes back, and then with the
    evidence.
  - **Osteoarthritis: a larger source than Boer 2021 exists** (the model-reviewer's plan review, 653227872):
    Hatzikotoulas 2025, PMID 40205036, up to 489,975 cases and 1,472,094 controls. The scout's search missed it
    because its title says "Translational genomics" and the filter read titles only; the scout is adding it and
    checking its cohorts against Boer and the Million Veteran Program. Four rules for writing from it, taken as
    given:
    - prefer the matching direct analysis, joint-specific or any-site, over a combined one where both exist;
    - **962 associations across analyses are not 962 rows.** The same signal counted once per analysis is one
      finding; the row count follows independent signals, not table lines;
    - compare Boer's corrected estimates allele by allele and endpoint by endpoint before calling anything new;
    - replication stays unverified until both the cohorts and the direction match, however much we would like it.
  - **The first release stays on joint disease and back pain** (same review). Other traits wait rather than
    widening it.

  - **The thin traits ship thin and labelled, or not at all.** Back pain (Stanaway 2025), all-site fracture
    (Morris 2019, with Nethander 2022's five hip-fracture signals), trigger finger (Patel 2022), muscle weakness
    (Jones 2021) and falls (UK Biobank alone, APOE only in Smith 2023) each rest on one study. Each section says
    so plainly and none may read as confidently as migraine will. Where a trait cannot carry a section honestly it
    is left out with the reason written down, as tinnitus and wrinkles were in the other two modules.

- Plan review. First scope: osteoarthritis and back pain; check Stanaway's correction and phenotype against Suri before preferring it, missing Suri leads logged as unverified; fracture kept apart from density and forearm fracture; ageing traits deferred.
- All four (model-reviewer's plan review, 649633018, 2026-12-13, accepted): the displayed trait follows the release question, never the smaller P across traits, and no tier passes between traits; D only on convincing contrary evidence, inconclusive findings recorded apart; first release: direct genome-wide leads only, C and MTAG-only findings in a research queue; A upgrades wait while independence is unknown. These amend REQUIREMENTS.md's rules where they differ; to fold into the draft at its first row.
## Done

## Chronic back pain, written 2026-12-21

**85 rows landed**, from Stanaway 2025 (PMID 39934103), `corpus/pmid-39934103.md`, 175 quotes, all located.
`check rows` 377 rows 0 failures, `check alleles` no rule failure, `check quotes` 662 located.

What the writing settled, and what it corrects in the reading entry above:

- **87 loci, 90 independent lead variants, not "87 lead variants".** Supplementary Data 13 gives one
  representative per locus; three of the paper's 90 leads are not representatives and get no row. rs363092 is one
  of them, which is why it turns up in the replication sheets and in no row.
- **57 replicate nominally and 26 strictly, not 59 and 27.** The earlier counts came from counting a sheet's
  header line as data. The paper's own text says 57 and 26, and the sheets hold 58 and 26 data lines; subtracting
  rs363092, which is not a locus representative, leaves 57 locus leads replicating nominally and 25 strictly. 55
  of those 57 carry a back pain row; the other two are the overlap loci below.
- **The 66/21 versus 67/20 disagreement is one locus, and it is named.** rs2298526 on chromosome 11 is marked
  Known in the supplement's column with the authors' own query attached to the prior report
  (`30747904  ?? Was not significant after GC?`). Its row calls the locus neither new nor known. Every other row
  takes the supplement's column: 66 novel, 20 known.
- **The effect allele was established by direction, not by a header.** Taking Supplementary Data 7's `EA` column
  as the effect allele, its odds ratios agree in direction with Supplementary Data 13's coefficients for 57 of 57
  shared variants; taking the other column, 0 of 57. The coefficient-to-odds conversion was checked against a
  number the paper prints independently: rs12533005, coefficient -0.0382, is 0.9625 odds per copy, and the text
  gives that variant an odds ratio of 0.96.
- **Two of the 87 already had a row.** rs12154055 and rs13107325 are leads for osteoarthritis here too. The
  module keeps one row per variant, so their back pain effect, allele and P went onto the osteoarthritis rows
  they already had, with the `locus_overlap: chronic_back_pain` flag. The back pain section therefore holds 85
  rows for 87 loci, and nothing was dropped or overwritten. **Open for the module seat and the lead**: whether a
  variant that leads for two of a module's traits should appear in both sections. It cannot today.
- **The cohort is about 91 % men**, 504,527 of 553,601, all United States veterans. Every conclusion says so.
  Table 1's own percentage cells for sex are shifted against their counts (47.4 % beside 504,527 of 553,601), so
  the proportion is computed from the counts and that row's percentages are used nowhere.
- **Heritability is in the paper**: liability-scale, from common variants, 0.093 European, 0.075 African, 0.066
  Hispanic. The section's span is 0.066-0.093 and says it is the common-variant share, not everything inherited.

## Migraine, written 2026-12-22

119 rows from Hautakangas 2022 (PMID 35115687), the largest published migraine study: 102,084 cases and 771,257
controls, all of European ancestry, 123 independent risk loci in Supplementary Table 3a. Note:
corpus/pmid-35115687.md, 172 quotes. Section draft: drafts/migraine.md.

- **123 leads, 119 rows.** Two leads already had a row in this module for another trait, so their migraine finding
  sits on the row they had, with the `locus_overlap: migraine` flag: rs10828247, an osteoarthritis lead, and
  rs910187, a chronic back pain lead. Two more are insertion and deletion variants whose alleles the paper writes
  only as `I` and `D`; our format needs the sequence, so they get no row and are named in the note.
- **Replication is a second paper, and it is thin.** Hautakangas 2022 has no replication sample of its own. Gasperi
  2026 (PMID 41420111, note corpus/pmid-41420111.md, 134 quotes) is a migraine study in more than 433,000 United
  States veterans, independent of the five European collections. Of the 123 leads, 7 reach genome-wide
  significance there, 29 pass the threshold that allows for 123 tested, 74 are nominally significant and 6 were
  not tested. Its lookup table prints a p-value with no allele and no effect, so direction can be read only for
  the three leads that are also its own lead variants: rs9349379, rs11172113 and rs4814864. Those three are tier
  A; the other 116 rows are tier B and each says what the veterans study found and that the direction there could
  not be checked.
- **Direction was checked, not assumed, for the three.** Aligning alleles, the veterans table gives A higher odds
  at rs9349379, T at rs11172113 and C at rs4814864; Hautakangas 2022 gives the same three alleles the higher odds.
- **No row calls a locus new or known.** The paper counts 86 new and 37 known as a total, and its table of earlier
  reports is keyed on the earlier variants, not on the new leads; matching them would be my inference. The 16
  leads that are themselves a previously reported migraine variant say so and quote that line.
- **Fourteen rows carry a subtype.** Three spots act in migraine with aura and not without it, two the other way
  round, and nine in both, each above 95 % probability in the paper's own model comparison.
- **Heritability, two figures.** Common variants explain 11.2 % of liability (10.8 % to 11.6 %); twin and family
  studies put everything inherited at 40 % to 60 %, which this paper quotes rather than estimates. Both are in
  vocab.yaml, and the section says which is which.
- **Every effect is small**: odds ratios from 1.028 to 1.170 per copy, effect allele frequencies from 0.019 to
  0.988.

## Carpal tunnel syndrome, written 2026-12-22

51 rows from Skuladottir 2022 (PMID 35332129): four national datasets meta-analysed, 48,843 cases and 1,190,837
controls from Iceland, the United Kingdom, Denmark and Finland, 53 variants at 50 loci, 32 of them new. Note:
corpus/pmid-35332129.md, 64 quotes.

- **53 findings, 51 rows.** Fifty come from Supplementary Data 1, one variant per locus; three from
  Supplementary Data 2, second signals that stay significant once their locus's first variant is allowed for, and
  those three carry the new `secondary_signal` flag. Two variants already had a row here: rs28929474, a migraine
  lead in this module, and rs1394094, an osteoarthritis lead. Their carpal tunnel finding sits on those rows with
  `locus_overlap: carpal_tunnel_syndrome`.
- **No lifting was needed.** The supplement prints positions on the current genome build, unlike the
  osteoarthritis and back pain tables.
- **Every row is tier B.** The four datasets are meta-analysed together with no separate replication sample, and
  the only earlier carpal tunnel study of any size is the United Kingdom data inside this meta-analysis. The paper
  does re-test the earlier reports without the overlapping data, and 19 of 20 testable signals held; that supports
  the earlier work, not these 53.
- **The four countries agree**, so no row carries a heterogeneity flag: the paper's own test clears every variant
  at its threshold of 0.00094.
- **Heritability, two kinds.** Common variants explain 0.19 in Iceland, 0.34 in the United Kingdom and 0.16 in
  Denmark. Earlier work put the inherited share at 46 % in women, with 17 % to 39 % of cases running in families,
  which this paper quotes rather than measures.
- **The section waits on one line from the module seat**: the heritability table in spec/README.md needs a row for
  it, which `curate check rows` enforces. Sent as a paste-ready row, 2026-12-22.

## Dupuytren's disease, written 2026-12-22

84 rows from Riesmeijer 2024 (PMID 38172110), the largest study of the condition: six studies from the
Netherlands, the United Kingdom and Germany, 11,320 cases and 47,023 controls, 85 independent variants at 56
loci. Note: corpus/pmid-38172110.md, 188 quotes. One section, `dupuytren_lead`.

- **84 rows for 85 variants.** rs11126214 is left out. Supplementary Data 3 prints an odds ratio of 1.1 with an
  interval of 1.04 to 1.17 for it, which cannot go with the p-value of 3.16x10-18 on the same line, while
  Supplementary Data 5 prints a frequency and a coefficient that do go together. The two tables disagree about
  one variant, so neither number can be reported as the study's finding. The note names it and says why.
- **Each row is written from two tables.** The odds ratio, its interval and the p-value come from Supplementary
  Data 3 alone, so the effect and its p-value are one printed pair. The position on the current build, both
  alleles, the frequency and the nearest gene come from Supplementary Data 5, which is also where the FinnGen
  lookup is printed.
- **Three tiers, from a replication that is real but partial.** FinnGen is independent of the six discovery
  studies, and 34 of the 85 variants replicated there at the threshold the paper set for all 85 lookups: those
  rows carry `replicated_strictly`, and 33 of them are tier A. Twenty-two more are tier A on this module's own
  rule, a
  p-value below 0.05 with the same direction. Twenty-eight are tier B: the lookup fails both tests, points the
  other way, or the variant was not in FinnGen at all, which is five of them. The paper says plainly why it
  still reports all 85, and the note quotes that.
- **One tier S row, the first in this module.** rs149796768 near EPDR1 and NME8 raises the odds 2.04 times per
  copy and replicated at the strict threshold, which is what the requirements ask of tier S.
- **Two rows where the tables spell the effect allele differently.** For rs12881869 and rs17791680 the two
  tables print complementary letters while giving the same frequency and the same effect, so they mean one
  allele written on opposite strands. The rows follow Supplementary Data 5, which prints both alleles of the
  pair and so can be checked against the genome, and carry `allele_spelled_on_other_strand`.
- **Heritability.** Earlier work put the whole inherited share at 80 %, of which 67 % is put down to common
  variants; Riesmeijer 2024 quotes both rather than estimating them. The study's own 85 variants explain up to
  38.1 % of the variance, which is a different thing and stays out of the heritability figures.
- **The section waits on one line from the module seat**: the heritability table in spec/README.md needs a row
  for it, as the carpal tunnel section did.

## Breaking a bone, written 2026-12-22

- **The source is Morris 2019 (PMID 30598549), and only its fracture part.** The paper is an atlas of bone
  density; its fracture scan of the UK Biobank reports 14 independent signals at 13 places, and those 14 are the
  rows. None of its 1,103 bone density signals is a row here, as REQUIREMENTS asks.
- **All 14 are tier A.** Every one was tested in 23andMe, a cohort independent of the UK Biobank, and pointed
  the same way there. The weakest replication, rs10490045 at P 1.54e-07, is above this module's own bound for a
  significant result, so that study entry is marked suggestive and the row says why it is still a replication.
- **One row reports a conditional estimate rather than the scan's own.** rs111632154 is the second signal at the
  FGFRL1 locus, and its scan p-value of 7.8e-08 does not meet the threshold of 6.6e-09 that the authors set for
  this dataset; the conditional joint analysis that identifies it gives 2.5e-09, so that pair is what the row
  reports, with the `secondary_signal` flag.
- **The paper's own counts of its controls differ by fifty**, 373,611 in the text against 373,661 in
  Supplementary Table 4. The rows carry the table's figure, because every other number on a row comes from that
  table, and the note records the disagreement instead of resolving it.
- **What counts as a fracture here is broad**, and every row's text says so: a hospital record of a break, or an
  answer that one had happened in the past five years, with the skull, face, hands and feet left out. Most cases
  are self-reported.
- **rs4793022 carries `strand_unconfirmed`**: its two alleles are C and G, which read the same either way round,
  and the effect allele sits near half of chromosomes, so the letters cannot settle which strand the paper used.
- **Heritability comes from Michaelsson 2005** (PMID 16157825, `corpus/pmid-16157825.md`), 33,432 Swedish twins:
  under 20 % for breaking any bone after 50, 27 % for the fractures typical of thin bones, 48 % for the hip, and
  the hip figure falls steeply with age.
- **Hip fracture is not written yet.** Nethander 2022 (PMID 36260985) reports five hip fracture signals, one of
  them acting through falls rather than bone density, and its Table 1 gives each one's effect allele, odds ratio
  and p-value but not the other allele of the pair. Those five rows wait until that second letter can be read
  from the paper's own supplement, which is a PDF the download gate would not serve today.
- **The section waits on one line from the module seat**: the heritability table in spec/README.md needs a row
  for it, as carpal tunnel and Dupuytren's did.

## Breaking a bone in the forearm, written 2026-12-22

- **The source is Nethander 2023 (PMID 37919453), Table 1**, which the cached full text carries in full, so no
  supplement was needed. Fifty signals at 43 places replicated and all fifty are rows; the nine that did not
  replicate are not.
- **Every row is tier A, and 23 of them replicated only in the paper's own looser sense.** The study counts a
  signal replicated when its p-value is below 0.05 and the effect points the same way, so those 23 rows carry a
  replication entry this module labels suggestive or not significant, and each says so in its own words.
- **Each row reports the discovery pair alone.** The replication and the combined analysis of 100,026 cases sit
  on the row as their own study entries, so no row mixes analyses in one number.
- **Two spots already had a row here**, rs2908007 near WNT16 and rs78520297 near FGFRL1, written from Morris 2019
  for fractures at any site. Under this module's rule a spot leading two traits keeps one row, under the trait
  with the smaller p-value, so both moved into this section, kept the earlier study as `role: other`, and carry
  `locus_overlap:fracture`. For rs78520297 the two papers name opposite alleles of one pair, which is the same
  finding read from the other side, and the row says so.
- **rs419918 and rs9482773 carry `strand_unconfirmed`**: C and G read the same either way round and the effect
  allele sits near half of chromosomes.
- **rs11088458 near ETS2 is the one spot shared with the hip fracture study** that this module has not written.
- **The paper's own two counts of its controls differ by a thousand**, 970,623 in the text and 969,623 in Table
  1; the rows carry the table's figure.
- **Heritability** comes from the sentence the note already carried: about 50 % for hip and forearm fractures in
  twin studies, against 24 % for the spine.
- **The section waits on one line from the module seat**: the heritability table in spec/README.md needs a row.

## Pain in several places at once, written 2026-12-22

- **The source is Johnston 2019 (PMID 31194737), Table 1**, which the cached full text carries whole. The study
  counted how many of seven body sites had hurt in the past month in 387,649 people of the UK Biobank, and the
  39 rows are the one lead per place; the other 37 independent signals sit where a row already stands.
- **Every row is tier B.** One cohort, no replication sample, so nothing here has been confirmed in people the
  study did not use, and every row says so.
- **The effect is a count of painful body sites, which is what makes it readable**, and it is tiny: between
  0.012 and 0.033 of a site per copy, so a whole extra site would take dozens of copies. Each row gives the
  figure and says how small it is.
- **The table's frequency column is the less common version's, not the effect allele's**, so no row claims how
  common its own effect allele is. This is a real limit of the source, not an omission.
- **Eighteen of the 39 positions are rounded to the nearest million** by the journal's typesetting
  (rs197422 is printed at 1:112000000), so no position from this table is used; the rows are keyed on rs numbers.
- **One signal has no rs number**, named 9:140251458_G_A on the older build. Ensembl maps it to 9:137357006 on
  the current build, where the reference base reads G, exactly what the name calls the reference allele, so the
  row is keyed there.
- **rs10888692 carries `strand_unconfirmed`**: C and G read the same either way round at a frequency near half.
- **Heritability**: common variants explain about 10 % of the differences in the count, against 16 % for any
  chronic pain and 30 % for severe chronic pain from family studies.
- **The section waits on one line from the module seat**: the heritability table in spec/README.md needs a row.

## A finger that catches or locks, written 2026-12-22

- **The source is Patel 2022 (PMID 36043126), appendix Table 3.** The paper's own text names one of the five
  lead variants; the other four are printed only in the appendix, which came down tonight from Europe PMC's
  supplementary-files route after the article page itself refused every fetch. The appendix tables are in the
  article cache beside the full text, and the note quotes them.
- **Five rows, one per place**, from a scan of 2,908 people treated for trigger finger against 436,579 others
  in the UK Biobank.
- **Two rows are tier A and three are tier B.** The authors read the same five places in the FinnGen study,
  1,485 people with trigger finger against 137,185 without it. The spot beside DIRC3 held at 0.0055 and the
  one in WWP2 at 0.0009, both with the same letter moving the same way; one answered 0.62, one 0.056, and one
  is the disagreement below.
- **The paper disagrees with itself about the chromosome 11 spot, rs4244811, and the row says so.** Its
  sensitivity table gives the Finnish odds as 0.90 against a discovery figure of 1.17, which is the other
  direction, while the meta-analysis table on the next page marks that variant as moving the same way in both
  samples. The row is tier B and reports the discovery figure alone.
- **One printed odds ratio cannot go with its own interval**: the sensitivity table gives the chromosome 5
  spot as 1.20 with an interval of 0.78 to 0.88. The rows are written from the main results table, which gives
  0.84 (0.79-0.89) for the same analysis.
- **The study counts its own patients twice**: 2,908 in the text, 2,326 plus 887 with carpal tunnel syndrome
  in the appendix's cohort table, which is 3,213. The rows report the scan's own numbers and the note holds
  both counts.
- **The fine-mapped variant rs62175241 is not a row.** It sits in the same signal as rs10203066 and is the
  credible set's best candidate for the one that acts, so the DIRC3 row names it in its words.
- **rs3790086 carries `strand_unconfirmed`**: C and G read the same either way round at a frequency near half.
- **Heritability is 0.8 %, and `curate check rows` cannot read it.** The paper prints it as `0·8%`, with the
  middle dot that Lancet journals use for a decimal point, and the checker's number reader sees `0` and `8`.
  The vocabulary carries the true figure and the check reports one rule failure on it until the reader
  normalises that dot; told to the lead, who owns the checker.
- **The section waits on one line from the module seat**: the heritability table in spec/README.md needs a row.

## A weak grip in later life, written 2026-12-22

- **The source is Jones 2021 (PMID 33510174), Table 1**, which the cached full text carries whole: fifteen lead
  variants with both letters, the frequency, the odds and the probability. The study pooled 22 groups of people
  aged 60 and over, 256,523 in all, and counted who gripped under 30 kilograms as a man or under 20 as a woman.
- **Thirteen new rows, and two findings carried onto rows this module already had.** rs13107325 stands under
  osteoarthritis in any joint and rs79723785 under hip osteoarthritis, both with far smaller probabilities
  there, so under the module's rule each keeps its one row, carries the Jones study as a further finding and
  gains a `locus_overlap: muscle_weakness` flag.
- **Every row is tier B.** One pooled analysis, no separate sample to confirm it, and twelve of the fifteen
  places were new, so nothing here has been shown twice.
- **The study counts its own cases twice**: 48,596 in the summary and beside Table 1, 46,596 in the results
  section, both called 18.9 % of 256,523. The rows report 48,596, which agrees with the share; the note holds
  both.
- **Weakness is not strength.** Twelve of these fifteen places were missed by earlier studies of grip strength
  measured as a number across all ages, and the paper says plainly that the two are different. The heritability
  rows say the same: 4.4 % from common spots for gripping weakly, against a twin figure of 48 % to 55 % that
  belongs to strength as a number and is named as the nearest measure, never as a stand-in.
- **rs8061064 carries `strand_unconfirmed`**: A and T read the same either way round at a frequency near half.
  It sits in FTO, about 3,700 bases from the trigger finger lead rs10521304, which is a different variant of
  the same neighbourhood and keeps its own row.
- **The section waits on one line from the module seat**: the heritability table in spec/README.md needs a row.

## How many health problems add up with age, written 2026-12-22

- **The source is Atkins 2021 (PMID 34431594), Table 2**, which the cached full text carries whole. The study
  counted how many of 49 health problems each person had and scanned the genome against that count in 164,610
  people of the UK Biobank aged 60 to 70 and 10,616 Swedish twins.
- **The larger study was not used, and the reason is the reader.** Mak 2025 has 53 places and replicates them,
  but its measure is built from how a hospital coded someone's admissions, which a reader cannot see in
  themselves. The module settled this on 2026-12-20; D28 reserves a changed trait definition for Anton, and
  this is that shape, so nothing was swapped quietly.
- **Fourteen rows**, the places Table 2 lists under the pooled analysis. The variants it lists for the UK
  Biobank alone are not rows.
- **Every row is tier B**: the Swedish twins sit inside the pooled analysis rather than being held back to
  confirm it.
- **Each row carries two numbers, and gives the reader the second.** The scan ran on the index after it was
  stretched into a normal distribution, which no reader can picture, so each conclusion gives the same table's
  effect on the untouched count, in deficits out of 49 in the British half.
- **Three of the fourteen pointed opposite ways in the two samples**, which the table records in its direction
  column; each of those three rows says so in its own words.
- **Heritability**: common spots explain 11 %, while family and twin work puts everything inherited between
  30 % and 45 %, three to four times as much.
- **The section waits on one line from the module seat**: the heritability table in spec/README.md needs a row.

## Falling: read, and left out, 2026-12-22

- **Smith 2023 (PMID 37945700) gives one genome-wide finding and it cannot be oriented.** Its table names C
  as the effect allele at a frequency of 0.85 with an effect of minus 0.085, which makes C the letter that
  lowers the risk; the sentence beside the table says the C version, the one known as APOE e4, raises it. In
  Europeans that version sits on about 15 % of chromosomes, not 85 %, so at least one column of that table is
  mislabelled. A row must say which letter does what, so no row was written. The reading is in
  `corpus/pmid-37945700.md` with the quotes, so nobody reads it again expecting a section.
- **The second variant in that paper, rs2908008 near WNT16, passed the line only in the hospital-record half**
  of the same people, not in the main analysis.
- **Nothing is lost.** rs429358 already carries a row here under osteoarthritis; when a source gives its
  effect on falling in a form that can be oriented, that finding goes onto that row.
- **No falling section, no heritability entry**, and the vocabulary is untouched.

## Breaking a hip, written 2026-12-22

- **The supplement came down at last, and the route is worth keeping.** `mmc1.pdf` had defeated the article
  page, the literature tools, a headless browser and Europe PMC's supplementary-files service, which answered
  429 and then 500. Crossref holds the publisher's own identifier for the article, and with it the file sits at
  `https://ars.els-cdn.com/content/image/1-s2.0-<identifier>-mmc1.pdf`. That is the step that worked, and it is
  in the curator notes.
- **The supplement was needed for one column.** Table 1 of the paper prints each signal's effect allele and its
  odds; Table S5 prints the other letter of the pair, without which a row cannot tell a reader what their own
  pair means.
- **Two rows, and three findings carried onto rows this module already had.** rs35339719 near REST and
  rs4142680 in HOXC8 are new; rs429358 keeps its row under osteoarthritis and rs11088458 and rs62028332 theirs
  under breaking a forearm, each with a `locus_overlap: hip_fracture` flag and the Nethander study on it.
- **Every row is tier B.** The five biobanks are pooled with nothing held back, and the authors write that
  their findings still need to be replicated in cohorts they did not use. The analysis that drops the Finnish
  cohort is the same people minus one group, not a replication, and the rows say so.
- **One of the five signals is about falling rather than bone**, the APOE one, which the paper states and which
  is why it sits beside bone biology rather than inside it.
- **The chromosome 12 signal rests on fewer people**, 509,569 with 8,401 broken hips against 735,354 with
  11,516 for the other four, because two biobanks had no result for it. Its row says so.
- **Heritability comes from Michaelsson 2005**: 48 % for the hip alone, falling steeply with age, from 68 %
  before 69 to 3 % after 79.
- **The section waits on one line from the module seat**: the heritability table in spec/README.md needs a row.

Nothing is left unwritten for this module. Hip fracture was the last planned trait, and falling was read and
left out with its reason above.
- 2026-12-26, the hold of 0.1.6 (the curator's holds1226/bones.py): the veterans' study named in 72 migraine texts; twin figures for back
  pain (pmid-31243863, 24733726, 23335362) and any chronic pain (pmid-36363479), read as abstracts; rs429358's C and hip fracture; the weak
  grip and hip fracture texts say that no separate group has checked them. Left: 38 spots whose second condition points the same way unsaid.
- 2026-12-26, the hold of 0.1.7 (the curator's holds1226/bones2.py): widespread pain's twin figure, about 50 % (pmid-22823509, with 24962672 and
  28506778), where any lasting pain's 36 % stood; back pain 26 to 35 %; commas in large numbers.

## For the README: how common is it (written 2026-12-26, for the module seat)

Every figure is quoted in its paper's note in `corpus/`. "How many health problems add up with age" gets no row: everyone has a score, so there is no share of people who have it. Several of these are not rare, so nothing may multiply a percentage by an odds ratio
(docs/ROADMAP.md, the item on this table).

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

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported. Only S also says that the effect is large. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| S | A strong effect that matters by itself, at least double the odds for each copy, and well confirmed. |
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. |
| B | Found in one very large study, at that study's own strict standard, and not yet confirmed in a separate group of people. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. No result in this module has this letter yet. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |

## The gene a spot most likely acts on (2027-01-02)

Most spots here sit beside a gene and not inside one, and the row's gene is the label its paper prints, usually the nearest gene. For every row whose text says "in or beside", Open Targets was asked which gene the spot most likely acts on (its public service, data version 26.09). A row counts as clear when every finding of the row's own trait at that place puts the same gene first, and every such score is at least 0.5.

| Answer | Rows | What happened to the text |
|---|---|---|
| Clear, and the gene the row names | 233 | 232 gained the sentence; one, which names two genes, keeps its text |
| Clear, and another gene | 45 | read one by one: 25 gained the sentence with the predicted gene, one is the same gene under a newer name and gained it, 19 keep their text |
| One gene first, but a score under 0.5 | 160 | text kept |
| The findings name different genes | 75 | text kept |
| No finding of the row's own trait | 148 | text kept |
| The place is not held there | 36 | text kept |

So 258 rows, 774 results, now say after their first sentence: "The gene it most likely acts on is X. This is a prediction from the region and was not tested in an experiment." Each of those rows' `verdict_reason` names the data version, the number of findings and the scores. No evidence letter moved, and no `gene` field moved: it keeps the name the paper prints.

**Agreement is not proof.** Open Targets' own documentation lists the distance from the spot to the gene among the inputs of its score, in four forms, so the score leans towards the nearest gene. That 233 clear answers agree with our labels says little, because most of our labels are the nearest gene too. The 19 kept against a clear answer are those with low scores, those with a single finding against a protein-coding gene of ours, and a few read by hand (a gene of sperm cells predicted for a hand condition; a region dense with genes where the prediction changes from spot to spot).

### For the README (for the module seat)

One sentence for the reader's part, where the README says what a result's text holds:

> Some results name "the gene it most likely acts on". That is a prediction by Open Targets, a public database, from everything known about the region. No experiment tested it, and it can be wrong.
