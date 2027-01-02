# Mood, mind and habits: curation progress

The curator's order of work for this module, and why that order.

## Next

- **The reviewer's pilot reading (655638941, 2026-12-28) is folded into the rows**: every headline now says what the study
  found ("Study: less problem drinking, 2 T", the version that went with less problem drinking in the study) instead of a claim about the reader; ADH1B moved
  from tier A to B, because its replication in the African, Latin American and East Asian samples counted diagnosed
  alcohol use disorder only and the report shows one tier for the combined measure; its text names that support as
  for the diagnosis alone. Icick adds no replication (already so in the row). REQUIREMENTS.md's "Order of curation" item 2
  still describes the diagnosis-only pilot: asked the lead to change it, the file not being the curator's. Next: test build.

- **Six rows written from Zhou 2023 (2026-12-27)**, after the model-reviewer approved the switch (655591457): ADH1B
  rs1229984 at tier A (replicated in the African, Latin American and East Asian samples), and KLB, GCKR, SLC39A8, FTO and
  BDNF at tier B. One section, problem drinking, every genotype neutral, no weights. Zhou's beta is a Z-score put on a
  standard scale, not odds, so each row gives the direction only and prints no multiple. The planned seventh, rs61687445,
  is left out: it lies 91 kb from DRD2 and the paper's gene label for it is uncertain. `check rows`, `check quotes`,
  `check reader` and `check alleles` pass. REQUIREMENTS.md still names Icick's endpoint; changing its line is the
  person's (the file is not the curator's). Next: the module seat's export and the reviewer's reading of the section.

- **The pilot paper's supplement is read (2026-12-27) and holds no direction for any variant**: its table of independent
  leads (Supplementary Table 1 in PMC's author-manuscript copy) gives the locus, the probability and the heterogeneity, and
  no effect allele, Z-score or effect size. Facts: the note pmid-40322774, reading of 2026-12-27. So Icick 2025 cannot carry
  a row on its own. **Proposed to the model-reviewer** (the module's topic): the pilot takes its rows from Zhou 2023
  (pmid-38062264, problematic alcohol use, 1.08 million people, already in the corpus at full text), whose Supplementary Table 1
  gives each lead's effect allele, Z-score, beta and P (seen 2026-12-27; the beta's unit still to be read in its Methods), and Icick's P stays as a cross-check where both name the same lead. Its cost: the endpoint
  widens from diagnosed alcohol use disorder to problematic alcohol use (diagnoses plus a questionnaire's problem
  subscale), which REQUIREMENTS.md's line and the section's text must then say. Default until the reviewer answers: no row.

- **The pilot, alcohol use disorder as doctors diagnose it (Icick 2025, pmid-40322774), started 2026-12-26.** The main text is
  read and noted. What holds the rows is the paper's Supplementary Table 2, the independent variants by ancestry, which no route
  served that night: PMC asks a captcha before any supplementary file, Europe PMC refuses them (the article is not open access
  there), and the publisher's host answered 503 to everything, the article page included. Retry the publisher first
  (`static-content.springer.com/esm/art%3A10.1038%2Fs44220-024-00353-8/MediaObjects/44220_2024_353_MOESM<N>_ESM.xlsx`, N unknown),
  then `list_supplementary`, which names the files once that host answers.
- **Read before writing a headline:** the paper pools its cohorts by sample size, on Z-scores (pmid-40322774#q4), so it gives a
  direction and a probability per variant and, unless the supplementary table shows otherwise, no odds. REQUIREMENTS.md asks for
  "its own genome-wide P and effect". If the table prints no effect size, the rows say which version went with more diagnoses
  and print no multiple; whether that is enough for a first release is the lead's and the reviewer's to say (asked 2026-12-26).
- Then, in order: `vocab.yaml` (one section, one trait, every state neutral, no weights); the rows, independent leads only,
  each allele checked on GRCh38; the three ADH1B variants that passed in the African-ancestry sample are the only candidates
  for tier A, by the paper's own criterion (pmid-40322774#q8), everything else tier B.
- Plan review done (649709684, 2026-12-13): one-endpoint alcohol use disorder pilot, source and wording revised in REQUIREMENTS.md;
  the wider list deferred.

## Done

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported, never how large its effect is. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. No result in this module has this letter yet. |
| B | Found in one very large study, at the strict standard such studies use, and not yet confirmed in a separate group of people. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. No result in this module has this letter yet. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |
