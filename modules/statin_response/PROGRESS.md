# Statin response genetics: curation progress

The curator's order of work for this module, and why that order.

## Next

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
