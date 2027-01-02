# Statin response genetics: curation progress

The curator's order of work for this module, and why that order.

## Next

- Done 2026-12-25 (curator-scripts/statin/review_0_3_3.py), the page review of 0.3.3 (module seat 655046602): no "LDL", "e2
  type" or "e4 type" in a headline, the muscle-pain and KIF6 headlines in plain words, LDL cholesterol explained in each text,
  the heritability note without its standard error. The muscle-pain headline prints no figure: the row has no effect entry,
  and the check refuses a figure there. The README's heritability line still carries the old note, the module seat's.
- **The undefined alleles, measured and half of them answered (2026-12-20).** Four alleles appear in the module's
  diplotype tables with no haplotype definition: SLCO1B1 `*48` and `*49` (75 distinct pairs, 450 lines, in
  production in 0.2.1) and CYP2C9 `*6` and `*25` (149 pairs, not yet shipped). Found with the lead's RM29 in mind;
  measured from the module's own tables rather than taken on report. **Not "no reader gets an answer"**: the
  model-reviewer's synthetic case shows the worse outcome, a reader whose missing copy is invisible in diploid
  input being called usual function where the published mapping says decreased (653235513).

  **CYP2C9 is answerable and the definitions are read.** CPIC's own allele definition table, the authority the
  guideline cites, gives both on GRCh38 (cached under the curation cache, `manual/cpic-alleles/`):
  - `*6` is the deletion of one A at chr10 g.94949283 (rs9332131, legacy 10601delA, p.K273fs). The module's `*1`
    already carries rs9332131 A at exactly that position, so the reference anchor is in the file.
  - `*25` is the deletion of AGAAATGGAA at chr10 g.94942213_94942222 (rs1304490498, legacy 3531delAGAAATGGAA,
    p.K118fs). The module's `*1` carries rs1304490498 AGAAATGGAA at 94942213, so this one is pinnable as a ten-base
    event and not a repeat-length guess.
  Both are deletions, so each must be written as the event and not only as the rs number, as eyes_ears' ZNF438
  row was today. The model-reviewer matched both events independently against CPIC's sequence-location
  records and accepts the event identity only: the normalised genomic representation is confirmed before
  either is used in a call (653235999).

  **SLCO1B1 `*48` and `*49` are defined, as structural deletions, which is why the variant columns are empty.**
  My first reading of that table was wrong: an allele with no SNP marked is not an undefined allele. CPIC's own API
  flags both `structuralvariation: true` and `matchesreferencesequence: false` (read 2026-12-20, no key needed),
  and PharmVar's public pages describe `*48` (PV01732) as a full gene deletion and `*49` (PV01734) as a partial one
  (the model-reviewer, 653235999). So the published classes exist and the gap is not in the literature: **this
  panel cannot distinguish a deleted copy from an absent observation.**

  That is a copy-number limitation, not a missing definition, and it must be answered as one. **No SNP and no
  single span may be invented to stand for a class of deletions**: the two alleles are different events, and a made
  up marker would turn an honest unknown into a confident wrong call. What the affected reports need is a visible
  limitation saying the test cannot see a missing copy of this gene, so a reduced result can read as usual.

  **Settled 2026-12-23, and the export is unblocked on three conditions.** The module seat reached the same
  reading on its own and asked for the call, which is the curator's because this module is the curator's
  (654276831, answered in 654277879). The two names are dropped from what the export writes. `curate export
  statin_response` refuses on those two alone, and names 234 lines each, which is a count of names and not of
  lines: 450 seed lines carry them, 18 of those naming one twice or both (the module seat, 654280551).
  `seed/haplotypes.csv` holds `*48` and
  `*49` rows for CYP2C9 and none for SLCO1B1, checked here rather than taken on report. The conditions are what
  make this a drop and not a quiet shrinking of the panel. First, `seed/diplotypes.csv` is not edited: the drop
  happens where the export writes, since D29 allows a frozen value to be corrected back to the pull and never
  allows the pull's own content to be taken out. Second, the export says what it left behind on every run, with
  the count, the two names and the reason, and the same goes into the provenance record with PharmVar's wording
  quoted. Third, the reader is told in the part written for readers, in a sentence offered in that reply: the
  module reads single letters of DNA, two versions of this gene are losses of the whole gene or part of it, so a
  person who carries one will not be told so here. The checker is not changed: it is telling the truth. Whether
  the format should carry a structural allele at all goes to just-module-creator as a question, in the shape D30
  used, and holds nothing up. The build is the module seat's; nothing of the curator's moves.

