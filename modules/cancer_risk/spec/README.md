# Cancer risk, version 0.1.1

A module about common DNA spots tied to cancer. This first version covers one cancer, prostate cancer, with 40 places
in the DNA. Each row says which version of a spot was slightly more common among men who had prostate cancer than among
men who did not, in one very large study.

**Every effect here is small.** Each copy of a listed version went with between 1.04 and 1.26 times the odds. No single
spot says whether a person will get the cancer, and the spots are not added up into a score. Age, ancestry and family
history matter far more than any spot listed here.

**This is not a test for inherited cancer syndromes.** It does not read the rare changes in genes such as BRCA1, BRCA2 or
the mismatch repair genes that can raise the chance of cancer a great deal and run in families. A person with several
relatives who had cancer, or one who had it young, should talk to a doctor whatever this module shows. The module gives
no advice on screening. Not a diagnosis.

Curated in just-dna-curation from `modules/cancer_risk/`: what the module reports and what counts as evidence are in its
`REQUIREMENTS.md`, each variant's reading in `rows/`, the order of work in `PROGRESS.md`.

## Who this applies to

Prostate cancer associations in research. Applies only to people with a prostate.

Each result gives what one large study found for a version of a DNA spot, per copy. It is not a personal risk, and the
figures of different spots are not combined.

## What each trait is

- **Prostate cancer: cancer of the prostate gland, for anyone who has a prostate:** the prostate is a small gland below
  the bladder. Cancer of it is common in older age and often grows slowly. The rows come from a study of about 156,000 men
  with prostate cancer and 788,000 without, of European, African, Asian and Hispanic ancestry. The 40 places listed here
  were linked to prostate cancer in earlier studies, and this larger study kept each of them. Each text gives the odds pooled
  across the four groups and says in which groups the spot's own result was clear. The earlier studies share people with this
  one, so they do not count as a separate confirmation. A result here applies only to someone who has a prostate.

## How heritable is it

One row per report section. **Genes overall** (twin or family studies) says how much of the differences between people
comes from genes at all. **Share explained by common DNA spots** says how much of it spots like the ones in this
module can see. Both figures describe differences across a population: neither says how much one spot, or this
module, tells about one person. "Not yet found" means no estimate has been read yet for that exact measure: it never
means that no DNA spots were found.

| Report section | Genes overall (twin or family studies) | Share explained by common DNA spots | What it means |
|---|---|---|---|
| Prostate cancer: cancer of the prostate gland, for anyone who has a prostate | 57 % (between 51 and 63 %, in Nordic twins followed for decades) | not yet found | High: more than half of the differences between men in who gets it come from genes. The 40 spots here are a small part of that |

## What this module cannot tell you

- **Nothing about rare inherited changes.** See above: those need a different test and a doctor.
- **Nothing about other cancers yet.** Breast and bowel cancer are planned for later versions.
- **Nothing about how the cancer would behave.** The study compared men with and without a diagnosis. It does not say
  whether a cancer would grow fast or slowly.
- **A result is weaker for some ancestries.** For many spots the Asian and Hispanic groups were too small to give a clear
  result of their own, and each text says so.

## What changed in 0.1.1

- **Each result is marked as a study's estimate,** so a report gives the study's odds per copy once for each place and works out
  no figure for a person.
- No spot was added or removed, and no figure or direction changed.

## What changed in 0.1.0

The first version: 40 places in the DNA, in one section, from one study. No polygenic score. It was a test version and was not released.

## How the rows were chosen, for anyone checking the module's work

- **Source.** Wang 2023 (PMID 37945903), Supplementary Table 4: the multi-ancestry marginal odds ratio per risk allele of
  the leads known before it that it kept as leads. Supplementary Table 6 gives the heterogeneity between ancestry groups,
  Supplementary Table 7 the nearest gene and whether a spot is also tied to PSA levels. Heritability: Mucci 2016 (PMID 26746459).
- **Which leads.** Of the leads known before the study that it kept, those with a single-letter change that is not an A/T or
  C/G pair, a European frequency between 5 and 95 %, no clear difference between ancestry groups, and no flag for PSA. Fifty-two
  pass; the 40 with the strongest result outside the X chromosome are listed. Three leads on the X chromosome are left for later,
  because men carry one copy there.
- **PSA.** We excluded variants flagged in the study as linked to levels of prostate-specific antigen (PSA), a blood marker used
  in testing. That filter cannot rule out every effect of testing on who received a diagnosis.
- **Tiers.** The letter says how well a spot's link to the cancer is supported, never how large its effect is. B: a lead
  of the source study, genome-wide significant there; a lead found earlier and confirmed by a larger study that reuses the
  earlier study's people stays B. Every result in this version has the letter B.
- **Marginal odds.** The figure is each spot's own odds ratio, not adjusted for the other spots near it.
- **Effect alleles are not re-oriented.** The risk allele is exactly the one the table prints.
- **No weights.** Every result is marked neutral, whichever way it points, and nothing here is added up.
