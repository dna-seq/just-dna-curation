# Statin response genetics (version 0.2.1)

How inherited differences change what a statin does: how much of the drug reaches the blood, how likely muscle symptoms
are, and how far LDL cholesterol falls.

**Not medical advice.** Nothing here decides whether somebody should take a statin. Dose, the choice of statin and other
medicines outweigh every variant in this module, and no statin should be started, stopped or changed on a genotype alone.
A doctor or pharmacist can order a guideline gene test where it matters.

## What each trait is

Each entry says what the section is, where its evidence comes from, and the main limit.

- **Muscle symptoms on a statin:** aches, weakness or, rarely, muscle damage while taking a statin. SLCO1B1 (two spots) is
  in the prescribing guideline of the international group that writes them (CPIC); LILRB5 is a research finding. The large early SLCO1B1 effects came from a high
  simvastatin dose, and later studies on today's doses find much smaller ones.
- **Statin blood levels:** how much rosuvastatin reaches the blood, read from ABCG2 rs2231142, which the CPIC guideline
  uses for rosuvastatin only. A higher level raises the chance of side effects.
- **LDL lowering on a statin, research findings:** how far LDL cholesterol fell on a statin in research studies, for APOE
  (two spots), LPA, PCSK9 and KIF6. No guideline uses any of them, and for KIF6 large trials found no clear difference in
  benefit.

## How heritable is it

One row per report section. **Genes overall** (twin or family studies) says how much of the differences between people
comes from genes at all. **Common DNA spots** says how much of it spots like the ones in this module can see. When that
share is low, most of what genes do for that trait lies outside spots like these. Both figures describe differences across a
population: neither says how much one spot, or this module, tells about one person. "Not yet found" means no published
figure has been read yet for that exact measure; a figure for a related measure is labelled "related:" and never stands in for it. "Not applicable" means the question does not apply to that section, because it reads the pair of gene versions you carry rather than comparing people with each other. Each figure is for the section's own trait. A few spots in a section also carry a study of another trait,
because they lead two traits at once; that other trait's figure is in its own section or module, never this one. Where a
section holds rows of more than one trait, its row names each.

| Report section | Genes overall (twin or family studies) | Common DNA spots | What it means |
|---|---|---|---|
| Muscle symptoms on a statin | not yet found | not yet found | Unknown: no twin, family or common-variant estimate found for muscle symptoms on a statin |
| Statin blood levels | not yet found | not yet found | Unknown: no twin, family or common-variant estimate found for statin blood levels |
| Fluvastatin: how quickly your body clears it | not applicable | not applicable | This section reads the two gene versions you carry and says what they do. It does not compare people with each other, which is what a heritability figure measures |
| LDL lowering on a statin, research findings | about 12 % (family studies, first-degree relatives who both took a statin; uncertain, standard error 0.086, not significant) | not yet found | Uncertain |

For LDL lowering, most of the difference between people comes from other things: the statin and its dose, other
medicines, diet and taking it as prescribed. The guideline variants for muscle symptoms and blood levels are single
spots with larger effects, but no study has measured how much of either trait as a whole is inherited.

## What is in it

| Variant | Gene | Section | Tier |
|---|---|---|---|
| rs4149056 | SLCO1B1 | Muscle symptoms | G |
| rs59502379 | SLCO1B1 | Muscle symptoms | G |
| rs2231142 | ABCG2 | Statin blood levels (rosuvastatin) | G |
| rs12975366 | LILRB5 | Muscle symptoms | E |
| rs429358, rs7412 | APOE | LDL lowering | E |
| rs10455872 | LPA | LDL lowering | E |
| rs11591147 | PCSK9 | LDL lowering | E |
| rs20455 | KIF6 | LDL lowering | N |

G: a gene and statin the CPIC guideline (PMID 35152405) acts on. E: an exploratory finding with no guideline behind it.
N: well tested, no clear difference.

