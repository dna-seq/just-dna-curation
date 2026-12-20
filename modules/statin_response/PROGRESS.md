# Statin response genetics: curation progress

The curator's order of work for this module, and why that order.

## Next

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
