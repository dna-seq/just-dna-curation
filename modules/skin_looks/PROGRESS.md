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
- Next: hair colour, Hysi 2018 (PMID 29662168; full text cached 2026-12-14). Plan with the model-reviewer
  (649821989): one row per Supplementary Table 2 lead, meta-analysis beta per copy on the coded blond-to-black scale
  (red's place not stated), headline `Darker hair` / `Lighter hair`; tier A where the VisiGen replication (27,865,
  independent) passes P < 0.05/123 with the same sign, else B; overlaps secondary. Before rows: fetch Table S2
  (Europe PMC timed out 2026-12-14) and read the publisher correction (PMID 31150021). Then Morgan 2018 for MC1R red
  hair; the two X-chromosome eye leads wait on how a man's single copy is shown.
- Headlines say the direction in all skin traits (Anton 649813209): `Eyes bluer` / `Eyes browner`, `Tans worse` /
  `Tans better`, `Skin lighter` / `Skin darker`, `Lower photo saturation` (Liu); accepted by the reviewer (649821318).
- Skin colour in Europeans, Liu 2015 (PMID 25963972), 2026-12-14, option (a) (model-reviewer 649804986; the
  curator's skin/liu.py, run after eye.py and tan.py): MC1R rs4268748 the one new row, tier B (all three cohorts were
  discovery; NCDS gives P only), effect the Rotterdam photo saturation per copy (Table S2), lower = lighter, read from
  the paper's "lighter color-associated T allele" of IRF4 (it does not define the scale). SLC45A2 rs16891982, IRF4
  rs12203592, HERC2 rs12913832, ASIP rs6059655 keep their trait and carry Liu as secondary evidence
  (`locus_overlap:skin_colour`). Cohort sizes cited from Table S2 (3,456; 2,868), the differing counts in the note.
  Next: the two X-chromosome eye leads, hair colour (Hysi 2018), MC1R red hair.
- Done 2026-12-14 (the model-reviewer's three asks, 649796400, 649796159):
  1. Eye colour tiers from ST4 (Tables S1-S9, Anton's upload 649796018; corpus/pmid-33692100.md second reading): 27 at
     A (VisiGen P < 1.04e-3, the paper's corrected threshold, same sign), 21 inconclusive at B, 2 untested at B
     (rs141318671, rs348613), each text saying which. ST4's signs agree for all 48 tested leads where the text says 47;
     recorded in the note, unexplained by the paper.
  2. Tanning at B: Table 1 gives the replication P only; the Supplementary Information, Supplementary Data 2 and 3
     (fetched 2026-12-14) give no per-cohort direction, so tier A waits. Headline `Tanning response: k E (OR x/copy)`;
     the two Table 1 intervals that do not contain their OR (SLC45A2, TYR) are left out of every field.
  3. Shared variants: rs1126809 and rs16891982 shown as eye colour with the tanning study and `locus_overlap:tanning`;
     rs12203592 shown as tanning with the eye colour studies and `locus_overlap:eye_colour`; the other trait never
     counts as replication. Run eye.py, then tan.py.
- Tanning (Visconti 2018, PMID 29739929), 2026-12-14: Table 1's 20 replicated loci written (17 first, at A, now all at B, above; five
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
