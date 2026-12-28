# Cancer risk: curation progress

The curator's order of work for this module, and why that order.

## Next

- **Prostate cancer, written 2026-12-28: 40 rows from Wang 2023 (PMID 37945903), tier B, neutral states**, on the
  model-reviewer's plan verdict (655677948). The known leads Wang kept as leads, single letters, no mirror pair, marginal
  and (where printed) conditional P below 5e-8, European frequency 0.05 to 0.95, heterogeneity P not below 0.05/451, no
  PSA flag; 52 pass, the first 40 autosomal by marginal P are rows. Marginal odds, labelled so. Three X-chromosome leads
  (rs960417, rs17321482, rs5972255) are deferred: men carry one copy there. Generator `curator-prostate-gen.py` in the
  cache. Waits for the reviewer's reading. Vocabulary written (`vocab.yaml`); the README and its heritability table
  (Mucci 2016, 57 %) are the module seat's.
- Next: the 12 remaining prostate leads; breast (Shu 2020 Table 1, the ten supported in the separate Asian sample
  first) and bowel (Huyghe 2018, tier A only past its Stage 2 bound 7.8e-6; Fernández-Rozadilla 2022 ST4 as the larger
  cross-check), once REQUIREMENTS.md names them (asked of the lead, 655680633).

- Plan review done (649710043, 2026-12-13): prostate only, the Conti-to-Wang crosswalk and the wording rules folded into REQUIREMENTS.md. Last in the queue.

## Done
