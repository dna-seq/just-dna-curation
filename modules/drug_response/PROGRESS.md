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

### The comparison itself, run drug by drug (2026-12-20)

pharmgkb 1.0.3's authored table was downloaded and every drug named in it matched against every drug named in the
twelve panels. Same drug **and** same gene, so a duplicate is possible and must be settled before any row:

| Panel | Drug | pharmgkb's gene for it |
|---|---|---|
| CYP2B6 | efavirenz | CYP2B6 |
| DPYD | fluorouracil, capecitabine | DPYD |
| MTHFR | methotrexate | MTHFR (also ATIC, SLC19A1) |
| NUDT15 | azathioprine, mercaptopurine | NUDT15 |
| VKORC1 | warfarin | VKORC1 (also CYP4F2) |

Same drug, different gene, so no duplicate, but worth naming in the row's reason so a reader meeting the drug twice
knows why: CYP2C19 clopidogrel against pharmgkb's CES1 rs71647871 (six rows, evidence 2B, on how fast the body
hydrolyses clopidogrel rather than how it is activated); CYP3A5 tacrolimus against pharmgkb's CYP3A4; TPMT
mercaptopurine against pharmgkb's NUDT15.

No overlap of any kind: CYP1A2, CYP2C9, CYP2D6, UGT1A1 (pharmgkb names UGT1A1 but for other drugs).

**The first release is clear.** pharmgkb 1.0.3 holds **no CYP2C19 row at all**, and its only clopidogrel rows are the
six CES1 ones above: a different gene and a different claim. So the clopidogrel–CYP2C19 rows repeat nothing in
production, and each row's reason says so in those terms.

## Blocked: this module cannot be exported in the row format as it stands

`curate export drug_response` refuses — the module has no `seed/`, and none can be made, because `curate seed` copies
`spec/variants.csv` and `spec/studies.csv` and a star-allele panel has neither. The twelve panels are
`diplotypes.csv`, `haplotypes.csv` and `allele_function.csv`: a claim keyed on a **pair** of alleles.

The row format in `docs/FORMATS.md` is one row per variant, its genotypes the copies of one allele at one site. It
cannot hold a CPIC recommendation, because CPIC keys the recommendation on the diplotype and the indication, not on a
site. Writing the first release as five per-site rows instead would produce exactly what this module's REQUIREMENTS
forbid: a one-site answer that reads like the whole one, with no way to say what `*2/*17` means.

So the evidence work for the first release is done to the edge of the format, and the rows wait on code the curator
seat does not own. What is needed, stated as the module needs it rather than as an implementation:

1. `curate seed` and `curate export` to carry a module whose spec is diplotype tables, writing back the panel's own
   tables rather than `variants.csv`.
2. A curated row that keys on a gene, an allele pair and a clinical context, carrying the headline, the conclusion,
   the tier, the citation and the reason, as a variant row does for a site.
3. `curate check rows` to read such a row against the module's `vocab.yaml` and the corpus, as it does now.

Filed to the lead 2026-12-20. Until it lands, the module's curation is the requirements, the inventory, the overlap
comparison above and the drafted row text — all of which are independent of the format.

## Done

- 2026-12-20: the twelve panels pulled from the polygon and inventoried; overlap with pharmgkb 1.0.3 read from the registry.
- 2026-12-20: the diplotype-to-phenotype mapping confirmed complete in the panel itself — fifteen allele pairs over
  five callable alleles, each already carrying its phenotype, and clopidogrel's forty-five lines being those fifteen
  across three clinical contexts. Nothing had to be derived; the panel states it.
- 2026-12-20: the pharmgkb overlap run drug by drug against the downloaded table, not by gene name alone. The first
  release is clear of it; five same-drug same-gene pairs are named above for the releases that reach them.
- 2026-12-20: the CPIC clopidogrel guideline read in full and noted (corpus/pmid-35034351.md, 15 quotes, all located
  verbatim). It settles the three indications, confirms the panel's forty-five lines are faithful to its two tables,
  and gives the guideline's own sentences for the ten rows that carry no recommendation — the guideline declined,
  rather than this module failing to find its advice. It also states why a reduced result means less effect and not
  more, and that raising the dose is not an answer to one.
- 2026-12-20: the first release's row text drafted whole (`drafts/cyp2c19_clopidogrel.md`): five headlines and
  fifteen conclusions, five results across three indications, each read from the guideline note. Format-independent,
  so it is ready for whatever row shape lands.
- 2026-12-20: the format gap found and filed to the lead — the rows cannot be written until the row format can key on
  an allele pair.
