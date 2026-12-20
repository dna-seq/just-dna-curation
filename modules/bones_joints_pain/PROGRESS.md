# Bones, joints and pain: curation progress

The curator's order of work for this module, and why that order.

## Next

- **Sources and section rules, settled 2026-12-20 before any row** (the scout's per-trait sweep e53d4bd6, the
  lead's direction 653226651). Written down so the first curation pass does not decide them again.

  - **Take the larger source where one exists**, and name as the replication only a study independent of it:
    migraine Hautakangas 2022 (PMID 35115687, 102,084 cases, 123 loci) with the Million Veteran Program
    (Gasperi 2026, PMID 41420111) as the independent replication, since Choquet 2021 shares UK Biobank with it;
    carpal tunnel Skuladottir 2022 (PMID 35332129, 50 loci), which shares UK Biobank with Wiberg 2019; Dupuytren
    Riesmeijer 2024 (PMID 38172110, 56 loci), which contains Ng 2017's cohort and so does not replicate it, with
    a North American study (PMID 39570219) as a possible replication once its size is known. Osteoarthritis stays
    Boer 2021, replicated by the Million Veteran Program half of McDonald 2022 (PMID 36411363). Chronic pain stays
    Johnston 2019; Harlow 2026 (PMID 42209495) measures pain by long-term painkiller prescriptions and its FinnGen
    half is independent of UK Biobank. A 2.5-million migraine preprint is watched, not used.
  - **A study that shares a cohort with its predecessor does not replicate it**, even where that costs a
    replication we would like to claim. This is the standard everywhere in the module.
  - **Frailty reports a measure a reader can recognise in themselves.** Mak 2025 has the most leads (53) and is
    the trap: the hospital frailty risk score is built from how a health system coded someone's admissions, so a
    signal in it is partly a signal about using hospitals, and a reader asking whether they are likely to become
    frail cannot see themselves in it. Use the deficit index (Atkins 2021) or Fried's phenotype (Ye 2023), and
    open the section by saying what frailty means there - slower, weaker, more tired, more likely to fall, not a
    hospital code. Settled; it needs nothing from Anton unless the evidence pushes back, and then with the
    evidence.
  - **Osteoarthritis: a larger source than Boer 2021 exists** (the model-reviewer's plan review, 653227872):
    Hatzikotoulas 2025, PMID 40205036, up to 489,975 cases and 1,472,094 controls. The scout's search missed it
    because its title says "Translational genomics" and the filter read titles only; the scout is adding it and
    checking its cohorts against Boer and the Million Veteran Program. Four rules for writing from it, taken as
    given:
    - prefer the matching direct analysis, joint-specific or any-site, over a combined one where both exist;
    - **962 associations across analyses are not 962 rows.** The same signal counted once per analysis is one
      finding; the row count follows independent signals, not table lines;
    - compare Boer's corrected estimates allele by allele and endpoint by endpoint before calling anything new;
    - replication stays unverified until both the cohorts and the direction match, however much we would like it.
  - **The first release stays on joint disease and back pain** (same review). Other traits wait rather than
    widening it.

  - **The thin traits ship thin and labelled, or not at all.** Back pain (Stanaway 2025), all-site fracture
    (Morris 2019, with Nethander 2022's five hip-fracture signals), trigger finger (Patel 2022), muscle weakness
    (Jones 2021) and falls (UK Biobank alone, APOE only in Smith 2023) each rest on one study. Each section says
    so plainly and none may read as confidently as migraine will. Where a trait cannot carry a section honestly it
    is left out with the reason written down, as tinnitus and wrinkles were in the other two modules.

- Plan review. First scope: osteoarthritis and back pain; check Stanaway's correction and phenotype against Suri before preferring it, missing Suri leads logged as unverified; fracture kept apart from density and forearm fracture; ageing traits deferred.
- All four (model-reviewer's plan review, 649633018, 2026-12-13, accepted): the displayed trait follows the release question, never the smaller P across traits, and no tier passes between traits; D only on convincing contrary evidence, inconclusive findings recorded apart; first release: direct genome-wide leads only, C and MTAG-only findings in a research queue; A upgrades wait while independence is unknown. These amend REQUIREMENTS.md's rules where they differ; to fold into the draft at its first row.
## Done
