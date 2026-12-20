📦 **Existing production modules** (main registry, 24), and what happens to each
📄 **Reports on Anton and Livia, all 24 (14 Dec; downloads and layout checked only):** [index](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/649853210)
⚠️ **Need source review, not just a new layout:** coronary 1.1.3, lipidmetabolism, vo2max and superhuman (longevitymap and thrombophilia since replaced): their rows lack phenotype, effect size and unit (model-reviewer, 14 Dec). Each gets a plain finding first, a bar only where a paper supports a per-copy effect; all six are in the queue below. Also: drug response uses grouped sections; the rule-based modules show call status.
⚠️ **Report bug in 15 of them:** the Evidence cell says "Population not specified" over studies that name it (2,212 of 2,264 rows), and in 46 rows a study-design citation names another paper; treat those details as unreliable until just-dna-lite fixes the cell and the curator checks the citations.

✅ **Replaced in production (19 Dec):** just-dna-seq/lipidmetabolism 1.1.3 → 3.0.3 (📄 [reports](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651967745)) · just-dna-seq/coronary 1.1.3 → 2.4.1 (📄 [reports](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651945745)) · eric-mods/lactose_tolerance 1.0.5 → just-dna-seq/lactose_tolerance 2.0.1 (📄 [reports](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651945811); headlines give the study's share tested intolerant)
✅ **Replaced in production (16 Dec):** antonkulaga/big_five_personality_snps 2.1.4 → just-dna-seq 3.2.6 (the old one is withdrawn once you run the command in 650560870 with your key) · just-dna-seq/thrombophilia 1.1.3 → 3.0.1 · new: just-dna-seq sleep_rhythm_quirks 1.0.7, skin_looks 0.4.0 · just-dna-seq/longevitymap 1.2.3 → 3.0.1, re-curated (📄 [reports on Anton and Livia](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/650741836), model-reviewer checked 14 Dec; the evidence-tier legend still open)

🟡 **Being replaced by our curation:**
• just-dna-seq/vo2max 1.1.3 → our 3.0.0: on the test registry, with the model-reviewer (#16)

⚪ **Queued for re-curation (real values, shared headlines):**
• antonkulaga/bodybuilding 1.0.4 → our 2.0.0 (muscle and strength, 244 variants): in production 18 Dec, [both HTMLs](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651852955)
✅ **Muscle and strength 2.0.1 in production** (just-dna-seq/bodybuilding, 20 Dec, replacing 2.0.0; 📄 [reviewed HTMLs](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653042432))

🟡 **From the test registry, by actionability** (36 test modules not in production, model-reviewer's inventory [651895022](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651895022)):
• Statin response 0.1.3 + the SLCO1B1 panel → our statin_response 0.2.1 (#24): ✅ in production 19 Dec as the new just-dna-seq/statin_response (dc1bce65), the build reviewed on both genomes and three test cases (📄 [both HTMLs](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651970619)); three separate groups (muscle symptoms, rosuvastatin levels, LDL response); next: CYP2C9 and combined advice, deferred
• Twelve single-gene drug-response panels (test-sheep/test_clawbio_pgx_*: CYP2C19, CYP2D6, CYP2C9, VKORC1, DPYD, TPMT, NUDT15, UGT1A1 and others) → our drug_response (#25): 🟡 **0.1.0 on the test registry** (20 Dec, ff649a9c): clopidogrel and CYP2C19 only, all 15 two-copy results curated, 45 lines over three treatment settings; nothing overlaps production pharmgkb 1.0.3, which has no CYP2C19 row. [On the test registry](https://module-polygon.just-dna.life/ui/#/m/test-just-dna-curation/drug_response). Held short of production until the report is shown to say "unknown" where a gene site could not be read (https://github.com/dna-seq/just-dna-lite/issues/48); reports on both genomes next

⚪ **Not yet assessed** (to be checked against the shared standard and queued; order below is the default, tell the lead to change it):
• antonkulaga/risk_impulsivity_snps 2.0.4 (474 variants) · antonkulaga/cognitive_intelligence 2.0.4 (32) · antonkulaga/aggression_anger_snps 2.0.4 (28)
• just-dna-seq/superhuman 2.4.3 (needs source review) · antonkulaga/smell 0.1.3
• winternewt/adhd_gwas_loci 1.0.3 (27) · ksuha-dna/placebo_response_claude 1.0.4 / placebo_response_research 2.0.4 (3 each)

⚙️ **Rule-based, not curated row by row** (report columns only): apoe_epsilon, blood_groups, fut2_secretor, hfe_compound_het, pharmgkb, and just-dna-seq/cancer, cardio, pathogenic (ClinVar-scale)
🧬 **heritability (20 Dec):** lactose, bodybuilding and statin response give heritability for every report section; 📄 reports with the labels: [Lactose tolerance 2.0.1](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653027808) · [Bodybuilding 2.0.0](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653027973) · [Statin response 0.2.1](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653027756)
