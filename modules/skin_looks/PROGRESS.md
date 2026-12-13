# Skin and looks: curation progress

The curator's order of work for this module, and why that order.

## Next

- Eye colour (Simcoe 2021, PMID 33692100), 2026-12-14: the 50 autosomal Table 1 leads written, tier B (the
  curator's skin/eye.py; corpus/pmid-33692100.md). The scale is the paper's own Methods: self-rated 0 (blue) to 6
  (dark brown), positive beta browner (q1); headline `Browner eyes: k E (b points/copy)`. Desk
  https://github.com/longevity-genie/desk/issues/188 withdrawn: Anton uploaded the supplement (649792830), but per-SNP
  replication (table ST4) is a separate file not among it, so tier A waits for ST4. Open: tier S for the HERC2 spot
  (rs1129038, -2.605 per T) needs a source giving its predictive OR; the two X-chromosome leads (rs78542430,
  rs5957354) wait until the display for men's single copy is settled. Next for 0.2.0: tanning (Visconti 2018), its own
  section, then Liu 2015 skin colour in Europeans (scale and replication checked first), hair colour (Hysi 2018), MC1R.
- **Open, from the model-reviewer (2026-12-14, 649796400, 649796159), in this order:**
  1. Eye colour: Anton uploaded Tables S1-S9 (649796018; in $CURATION_CACHE/manual/ beside the PDF): tier from ST4,
     A where the VisiGen replication is P < 1.04e-3 (0.05/48) with the same sign, B otherwise; inconclusive and
     missing kept apart (rs141318671, rs348613 untested). Reconcile ST4's signs (48 concordant?) with the text's 47.
  2. Tanning: tier B until same-direction replication is read (Visconti Supplementary Table 9), not P alone;
     headline `Tanning response: k E (OR x/copy)`; the two inconsistent CIs (SLC45A2, TYR) out of reader claims.
  3. Shared variants: one row each, both studies, the secondary trait flagged `locus_overlap:`, displayed trait by
     the smaller discovery P (compared by exponent, no float underflow): eye colour for rs1126809 and rs16891982,
     tanning for rs12203592; the other trait never counts as replication.
- Tanning (Visconti 2018, PMID 29739929), 2026-12-14: 17 of Table 1's 20 replicated loci written, tier A (five
  independent European cohorts, 55,382 people; the curator's skin/tan.py; corpus/pmid-29739929.md). Headline `Poor
  tanning: k E (OR x/copy)`, OR for a low tan response. The other allele from the GRCh38 record (1000 Genomes EUR where
  multi-allelic). Held: rs1126809 (TYR), rs16891982 (SLC45A2), rs12203592 (IRF4) are eye colour rows too; which trait
  such a row displays is asked of the model-reviewer (one row per variant, REQUIREMENTS; the plan review's "displayed
  trait follows the release question").
- East Asian skin colour (Kim B 2024, PMID 38849341): the 15 lightness (L*) leads, tier B, built as 0.1.0; a research
  preview, labelled by population (lead 649792531). Redness (a*) and yellowness (b*) leads not taken.
- Plan review. First scope: eye colour and pigmentation, the population named; acne only after its correction is checked; melanoma apart from the curiosity summary, direct melanoma evidence only; wound microbiome out.
- All four (model-reviewer's plan review, 649633018, 2026-12-13, accepted): the displayed trait follows the release question, never the smaller P across traits, and no tier passes between traits; D only on convincing contrary evidence, inconclusive findings recorded apart; first release: direct genome-wide leads only, C and MTAG-only findings in a research queue; A upgrades wait while independence is unknown. These amend REQUIREMENTS.md's rules where they differ; to fold into the draft at its first row.
## Done
