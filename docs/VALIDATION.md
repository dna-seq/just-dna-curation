# Validation

How a module is validated for the paper: every check is code, run the same way on every module it fits, with its
result reported as a count and a 95 % interval. Draft 1, 2026-12-14, after Anton: "draft and talk with just-dna-lite/lead
if we can have a code that will be battletested and that will be used to validate production modules for the paper
(those of them that can, as not all of modules fit)". ROADMAP RM17.

The question each check answers is the one a reviewer asks of an AI-curated module: **did it make anything up, and did
it copy what it cites correctly?** None of them says a variant predicts a trait in a person; the papers say that, and the
module reports it with their numbers.

## The checks

| # | Check | Independent of the curation? | Fits | Code | State |
|---|---|---|---|---|---|
| V1 | Every quote a row cites is found word for word in the paper's cached full text | the paper itself | every module | `curate check quotes` | runs |
| V2 | Every number a genotype's text prints (P, beta, OR) is one the row's fields carry; every headline counts the effect allele | the row itself (consistency) | every module | `curate check rows` | runs |
| V3 | Each cited study's variant, effect allele, direction and p against the GWAS Catalog's entry for the same paper | EBI's curators, who filled none of our values | modules built from GWAS papers the Catalog indexes | `curate validate` | runs: 650 of 650 compared agree in direction (Sleep 300/300, Big Five 310/310, coronary 40/40) |
| V4 | Recall of each anchor paper's variants the Catalog lists (what the module left out, and why) | EBI's curators | as V3 | `curate validate` | runs: Sleep 298/316; Big Five and coronary low because their anchors' Catalog entries span traits and loci the modules hold as seed lines, not rows (to read per paper) |
| V5 | Direction replicated in an independent cohort's public summary statistics (FinnGen R12, Pan-UK Biobank) | another cohort | GWAS-based traits those cohorts measured | the module seat's script, to move into code shared with just-dna-lite | running |
| V6 | Direction against the weight of the same variant in PGS Catalog scores for the same trait (just-dna-lite's processed copy) | the score's authors; often the same GWAS, so it checks transcription, not biology | traits with a published score | just-dna-lite, `pipelines validate-module --checks v6` ([b012b9f](https://github.com/dna-seq/just-dna-lite/commit/b012b9f)) | runs: on production 2026-12-14, Big Five 276/325 (clumped scores 32/32); coronary not assessed, its rows carry no EFO id |
| V7 | Known-answer genomes: synthetic genotypes planted, the report must come out exactly as expected | the pipeline's own expectation | every module | just-dna-lite `pipelines validate-module` | runs (just-dna-lite b97230f) |
| V8 | Prediction of a trait DNA predicts well (eye colour by IrisPlex inputs) on openly phenotyped genomes (PGP) | self-reported phenotypes | skin_looks eye and hair colour only | proposed | waits for eye colour and the PGP download |

Kept apart, and reported as such: a sized human audit (about 50 random rows, one geneticist, blinded) and a blind second
extraction by another model family. Both wait for Anton's yes.

## What does not fit

A module whose rows rest on a candidate-gene study, a clinical classification (ClinVar) or a non-GWAS paper is outside
V3 to V6; it gets V1, V2 and V7, and says so. A study the Catalog does not index (a paper newer than its last curation, a
preprint) is unknown for V3 and V4, never counted as agreeing or disagreeing.

## Where the code lives

Checks on what a module states (V1 to V4) live here, in `curate`. Checks that need genomes, scores or cohort statistics
(V5 to V8) live in just-dna-lite, which holds the genomes, the processed PGS Catalog and the report pipeline, so that one
tested implementation validates every module for the paper. Each prints the same table: per module, n checked, agreeing,
disagreeing, unknown, with a 95 % Wilson interval.

## `curate validate`, as it stands

Each PubMed study a row cites is compared with the GWAS Catalog's associations for the same paper (v2 API, cached
under `$CURATION_CACHE/gwas-catalog/`). Per comparison: `agrees`, `p_differs` (allele and direction agree, the
p-values more than a factor of 10 apart: the Catalog often records another analysis of the paper, such as a combined
sample), `direction_differs` (a fault until shown otherwise; exit 1), and the unknowns, never counted either way:
`not_listed`, `no_size`, `catalog_allele_unknown`, `allele_unmatched`, `no_pmid`. A study reporting only a Z takes its
sign for the allele it names. `modules/<name>/validation.csv` keeps every comparison.

## Where it stands (2026-12-14)

V1 to V4 run here (`curate check quotes`, `curate check rows`, `curate validate`), with `curate check alleles` against the
GRCh38 record and 1000 Genomes Europeans. V5 to V8 are just-dna-lite's (its RM17, `pipelines validate-module`; V5 handed
over by the module seat). The sized human audit and the blind second extraction wait for Anton's yes.
