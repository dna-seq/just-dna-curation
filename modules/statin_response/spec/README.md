# Statin response genetics

How inherited differences change what a statin does: how much of the drug reaches the bloodstream,
how likely muscle symptoms are, and how far LDL cholesterol falls.

**Not medical advice.** Nothing here decides whether somebody should take a statin. Dose and
drug interactions outweigh every variant in this module, and no statin should be started, stopped or
changed on a genotype alone.

## Where this module came from

A themed evidence bundle handed to the author on 2026-10-23 — a 44 kB handout, 46 triaged variants,
42 star-allele rows, 72 quotes and 106 GWAS Catalog associations — plus the CPIC snapshot
`cpic_snapshot_b0ffd4c6f010`. Origin matters for what happens next: the CPIC half follows CPIC's
release cadence, the variant half follows the literature's, and the two go stale at different rates.

Written by an agent (`claude-opus-5`) in one session. Every claim here was re-derived from a source
this session read; the bundle was treated as a set of leads, not as evidence. That was the right
call twice — see *What the bundle got wrong* below.

## The two layers, and why they are separate

**`diplotypes.csv` / `haplotypes.csv` / `allele_function.csv` — drafted from CPIC, carried verbatim.**
7,296 diplotype rows: every SLCO1B1 and CYP2C9 allele pair CPIC publishes, with its function
phenotype, and for SLCO1B1 the per-statin prescribing recommendation for simvastatin, atorvastatin,
pravastatin, pitavastatin and lovastatin. No judgement of ours is in these rows.

**`variants.csv` / `studies.csv` — authored here.** 27 rows over 9 loci, three genotypes each, with
20 study rows behind them. This is where the reading lives: what a result means for a person, how
large the effect is, and how much to lean on it.

A variant appears in one layer or the other, not both. CYP2C9 `*2` and `*3` are in the CPIC layer as
star alleles and are deliberately **not** repeated as variant rows — one claim, one home.

## What the CPIC layer cannot say, and why

Three gaps, all upstream and none of them hidden by a workaround:

| Missing | Why |
|---|---|
| rosuvastatin × SLCO1B1 | CPIC keys that recommendation on SLCO1B1 **and** ABCG2 together. No authored table is keyed on two genes (upstream RM28), so no row can hold it. |
| fluvastatin × CYP2C9 | Same shape: CPIC keys it on CYP2C9 **and** SLCO1B1. |
| ABCG2 alleles entirely | CPIC names this gene's alleles as HGVS strings (`rs2231142 variant (T)`) rather than star alleles, which the haplotype tables refuse (upstream RM253). |

The ABCG2 recommendation is therefore stated in the `rs2231142` variant rows instead, which is where
a consumer will find it. The two multi-gene recommendations are stated nowhere in this module; a
reader who needs them should read CPIC's guideline directly (PMID 35152405).

368 of the 741 SLCO1B1 diplotypes are labelled `Indeterminate`. That is CPIC's own label for a pair
containing an allele it has not characterised, and it is kept as published rather than cleaned up.

## The nine authored loci

| Variant | Gene | What it is about | Direction of the minor allele |
|---|---|---|---|
| rs4149056 | SLCO1B1 | muscle symptoms, drug exposure | risk — with a large caveat, below |
| rs59502379 | SLCO1B1 | muscle symptoms in African ancestry | risk, suggestive |
| rs2231142 | ABCG2 | rosuvastatin exposure **and** LDL lowering | both ways — flagged `pleiotropic` |
| rs429358 | APOE | LDL response (ε4) | risk |
| rs7412 | APOE | LDL response (ε2) | protective |
| rs10455872 | LPA | *apparent* LDL response | risk, and partly a measurement artefact |
| rs11591147 | PCSK9 | LDL response | protective |
| rs20455 | KIF6 | cardiovascular benefit | **none** — a settled negative |
| rs12975366 | LILRB5 | statin intolerance and myalgia | risk on the **reference** allele |

Two of these are unusual enough to state plainly:

