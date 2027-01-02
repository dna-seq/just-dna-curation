# Cancer risk: curation progress

The curator's order of work for this module, and why that order.

## Next

- **Prostate cancer, written 2026-12-28: 40 rows from Wang 2023 (PMID 37945903), tier B, neutral states**, on the
  model-reviewer's plan verdict (655677948). The known leads Wang kept as leads, single letters, no mirror pair, marginal
  and (where printed) conditional P below 5e-8, European frequency 0.05 to 0.95, heterogeneity P not below 0.05/451, no
  PSA flag; 52 pass, the first 40 autosomal by marginal P are rows. Marginal odds, labelled so. Three X-chromosome leads
  (rs960417, rs17321482, rs5972255) are deferred: men carry one copy there. Generator `curator-prostate-gen.py` in the
  cache. **The reviewer kept all 40 (655689633)**, with one correction: rs1861270 printed 1.04 where Wang's 1.0454 rounds
  to 1.05, because the stored odds had been rounded to three places first; the row now stores 1.0454 and the generator
  keeps four places. A sweep found no other row affected. Next is the module seat's test build. Vocabulary written (`vocab.yaml`); the README and its heritability table
  (Mucci 2016, 57 %) are the module seat's.
- Next: the 12 remaining prostate leads, as the next increment after the first build (candidates:
  `curator-pc_cand_all.tsv` in the cache); breast (Shu 2020 Table 1, the ten supported in the separate Asian sample
  first) and bowel (Huyghe 2018, tier A only past its Stage 2 bound 7.8e-6; Fernández-Rozadilla 2022 ST4 as the larger
  cross-check), once REQUIREMENTS.md names them (asked of the lead, 655680633).

- Plan review done (649710043, 2026-12-13): prostate only, the Conti-to-Wang crosswalk and the wording rules folded into REQUIREMENTS.md. Last in the queue.

## Done

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported, never how large its effect is. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. No result in this module has this letter yet. |
| B | Found in one very large study at the strict standard such studies use, and not yet confirmed in a separate group of people. A larger study that counts the same people again is no confirmation. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. No result in this module has this letter yet. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |
