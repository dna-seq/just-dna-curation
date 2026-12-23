📦 **Existing production modules — 24 on the main registry, and what happens to each**
📄 **Reports on you and Livia for all 24, 14 Dec:** [the index](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/649853210). We checked only that they download and lay out correctly.

⚠️ **Four need their sources reviewed, not just a new layout.** They are coronary 1.1.3, lipidmetabolism, vo2max and superhuman. Their rows carry no trait, no effect size and no unit, which the model-reviewer found on 14 Dec. Longevitymap and thrombophilia had the same fault and are already replaced. Each gets a finding in plain words first, and a bar only where a paper supports an effect per copy. All of them are in the queue below.

⚠️ **A report bug affects 15 of them.** The Evidence cell says "Population not specified" over studies that do name their population, in 2,212 of 2,264 rows. In 46 further rows, the citation for the study design names a different paper. Treat those two details as unreliable until just-dna-lite fixes the cell and the curator checks the citations.

✅ **Replaced in production on 19 Dec**
• lipidmetabolism went from 1.1.3 to 3.0.3 — 📄 [reports](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651967745)
• coronary went from 1.1.3 to 2.4.1 — 📄 [reports](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651945745)
• lactose_tolerance moved to just-dna-seq at 2.0.1 — 📄 [reports](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651945811). Its headlines give the share of the study's people who tested intolerant.

✅ **Replaced in production on 16 Dec**
• big_five_personality_snps moved to just-dna-seq at 3.2.6. The old copy is withdrawn once you run the command in message 650560870 with your key.
• thrombophilia went from 1.1.3 to 3.0.1.
• longevitymap went from 1.2.3 to 3.0.1, curated again — 📄 [reports](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/650741836), which the model-reviewer checked on 14 Dec. The legend for the evidence tiers is still open.
• New that day: sleep_rhythm_quirks 1.0.7 and skin_looks 0.4.0.

✅ **Muscle and strength — bodybuilding 2.0.1 in production**
just-dna-seq published it on 20 Dec, replacing 2.0.0, over 244 variants — 📄 [reviewed reports](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653042432).

🟡 **From the test registry, taken by how much a reader can act on them.** The model-reviewer listed 36 test modules that are not in production, in [message 651895022](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651895022).

🚀 **Statin response 0.2.1 in production, #24.** just-dna-seq published it on 19 Dec. The model-reviewer read both genomes and three test cases. It has three separate groups: muscle symptoms, rosuvastatin levels, and how much LDL falls.
📄 [both reports, 20 Dec, after the repeated technical label was removed](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653192693). Earlier pair: [reviewed 19 Dec](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651970619).
🟡 **The 20 Dec fault is answered, and 0.3.0 waits on a second review.** 75 of the module's 741 gene-pair results named gene versions the module never defined. Two of them, in CYP2C9, are now written out site by site. The other two cannot be: CPIC's own records say they are a whole and a partial deletion of the gene, so there is no site list that would define them, and we say that in the module rather than leaving the gap silent. A reader meeting one of them is told the copy may be missing instead of reading it as ordinary. 0.3.0 is rebuilt on the polygon and the model-reviewer is holding it a second time; production stays on 0.2.1 until it passes. After that come CYP2C9 and fluvastatin.

🚀 **Drug response 0.1.0 in production, #25.** just-dna-seq published it on 20 Dec. It covers clopidogrel and the gene CYP2C19 only. All 15 two-copy results are curated, over 45 lines and three treatment settings. Nothing overlaps the production module pharmgkb 1.0.3, which has no CYP2C19 row. It also sits [on the test registry](https://module-polygon.just-dna.life/ui/#/m/test-just-dna-curation/drug_response).
📄 **Assess, you and Livia:** [both reports for 0.1.0, 20 Dec](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653190766). Both reports match the panel, all four unread-site checks passed, and both report bugs are fixed: [just-dna-lite issue 48](https://github.com/dna-seq/just-dna-lite/issues/48) and [issue 49](https://github.com/dna-seq/just-dna-lite/issues/49).
➡️ Eleven further single-gene panels are seeded and wait on the drug list in the vocabulary. They cover CYP2D6, CYP2C9, VKORC1, DPYD, TPMT, NUDT15, UGT1A1 and others.

🟡 **Cognitive intelligence 2.0.4 is being corrected in production, on your word.** You said to fix it without asking, so it stays up while we work. Of its 32 spots, eight rested on small old studies rather than on the genome-wide work the other 24 come from. We read the papers each one cites: one is kept, seven are dropped, and each row says why in its own words. The best of the corrections is a memory gene whose row told a reader that two copies recall about a quarter more; twenty years of pooled studies support about half of one percent of the differences between people, and the row now says that. Still open: 60 rows carry weights we set by hand, the plain-words register is empty for all 96 rows, and the scout holds 24 papers to read.

⚪ **Not assessed yet.** We check each against the shared standard and then queue it. This order is the default, and you can tell the lead to change it.
• antonkulaga/risk_impulsivity_snps 2.0.4, with 474 variants
• antonkulaga/aggression_anger_snps 2.0.4, with 28
• just-dna-seq/superhuman 2.4.3, which needs its sources reviewed
• antonkulaga/smell 0.1.3
• winternewt/adhd_gwas_loci 1.0.3, with 27
• ksuha-dna/placebo_response_claude 1.0.4 and placebo_response_research 2.0.4, with 3 each

⚙️ **Rule-based, not curated row by row.** These produce report columns only: apoe_epsilon, blood_groups, fut2_secretor, hfe_compound_het, pharmgkb, and the just-dna-seq modules cancer, cardio and pathogenic.

🧬 **Heritability.** Lactose, bodybuilding and statin response give a heritability figure for every report section. 📄 Reports with the labels: [Lactose tolerance 2.0.1](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653027808) · [Bodybuilding 2.0.0](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653027973) · [Statin response 0.2.1](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653027756)
