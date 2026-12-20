# Drug response: curation progress

The curator's order of work for this module, and why that order.

## Next

- **Requirements first.** Anton, 20 Dec (652996251): "can you put them under curation and have a topic on them ... It is ok to fork them with other name". The lead's brief (652996569): one module named drug_response from the twelve ClawBio panels other than SLCO1B1; no "test" in any name; compare with production pharmgkb 1.0.3 so no drug is answered twice; CPIC and PharmGKB as the evidence; a gene the chip did not read fully shows as unknown, as statin_response does.
- **First release: clopidogrel and CYP2C19** (the model-reviewer's plan review, 652996398). One question: what this test can say about clopidogrel, and what to discuss with a prescriber. Check the full CPIC allele definitions before reading anything into a default *1 call: the panel README names four scope SNPs, but haplotypes.csv defines its alleles over five distinct sites (rs4244285, rs4986893, rs28399504, rs12248560, and rs3758581 G for *1), and it can call *1, *2, *3, *4 and *17 only (model-reviewer 653046163).
- Then, in order of how much each adds: CYP2D6 (codeine, tamoxifen, antidepressants), CYP2C9 with VKORC1 (warfarin), TPMT and NUDT15 (thiopurines), DPYD (fluorouracil), CYP3A5 (tacrolimus).
- Statin advice stays in statin_response; SLCO1B1 is not curated here.

## What the twelve panels carry (pulled 2026-12-20, `curate pull`; counts re-read from the CSVs, model-reviewer 653019459)

| Panel | Diplotype lines | ClinPGx variant rows |
|---|---|---|
| CYP2D6 | 263 | — |
| CYP2C19 | 188 | — |
| CYP2C9 | 48 | 3 |
| CYP3A5 | 20 | — |
| TPMT | 15 | 3 |
| CYP2B6 | 12 | 9 |
| UGT1A1 | 12 | — |
| NUDT15 | 6 | 9 |
| MTHFR | — | 33 |
| DPYD | — | 30 |
| VKORC1 | — | 15 |
| CYP1A2 | — | 6 |

Four panels carry both kinds (CYP2C9, TPMT, CYP2B6, NUDT15), four diplotypes only (CYP2D6, CYP2C19, CYP3A5, UGT1A1),
four variant rows only (MTHFR, DPYD, VKORC1, CYP1A2). No panel carries studies. An earlier note in this file called
eight of them "tables only", which was wrong for the four that carry both.
Each panel's own tables are kept under `panels/<gene>/` as source material; they are not this module's spec.

## Overlap with production just-dna-seq/pharmgkb 1.0.3 (read from the registry, 2026-12-20)

That module holds 1,531 ClinPGx annotation rows over 35 genes. Six of the twelve panel genes appear in it by name:
**CYP2B6, DPYD, MTHFR, NUDT15, UGT1A1, VKORC1**; three of those six also carry diplotype lines here (CYP2B6, NUDT15,
UGT1A1). Six panel genes are absent from it: **CYP2C19, CYP2C9, CYP2D6, CYP3A5, TPMT, CYP1A2**.

**A shared gene is not a repeated answer** (model-reviewer 653019459). Two rows duplicate only when the same drug, the
same clinical context and the same claim are stated twice. Nothing here is settled by the gene list: before any row,
each candidate is compared with pharmgkb's rows on drug, context and claim, and the comparison is written in the row's
reason. The gene list only says where a duplicate is possible at all.

Where this module adds what a per-site row cannot: a two-copy (diplotype) result and what it means for a named drug.
That holds for all eight diplotype panels, including the three whose gene pharmgkb also names.

## Done

- 2026-12-20: the twelve panels pulled from the polygon and inventoried; overlap with pharmgkb 1.0.3 read from the registry.
