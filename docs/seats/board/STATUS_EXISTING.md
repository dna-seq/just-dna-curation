📦 **Existing production modules** (main registry, 24), and what happens to each
📄 **Reports on Anton and Livia, all 24 (14 Dec; downloads and layout checked only):** [index](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/649853210)
⚠️ **Need source review, not just a new layout:** coronary 1.1.3, lipidmetabolism, vo2max and superhuman (longevitymap and thrombophilia since replaced): their rows lack phenotype, effect size and unit (model-reviewer, 14 Dec). Each gets a plain finding first, a bar only where a paper supports a per-copy effect; all six are in the queue below. Also: drug response uses grouped sections; the rule-based modules show call status.
⚠️ **Report bug in 15 of them:** the Evidence cell says "Population not specified" over studies that name it (2,212 of 2,264 rows), and in 46 rows a study-design citation names another paper; treat those details as unreliable until just-dna-lite fixes the cell and the curator checks the citations.

✅ **Replaced in production (19 Dec):** just-dna-seq/coronary 1.1.3 → 2.4.1 (📄 [reports](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651945745)) · eric-mods/lactose_tolerance 1.0.5 → just-dna-seq/lactose_tolerance 2.0.1 (📄 [reports](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651945811); headlines give the study's share tested intolerant)
✅ **Replaced in production (16 Dec):** antonkulaga/big_five_personality_snps 2.1.4 → just-dna-seq 3.2.6 (the old one is withdrawn once you run the command in 650560870 with your key) · just-dna-seq/thrombophilia 1.1.3 → 3.0.1 · new: just-dna-seq sleep_rhythm_quirks 1.0.7, skin_looks 0.4.0 · just-dna-seq/longevitymap 1.2.3 → 3.0.1, re-curated (📄 [reports on Anton and Livia](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/650741836), model-reviewer checked 14 Dec; the evidence-tier legend still open)

🟡 **Being replaced by our curation:**
• just-dna-seq/vo2max 1.1.3 → our 3.0.0: on the test registry, with the model-reviewer (#16)

⚪ **Queued for re-curation (real values, shared headlines):**
• antonkulaga/bodybuilding 1.0.4 → our 2.0.0 (muscle and strength, 244 variants): in production 18 Dec, [both HTMLs](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651852955) · just-dna-seq/lipidmetabolism 1.1.3 (#14, next)

🟡 **From the test registry, by actionability** (36 test modules not in production, model-reviewer's inventory [651895022](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/651895022)):
• Statin response 0.1.3 + the SLCO1B1 panel → one curated module (#24): rows re-curated 19 Dec in three separate groups (muscle symptoms, rosuvastatin levels, LDL response), guideline evidence apart from research; one site's T/T no longer clears the gene; 🔴 0.2.0 held by the model-reviewer (19 Dec): the summary can present an inferred result as read directly, and combined results tell the reader what to prescribe; 0.2.1 on test: its drug wording passed all five runs (19 Dec); held for one just-dna-lite fix, a fully inferred panel must not read as read directly

⚪ **Not yet assessed** (to be checked against the shared standard and queued; order below is the default, tell the lead to change it):
• antonkulaga/risk_impulsivity_snps 2.0.4 (474 variants) · antonkulaga/cognitive_intelligence 2.0.4 (32) · antonkulaga/aggression_anger_snps 2.0.4 (28)
• just-dna-seq/superhuman 2.4.3 (needs source review) · antonkulaga/smell 0.1.3
• winternewt/adhd_gwas_loci 1.0.3 (27) · ksuha-dna/placebo_response_claude 1.0.4 / placebo_response_research 2.0.4 (3 each)

⚙️ **Rule-based, not curated row by row** (report columns only): apoe_epsilon, blood_groups, fut2_secretor, hfe_compound_het, pharmgkb, and just-dna-seq/cancer, cardio, pathogenic (ClinVar-scale)