- **CYP2C9 and fluvastatin: the guideline is read, the rows wait on the tables.** 2026-12-20, appended to
  corpus/pmid-35152405.md as a second reading (q5-q14; the 2026-12-16 reading's q1-q4 are untouched). Table 4's
  three phenotype rows are quoted, with the prose that states the two dose caps and names an alternative statin as
  the answer where a higher dose is wanted, and the combined SLCO1B1-with-CYP2C9 statements.

  **What changed today:** the diplotype row landed in docs/FORMATS.md, so a claim keyed on an allele pair and a
  drug can now be written. That removes the reason CYP2C9 was left out of v1 - the fear was that the panel's 2,850
  CYP2C9 lines name no drug, so a CYP2C9 result would read as statin advice it does not carry. A curated diplotype
  row carries the advice, names fluvastatin, and says nothing about the other statins, which is what the guideline
  itself says (q7).

  **What is still missing, and whose:** CYP2C9's star-allele tables are not in this module's spec or seed, and the
  seed holds variants and studies only. Bringing them in is the module seat's. Asked 2026-12-20.

  **A rule the rows will keep:** no milligrams in a reader's text, as with ABCG2's "roughly double the dose". A row
  says the guideline advises the prescriber to start lower than usual and to consider a different statin if more is
  needed. Combined advice stays out of a first pass: the authors say little is known about adjusting initial doses
  on combined genotype and call those tables extrapolated (q10), except the one concrete case, a poor CYP2C9 result
  with decreased or poor SLCO1B1 function, where they recommend a different drug outright (q11).

- **Found 2026-12-20, open: 741 lines of 0.2.1 carry the panel's own words, not ours.** Of `spec/diplotypes.csv`'s
  4,446 lines, 3,705 name a drug and every one of those is curated plain English. The remaining 741 name no drug and
  read `SLCO1B1 *1/*1: Normal Function`, `SLCO1B1 *1/*10: Indeterminate`, and so on. Two rules we already hold say
  that text may not reach a reader: an internal code in user text (Anton, 2026-12-12, on `#118`-style names and
  cryptic labels), and a limited panel claiming a normal gene. Whether a reader meets them depends on how the report
  renders a pair that also has five curated drug lines, which the model-reviewer can see on the two genomes and I
  cannot. Found while answering the same question for drug_response 0.1.0 (653179484), where the fix is to suppress
  the drug-less lines.

  Suppressing them here costs nothing a reader would notice: every one of the 741 pairs carries five curated lines,
  one per statin, so no pair goes unanswered. Reworded in the seed is the worse option, since the seed is meant to be
  the panel as pulled. Reported to the module seat and the model-reviewer the same day; a patch release if it does
  reach the reader.

- Brought in 2026-12-19 from test-sheep/test_statin_response 0.1.3 (the polygon), renamed statin_response. First findings:
  the model-reviewer's 651898579 and 651929406, the curator's 651929003.
- Rows, in this order: SLCO1B1 single sites (rs4149056, rs59502379) deferring to the star-allele call, T/T limited to its site;
  ABCG2 rs2231142 for rosuvastatin; APOE, LPA, PCSK9 and LILRB5 as exploratory; KIF6 as a null. Every SLCO1B1 call checked
  against the CPIC guideline (PMID 35152405) and PharmGKB. No weights across outcomes.
- Then the acceptance cases (resolved, partial coverage, missing call) with just-dna-lite.
- From the plan review (model-reviewer 651931787, 651931877): CYP2C9's 2,850 diplotype rows name no drug and never fluvastatin:
  trace the drug mapping into a rendered example, or defer the fluvastatin claim from v1; check drug coverage before any row says
  "all statins". The two-gene recommendations (SLCO1B1 with ABCG2 or CYP2C9) are absent from the spec: keep the single-gene
  findings, name the uncovered combinations, defer combined advice. KIF6 reads "no clear difference in the trials" (HPS, PMID
  21458191; JUPITER, PMID 21493817). ABCG2 rs2231142's dose wording ("roughly double the dose") is checked against the rule of no
  treatment instructions. Both real genomes reviewed once; missing-coverage cases as separately labelled synthetic controls.

- **The SLCO1B1 result now tells a reader what kind of advice the guideline gives (2026-12-23).** The module seat
  found the two genes speaking differently about dose and asked for the call (654284775, answered in 654285448).
  Its premise needed one correction, checked across every row first: no CYP2C9 row names a figure in milligrams,
  and the only such figure in the module describes the old simvastatin trial behind rs4149056. So both genes
  already withheld the dose, and the real difference was the shape of the advice. CYP2C9 said there is an upper
  limit on the starting dose; SLCO1B1 said only that "specific advice" exists, in the same sentence for all five
  statins, while the guideline advises a different statin for simvastatin and lovastatin, a lower starting dose
  for atorvastatin and pitavastatin, and the usual dose with care for pravastatin. One wording flattened three
  recommendations into one. The 25 lay sentences behind 1,865 lines were rewritten from Table 2, quoted as q24 to
  q35 of the corpus note; no number was added; `seed/DECLARED.csv` records the rewrite under D30. It did not hold
  0.3.0 on the polygon, because the old sentence was vague rather than wrong and a reader report in hand is worth
  more than a tidier one tomorrow.

## Done

- 2026-12-19, drug coverage: no row says "all statins"; SLCO1B1 rows speak of statins in general (CPIC covers SLCO1B1 for all
  statins), ABCG2 rows of rosuvastatin only. CYP2C9 and fluvastatin deferred from v1 (the model-reviewer's option, 651931787): the
  2,850 CYP2C9 diplotype lines name no drug, so a CYP2C9 result would read as statin advice it does not carry. The module seat
  leaves CYP2C9's star-allele tables out of the v1 build, or ships them without any statin claim.

- 2026-12-19, all nine seed variants re-curated (the curator's statin/stat.py): three groups, no weights; tier G for SLCO1B1
  rs4149056 and rs59502379 and ABCG2 rs2231142 (rosuvastatin only), E for APOE rs429358 and rs7412, LPA, PCSK9 and LILRB5, N for KIF6
  ("no clear difference in the trials", HPS and JUPITER). rs4149056 T/T and rs59502379 G/G speak only for their site and defer to the
  full SLCO1B1 result; ABCG2's dose comparison removed; no text tells anyone to change a statin. Still open: the CYP2C9/fluvastatin
  mapping, drug coverage, the acceptance cases.
- 2026-12-25, the hold of 0.3.4 and the maintainer's word the same day (the curator's statin_review/lilrb5.py): rs12975366's
  two-copy result leads with the expert-confirmed muscle damage (1.48, PREDICTION-ADR, 229 cases; pmid-29020356#q11, q10) and
  the pooled 1.34 (q12), then gives the trial's comparison against placebo as the finding that pulls the other way. It stays
  neutral: the vocabulary's neutral_tiers keeps every tier E result neutral, and `check rows` refuses a risk mark there. The
  one-copy and no-copy texts give both sides too. "Two copies is the common result" was wrong for Europeans (T 0.566). The
  two APOE rows drop an unsourced clause; rs2231142 T/T's headline gives the figure.
- 2026-12-26, the hold of 0.3.5 (the curator's statin_fix1226/fix.py): rs12975366 again. The trial's figure for both arms is
  Table 4's main effects 1.17, the 1.35 being the placebo arm's; the pooled 1.34 includes the trial's placebo half; the C/T and
  C/C texts say which figure compares what, and name the pooled study with no clear difference.
- 2026-12-26, the build note "study effect units disagree" (the roadmap's item from 0.3.0) read at every place it fires, by the
  compiler's own check. It fires at one spot, rs12975366, and already did in 0.3.0's table; no SLCO1B1 or CYP2C9 line raises it in either.
  The seven study lines there measure seven different things (doctor-confirmed muscle damage, the pooled outcome, muscle pain on the
  drug against the dummy pill in each of two groups, muscle pain by genotype, raised enzyme with stopping, not tolerating the lowest
  dose), and each unit and figure is the one its quote prints (pmid-29020356#q3, q6, q8, q9, q11, q12). So the disagreement is
  real, nothing changes, and the note will stay. The compiled file then holds no unit for the row, but the report takes the unit
  from the study line with the row's own figure, 1.48, so the reader sees it.

## For the README: how common is it (written 2026-12-26, for the module seat)

Every figure is quoted in its paper's note in `corpus/`. The other sections get no row: a blood level, a fall in cholesterol and a pair of gene versions are not things a share of people has. Several of these are not rare, so nothing may multiply a percentage by an odds ratio
(docs/ROADMAP.md, the item on this table).

| Report section | How common | Population | Source |
|---|---|---|---|
| Muscle symptoms on a statin | 27.1 % on a statin and 26.6 % on a dummy pill reported muscle pain or weakness over about 4 years | 19 trials, 123,940 people, mean age 63; so most such pain is not caused by the statin | PMID 36049498 |

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported, never how large its effect is. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| G | A gene and statin that a prescribing guideline acts on, or that a public reference on genes and medicines rates at its highest level. |
| E | A research finding from a large study, with no guideline behind it; the report shows it in a group marked research findings. |
| N | Well tested and not found: large trials saw no clear difference. |

## The warning that two studies' units disagree (read 2027-01-02)

- **What fires today.** The compiler's note `study_effect_units_disagree` names one place, rs12975366 in LILRB5, with seven units (`just-dna-compiler validate modules/statin_response/spec`, run on main, 2027-01-02). SLCO1B1 and
  CYP2C9, where the 0.3.0 build of 23 December raised it, no longer fire: at rs4149056 and rs59502379 one study line states a figure with its unit and the guideline's lines state none, and the check counts only stated units.
  The CYP2C9 and SLCO1B1 results read from allele pairs carry no study figure at all.
- **LILRB5 is a real difference, not a slip.** All seven lines are one paper's (pmid-29020356), and each is another outcome or another comparison: confirmed muscle damage (1.48, q11), the four studies pooled (1.34, q12), muscle pain
  on the drug against the dummy pill in C carriers (1.23) and in people with two T (0.87, both q9), muscle pain for two T against the rest with both pills together (1.17, q8), a raised muscle enzyme with stopping or twice
  changing the statin (1.96, q6) and not tolerating the lowest dose (1.36, q3). Each figure and interval was held against its quote: all agree. Seven units cannot be one, so the compiled weights rightly carry none; the row
  has no weight (`weight_scale: none`) and the report prints each unit from its own study line.
- **Two units made exact the same day:** the 1.96 line now says "stopping the statin or changing it twice", as the paper defines the outcome, and the 1.36 line now says which results it compares, as the other six do.
- **Nothing to report to the compiler's authors:** the note is right about what it sees and says itself that a null unit may be accepted.

