# Drug response: requirements

Drafted by the curator seat (2026-12-20) from the twelve ClawBio panels on the test registry, the lead's brief (652996569)
and the model-reviewer's plan review (652996398), for the person to correct. Anton, 20 December: "can you put them under
curation and have a topic on them ... It is ok to fork them with other name". Statins stay in `statin_response`;
SLCO1B1 is not curated here. Until the person says otherwise, the defaults below are in force.

## What the module reports

How a reader's inherited differences change what a named medicine does to them: how fast it is broken down, whether a usual
dose is likely to be too much or too little, and what that means to discuss with the prescriber. Each gene and drug is its
own answer. Nothing is added up across drugs, and nothing here tells anyone to start, stop or change a medicine.

First release: **clopidogrel and CYP2C19**, one question answered whole, rather than twelve genes answered thinly
(model-reviewer 652996398). Then, in the order each adds most: CYP2D6 (codeine, tamoxifen, antidepressants), CYP2C9 with
VKORC1 (warfarin), TPMT and NUDT15 (thiopurines), DPYD (fluorouracil), CYP3A5 (tacrolimus).

## What counts as evidence

- **Guideline**: a CPIC guideline, or a ClinPGx (PharmGKB) clinical annotation at level 1A/1B, naming the gene, the drug and
  the outcome. Every row says which drug and which outcome, and dates the guideline it read.
- **Research**: a published finding with no guideline behind it. Shown in its own group, said plainly to be research only.
- **Conflicting claims** between sources are resolved against the guideline and dated, or the row is not written
  (model-reviewer 652996398).
- **Two-gene advice is not stated** unless a table can hold it: CPIC keys some advice on two genes at once. Where it does,
  the module says the guideline uses both and names them, rather than giving a one-gene answer that reads like the full one.

## What the module must never say

- **A limited panel never proves a normal gene.** The CYP2C19 panel reads four sites; a *1/*1 call from it means no tested
  change was found, not that the gene works normally. Every such result says so in those words. The same holds for every
  gene here (the rule `statin_response` already follows for SLCO1B1).
- **A gene the file did not read is unknown**, never normal and never omitted silently.
- **No personal advice on an unknown or ambiguous result**: what to discuss with a prescriber, never what to do.
- **No duplicate answer.** A row is written only after its drug, clinical context and claim are compared with production
  `just-dna-seq/pharmgkb` 1.0.3; the comparison goes in the row's reason. A shared gene alone is not a duplicate
  (model-reviewer 653019459).

## Seed list

The twelve panels under `panels/<gene>/`, pulled 2026-12-20: eight with star-allele tables (CYP2D6, CYP2C19, CYP2C9, CYP3A5,
TPMT, CYP2B6, UGT1A1, NUDT15) and four with ClinPGx variant rows only (MTHFR, DPYD, VKORC1, CYP1A2); four of the eight carry
both. None carries studies, so every citation is read and quoted here.

## Decisions left to the module's author

1. **Scope of the first release.** Default: clopidogrel and CYP2C19 alone, published once it is right, the rest following as
   patches. Against it: a reader opening the module sees one drug and may think the others are missing rather than coming.
2. **The four variant-only panels (MTHFR, DPYD, VKORC1, CYP1A2).** Default: curated here only where a row says something
   production `pharmgkb` does not, decided per gene and written down. Against it: a reader may find the same gene answered
   in two modules with different wording, even where the claims agree.
3. **MTHFR.** Default: carried as a settled negative for the folate and drug claims it is sold under, as thrombophilia's
   panel markers are. Against it: it keeps a marker alive that nobody should be testing for.
4. **Acceptance cases before production** (model-reviewer 652996398): a fully resolved call, a partial panel, and an
   ambiguous two-copy result, each rendered and read on both genomes before any production ask.