**KIF6 is carried in order to say nothing happens.** A commercial test was once sold on the claim
that carriers benefit more from statins. Two large randomised trials found no difference. The rows
exist so that a reader holding an old test report gets a settled negative rather than silence.

**LPA is a measurement artefact as much as biology.** Routine LDL assays count cholesterol inside
Lp(a) particles, which statins do not lower, so carriers look like poor responders while the statin
works normally on the LDL it can reach. The real finding is the Lp(a) level itself, which wants its
own measurement and its own treatment.

**rs4149056 is deliberately weighted below its headline numbers.** The 4.5-fold and 16.9-fold odds
come from simvastatin 80 mg and severe muscle injury. A 2024 meta-epidemiological study
(PMID 39488449) found the pooled association disappears once corrected for publication bias, and a
2026 cohort on contemporary therapy (PMID 41910772) found nothing. Both are carried as study rows
beside the landmark trial rather than left out, because the disagreement is the state of the
evidence.

## What the bundle got wrong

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

## Weights

Declared in `module_spec.yaml` under `weighting:`. Short version: −1.0 to +1.0, set by hand, negative
means statin treatment is harder with this result. **Do not sum them** — the toxicity rows and the
LDL-response rows are about different outcomes, and the total means nothing.

## What is deliberately not here

- **SORT1/CELSR2 (rs12740374, rs646776) and GATM (rs9806699).** Both are real loci in the statin
  response literature. Neither was authored, because no source read in this session stated which
  allele carries the effect, and a guessed direction looks exactly like a measured one.
- **The research-tier variants in the bundle** — ABCB1, CETP, HMGCR, CLMN, CYP3A4/5, UGT1A1 and the
  rest. They carry no directional claim strong enough to put in front of a reader.
- **`trait_efo_id` on every row.** Mapping a free-text trait to an ontology term is inference, and
  nothing in this session established the right terms. The consequence is visible rather than
  hidden: the recorded `trait_currency` check reports *nothing to check*, because there is nothing
  to ask OLS4 about.
- **`clin_sig` on every row.** These are drug-response variants, not clinical-significance calls.
  Two recorded checks (`clinical_significance`, `published_refutation`) therefore ran over zero
  subjects. **A check that ran over nothing is not a check that passed.**

## Resolution and identity

`enrich --strict` resolved 130 subjects with zero reference mismatches and zero stale rsIDs. VRS
allele identity covers 166 of 183 alleles (91%). The 17 without one, and the 13 `source="authored"`
rows in `resolution.csv`, are two different situations:

- **Six rows have no rsID at all** — CPIC gives a position and no rs-number for those defining
  variants. Nothing can ever fill them.
- **Seven rows carry a live rsID the Ensembl snapshot does not know** (`rs2492587526` and six
  others, all recently minted). A newer Ensembl lane would fill these.

Nothing in the sidecar distinguishes the two, which is filed upstream as format-tree `S127`. No
diplotype in this module needs a VRS id for those seven, so the gap is recorded rather than chased.

Two CYP2C9 deletion rows (`rs9332131`, `rs1304490498`) carry a CPIC coordinate that disagrees with
Ensembl by 1 and 7 bases — an indel anchoring convention, not an error in either source. The
compiler leaves them exactly as authored and declines to complete them from a locus the row
disagrees with, which is the correct behaviour and is why the compile warns.

One row was removed from the CPIC draft: CYP2C9 `*85`, which arrived with no function and no
definition and which no diplotype names. The removal is logged in `logs/authoring.log` with its
reason, and the removed bytes were captured and hash-verified first.

## Licence

The CPIC-derived tables are CC BY-SA 4.0 **plus a no-sale clause**: this module may not be sold.
`licensing.csv` records that as `declared_use=non_commercial`, and the compiler enforces it. Article
quotations in `studies.csv` are short excerpts under the terms of each article; the open-access ones
are CC BY.

Content derived from CPIC (https://cpicpgx.org), part of ClinPGx. Coordinates from Ensembl.
Literature metadata from PubMed and Europe PMC.