Beside the variant rows, the module carries CPIC's SLCO1B1 star-allele tables as published: 118 haplotype definitions, 47
allele functions and 4,446 diplotypes with CPIC's function phenotype and, for simvastatin, atorvastatin, pravastatin,
pitavastatin and lovastatin, what each result means for that statin. The site rows for rs4149056 and rs59502379 speak only for their one site and
defer to the full SLCO1B1 result where the genome file gives one.

- **APOE:** each of the two rows counts only the letter at its own site. One site cannot tell the APOE type (e2, e3, e4);
  the texts say what the studies found only conditionally ("If you do have e4: ...").
- **LPA:** carriers can look like poor responders partly because routine LDL tests count cholesterol inside Lp(a), which
  statins do not lower.
- **KIF6** is carried to give a settled negative to anyone holding an old test report.

## What changed in 0.2.1

- The 3,705 SLCO1B1 diplotype lines for the five statins no longer carry CPIC's instructions to prescribers. Each names its
  statin and says what the result means for blood levels and muscle risk, and that the guideline gives the prescriber
  specific advice. No line tells the reader to start, stop or change a statin.

## What changed in 0.2.0

The first version curated in just-dna-curation, from test-sheep/test_statin_response 0.1.3.

- Every variant row re-read and re-quoted; three separate sections; no weights and no total.
- CYP2C9 left out of this version: its 2,850 diplotypes named no statin, and CPIC keys its fluvastatin advice on CYP2C9
  and SLCO1B1 together, which no table here can hold.
- No text tells anyone to change a statin.

## What this module cannot say

- **Two-gene recommendations:** CPIC bases rosuvastatin advice on SLCO1B1 and ABCG2 together, and fluvastatin advice on
  CYP2C9 and SLCO1B1 together. No table here is keyed on two genes, so neither is stated; read the CPIC guideline.
- **ABCG2 star alleles:** CPIC names this gene's alleles in a form the haplotype tables refuse, so ABCG2 is stated in its
  variant rows instead.
- 368 of the 741 SLCO1B1 diplotype pairs are labelled `Indeterminate` by CPIC itself and are kept as published.
- **How many copies of a gene you have.** This module reads the letters at single places in the DNA. It does not
  measure whether both copies of a gene are present. If one whole copy of SLCO1B1 is missing, the surviving copy can
  read as though both copies carried it, and the result looks like an ordinary two-copy answer. So a result here that
  reads as usual function means *the versions detected predict usual function, assuming both copies are present* — not
  that nothing was found, since several versions of this gene do carry letter changes and still work normally. Two
  versions CPIC names, `*48` and `*49`, are exactly that kind of missing copy — one whole, one partial — and CPIC
  publishes no letters for either, so nothing here can recognise them. Answering that question needs a laboratory test
  that counts how many copies of the gene are present, which a doctor or pharmacist can order; this module cannot.
- **Two versions this module's own tables never define.** `*48` and `*49` appear in 75 of the 741 SLCO1B1 pairs, which
  no result can therefore match. Those pairs are kept rather than deleted, so the gap is visible rather than silent.

## What the bundle got wrong (for anyone checking the module's work)

Checking rather than trusting changed two things:

1. **LILRB5 rs12975366 — the effect allele was the wrong way round.** The bundle recorded the `C`
   allele as the effect allele. The paper (PMID 29020356) says *"Those homozygous for Asp247 had
   increased odds of developing both definitions of intolerance"*, and Asp247 is the **reference**
   `T` allele. The risk genotype is `T/T`, which is also the common genotype. Authoring the bundle's
   direction would have inverted the claim on every row of this locus.
2. **Two provenance quotes were not verbatim in the retrieved text.** The APOE figures use a
   U+2212 minus where PubMed's plain text has a hyphen, and one quote contains `SLCO 1B1` with a
   space, an artefact of the XML. Both would have failed the quote check. Every quote in
   `studies.csv` was copied from text retrieved in this session instead.

Made with AI help; no human has reviewed the rows.
