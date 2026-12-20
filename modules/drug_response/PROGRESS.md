# Drug response: curation progress

The curator's order of work for this module, and why that order.

## Next

- **Requirements first.** Anton, 20 Dec (652996251): "can you put them under curation and have a topic on them ... It is ok to fork them with other name". The lead's brief (652996569): one module named drug_response from the twelve ClawBio panels other than SLCO1B1; no "test" in any name; compare with production pharmgkb 1.0.3 so no drug is answered twice; CPIC and PharmGKB as the evidence; a gene the chip did not read fully shows as unknown, as statin_response does.
- **First release: clopidogrel and CYP2C19** (the model-reviewer's plan review, 652996398). One question: what this test can say about clopidogrel, and what to discuss with a prescriber. Check the full CPIC allele definitions before reading anything into a default *1 call: the panel defines four sites only.
- Then, in order of how much each adds: CYP2D6 (codeine, tamoxifen, antidepressants), CYP2C9 with VKORC1 (warfarin), TPMT and NUDT15 (thiopurines), DPYD (fluorouracil), CYP3A5 (tacrolimus).
- Statin advice stays in statin_response; SLCO1B1 is not curated here.

## What the twelve panels carry (pulled 2026-12-20, `curate pull`)

Star-allele panels, tables only, no variant rows and no studies: CYP2C19 (8 haplotypes, 188 diplotype lines), CYP2C9 (90, 48), CYP2D6 (162, 263), CYP3A5 (10, 20), TPMT (49, 15), NUDT15 (19, 6), CYP2B6 (50, 12), UGT1A1 (4, 12).
Variant panels (`pharm_variants.csv`, ClinPGx annotations): MTHFR (33 rows), DPYD (30), VKORC1 (15), CYP1A2 (6).
Each panel's own tables are kept under `panels/<gene>/` as source material; they are not this module's spec.

## Overlap with production just-dna-seq/pharmgkb 1.0.3 (read from the registry, 2026-12-20)

That module holds 1,531 ClinPGx annotation rows over 35 genes, and already covers six of the twelve panel genes:
**CYP2B6, DPYD, MTHFR, NUDT15, UGT1A1, VKORC1**. It covers none of the star-allele genes
**CYP2C19, CYP2C9, CYP2D6, CYP3A5, TPMT, CYP1A2**, which is where this module adds something: a diplotype call and
what it means, rather than one row per site.
So: the star-allele genes are this module's first scope, and a variant-panel gene is curated here only where a row says
something pharmgkb's rows do not. To decide, per gene, before any row.

## Done

- 2026-12-20: the twelve panels pulled from the polygon and inventoried; overlap with pharmgkb 1.0.3 read from the registry.
