📦 **Existing production modules** (main registry, 24), and what happens to each
📄 **Reports on Anton and Livia, all 24 (14 Dec; downloads and layout checked only):** [index](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/649853210)
⚠️ **Need source review, not just a new layout:** coronary 1.1.3, lipidmetabolism, longevitymap, thrombophilia, vo2max and superhuman: all 1,316 of their rows lack phenotype, effect size and unit (model-reviewer, 14 Dec). Each gets a plain finding first, a bar only where a paper supports a per-copy effect; all six are in the queue below. Also: drug response uses grouped sections; the rule-based modules show call status.
⚠️ **Report bug in 15 of them:** the Evidence cell says "Population not specified" over studies that name it (2,212 of 2,264 rows), and in 46 rows a study-design citation names another paper; treat those details as unreliable until just-dna-lite fixes the cell and the curator checks the citations.

🟡 **Being replaced by our curation:**
• just-dna-seq/coronary 1.1.3 → our coronary 2.4.0 (#1)
• antonkulaga/big_five_personality_snps 2.1.4 → our 3.2.x (#2)

⚪ **Queued for re-curation (real values, shared headlines):**
• just-dna-seq/lipidmetabolism 1.1.3 (#14) · just-dna-seq/thrombophilia 1.1.3 (#15) · just-dna-seq/vo2max 1.1.3 (#16)

⚪ **Not yet assessed** (to be checked against the shared standard and queued; order below is the default, tell the lead to change it):
• antonkulaga/risk_impulsivity_snps 2.0.4 (474 variants) · antonkulaga/cognitive_intelligence 2.0.4 (32) · antonkulaga/aggression_anger_snps 2.0.4 (28) · antonkulaga/bodybuilding 1.0.4 (13)
• just-dna-seq/longevitymap 1.2.3 (528, needs source review) · just-dna-seq/superhuman 2.4.3 (needs source review) · antonkulaga/smell 0.1.3
• winternewt/adhd_gwas_loci 1.0.3 (27) · eric-mods/lactose_tolerance 1.0.5 (2) · ksuha-dna/placebo_response_claude 1.0.4 / placebo_response_research 2.0.4 (3 each)

⚙️ **Rule-based, not curated row by row** (report columns only): apoe_epsilon, blood_groups, fut2_secretor, hfe_compound_het, pharmgkb, and just-dna-seq/cancer, cardio, pathogenic (ClinVar-scale)
