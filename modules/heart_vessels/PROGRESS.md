# Heart and vessels: curation progress

The curator's order of work for this module, and why that order.


## Atrial fibrillation (2026-12-28)

- **40 rows written from Yuan 2025**, tier A each, on the model-reviewer's rule (655654622): discovery P below 5e-8 and
  UK Biobank P below 0.05 with the same allele and sign, single letters, no A/T or C/G pairs, the 40 strongest by
  discovery P of 271. Odds ratio per copy is exp of the printed log odds; each row uses its own case and control counts.
  Gene labels are the nearest protein-coding gene in Ensembl (the workbook names none). Heritability: twins 62 %
  (Christophersen 2009), common spots 22.1 % (Weng 2017). Next: the reviewer reads the rows, then the module seat
  builds a patch; later, the other 231 replicated leads.

## Next

- **Done 2026-12-26, from the review of 0.1.2 (`curator-scripts/heart/review_0_1_2b.py`):** every text says that the paper
  compared its newly found spots, together, in Japanese people and in people of African ancestry (pmid-38689001#q126), and
  that its text gives no figure for a single spot. Supplementary Table 10, which may give one per spot, is not in the cache.
  `check rows` still fails on three README lines of the heritability table, which wait for the module seat to follow the
  vocabulary's 17.4, 18.8 and 16.1 %.
- Blood pressure is written; atrial fibrillation and heart failure wait for the two genome reports, as the plan review asked.
- Plan review done (649707750, 2026-12-13): the first release narrowed and the review's rules folded into REQUIREMENTS.md. Waits for its turn in the queue (one module at a time).

## Done

## Blood pressure, written 2026-12-22

113 rows from Keaton 2024 (PMID 38689001), the largest blood pressure study: 1,028,980 people of European
ancestry, 2,103 independent signals, of which 113 are newly reported. Note: corpus/pmid-38689001.md, 124 quotes.
Three sections, by the trait the paper calls each lead's strongest: 40 for the upper number of a reading, 42 for
the lower, 31 for the gap between them.

- **All 113, not only the stricter 35.** REQUIREMENTS.md records two readings of the first release: its seed-list
  rule takes the 113 new loci, and its order-of-curation line, narrowed in the plan review, takes the 35 that
  clear P below 5e-9. The lead asked for the 113 on 2026-12-22. Both are served: all 113 are written, and the 35
  carry the `stricter_threshold` flag, so a release can take either set without the paper being read again.
- **Every row is tier B.** The study is single-stage, with no separate replication sample, so no lead here is
  replicated. A later increment can look for an independent study of the same trait.
- **The unit is millimetres of mercury per copy**, as the tables' footnote states, and every effect is a fraction
  of one millimetre. Each conclusion says that a cuff measures the thing itself in a minute, and that weight,
  salt, alcohol, exercise and medicines move a reading far more.
- **Heritability comes from a twin study**, Kupper 2005 (corpus/pmid-15557390.md): 44 % to 57 % for the upper
  number and 46 % to 63 % for the lower, in 535 twins and 257 of their siblings. Keaton 2024 also prints the
  share common spots explain together, 17.4 %, 18.8 % and 16.1 % in the Lifelines cohort (pmid-38689001#q125): this
  line said until 2026-12-26 that it printed none. The gap between the two numbers has a twin range from Snieder 2003.
- **Genotype states are kept, against draft Decision 4.** The draft said every genotype state should be `neutral`.
  Anton asked on 2026-12-13 for a risk-to-protection picture in the report, which needs a state, so a copy of an
  allele that raises a reading is `risk` and one that lowers it is `protective`, while no weight is computed. The
  module's author can overturn this.

## For the README: how common is it (written 2027-01-02, for the module seat)

Every figure is quoted in its paper's note in `corpus/`. A blood pressure reading is something everyone has, so the two rows on it give how many people come to have high blood pressure, the illness a high reading is called; both numbers share one figure because the paper counts them together. No row for: Blood pressure: the gap between the two numbers.
Nothing may multiply a percentage by an odds ratio (docs/ROADMAP.md, the item on this table).

| Report section | How common | Population | Source |
|---|---|---|---|
| Blood pressure: the upper number | about 90 in 100 get high blood pressure after 55, if they live long enough | Framingham, United States, 1,298 people followed from 1976 to 1998; high means 140 over 90 or more, or taking medicine for it | PMID 11866648 |
| Blood pressure: the lower number | about 90 in 100 get high blood pressure after 55, if they live long enough | the same people and the same mark | PMID 11866648 |
| Atrial fibrillation: an irregular, often fast heartbeat that raises the chance of a stroke | from age 40 on, 26 in 100 men and 23 in 100 women get it | Framingham, United States; atrial flutter is counted with it | PMID 15313941 |

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported. Only S also says that the effect is large. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| S | A strong effect that matters by itself and is well confirmed. No result in this module has this letter yet. |
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. |
| B | Found in one very large study, at that study's own strict standard, and not yet confirmed in a separate group of people. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. No result in this module has this letter yet. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |

## The gene a spot most likely acts on (2027-01-02)

Most spots here sit beside a gene and not inside one, and the row's gene is the label its paper prints. For every row whose text says "in or beside", Open Targets was asked which gene the spot most likely acts on (its public service, data version 26.09). A row counts as clear when every finding of the row's own trait at that place puts the same gene first, and every such score is at least 0.5.

| Answer | Rows | What happened to the text |
|---|---|---|
| Clear, and the gene the row names | 30 | all gained the sentence |
| Clear, and another gene | 10 | read one by one: 5 gained the sentence with the predicted gene, 5 keep their text |
| One gene first, but a score under 0.5 | 24 | text kept |
| The findings name different genes | 6 | text kept |
| No finding of the row's own trait | 33 | text kept |
| The place is not held there | 10 | text kept |

So 35 of 113 rows, 105 results, now say after their first sentence: "The gene it most likely acts on is X. This is a prediction from the region and was not tested in an experiment." Each of those rows' `verdict_reason` names the data version, the number of findings and the scores. No evidence letter moved, and no `gene` field moved.

The five that name another gene: MYL9, CD164, RARB and POU3F3, where our label is no protein-coding gene, and PRKAB1 for a blood-pressure spot labelled CIT (twelve findings). The named gene agrees in 30 of 40 clear answers, a little less often than in bones, because more labels in this module are no protein-coding gene.

**Agreement is not proof.** The score counts the distance from the spot to the gene among its inputs, so it leans towards the nearest gene, which most of our labels are too.

### For the README (for the module seat)

> Some results name "the gene it most likely acts on". That is a prediction by Open Targets, a public database, from everything known about the region. No experiment tested it, and it can be wrong.
