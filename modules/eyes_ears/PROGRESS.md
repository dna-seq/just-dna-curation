# Eyes and ears: curation progress

The curator's order of work for this module, and why that order.

## Next

- **Three corneal spots had the wrong second letter, fixed 2026-12-26** (curator-scripts/letters/). Simcoe 2020's Tables 1 and 2 print one letter
  only; at rs249768, rs116998555 and rs544072714 the row said A where the changed letter is T (Tables 5 and 6). At rs249768 T is on 21 % of
  chromosomes, so everyone carrying it got no match. rs544072714 is dropped: the study counts 8 %, gnomAD 0.14 %, nobody re-tested it. All 355
  rows on this study were held against Tables 5 and 6. One more differs, rs7886690 (C there): the row's A fits the study's frequency and stays.
- **The page review of 0.3.3 (cohort page bf60020), the curator's points, done 2026-12-25** by
  `curator-scripts/eyes_review/review_0_3_3.py`. No result, tier, letter or figure changed; 470 rows changed in their
  words. 113 analysis cells lost their method names (the joint analysis of 16 corneal thickness spots, the mixed model
  of 27 otosclerosis spots, "fixed-effect meta-analysis" on the other 70 thickness spots). The air-puff re-test reads
  "repeated in two other groups of people" in 415 cells, as the cell beside it always said. Each of the 1,065 air-puff
  texts now ties its headline's word to the measure's name ("corneal hysteresis, called cushioning above") and spells
  the unit once as "millimetres of mercury (mmHg)". The two glaucoma rows whose paper prints a figure on no stated
  scale carry the unit "on a scale the paper does not explain, for the effect allele". The Fuchs heritability note says
  "very uncertain" in words and no longer prints a standard error.
  **Left as it is:** no air-puff text gives the study's number of participants, which the review noted without asking
  for it; the rows hold no sample size for those two analyses, so it needs the paper read again.

- **The mixed-unit hold on 0.3.0, and the rule if it has to be worked around** (2026-12-20). The compiler takes
  a site's weights unit from its studies and writes null when they disagree
  (https://github.com/dna-seq/just-dna-compiler/issues/58; 0.12.0 behaves the same, so upgrading does not fix it).
  Standardising one unit string per measure, with the model wording moved to `statistical_test`, took the
  affected sites from 375 to **94**: 81 carrying two units and 13 carrying three (the model-reviewer's count
  against the artifact, 653331782), all of them spots that genuinely hold two endpoints.

  The preferred answer is a supported path that selects the row's own `effect.effect_unit`, which every one of
  those rows carries unambiguously. **If that is unavailable, the fallback is to defer each secondary effect
  together with its studies — never to keep the number and drop the citation.** An uncited effect in a reader's
  text is worse than no effect: it reads as a finding and cannot be checked. My earlier offer to carry the second
  measurement as prose without its cite was wrong on exactly that, and the model-reviewer refused it.

  **Settled 2026-12-20.** The 68 keep both measures, labelled, because both candidate units are millimetres of
  mercury and the conclusion names which measure. **25 sites defer their corneal findings — 76 analyses, with
  the 34 `locus_overlap:` flags on 23 of them — and their prior findings are unchanged.** The 26th mixed site
  outside the air-puff section is `rs12912010`, which already carried keratoconus odds beside corneal thickness
  in production: it keeps its evidence and is untouched (the model-reviewer's counts against the rows,
  653333275 and 653333712). Option 3, a corneal row of their
  own, was ruled out on evidence rather than taste: the compiler's `supporting()` unions every study at a site
  by rs number or coordinate with no trait or section filter, so both rows would inherit the same mixed studies
  and the same null unit (the model-reviewer, 653333047). A duplicate row would have cost the reader a repeated
  spot and bought nothing.

  **What that costs, written down because it is a real loss:** 25 spots lose a measurement this release could
  otherwise have carried, and none of them has a corneal row elsewhere, so the number is gone from the module
  rather than moved. The evidence stays — the corpus note holds both table lines for every one of them — and it
  returns whenever the artifact can hold two units at one site. The README's coverage counts drop to match.


- Plan review. First scope: glaucoma and an explained cornea section, overlapping cohorts counted once; Fuchs: verify the TCF4 marker itself, never infer repeat status; biomechanics list and ear traits deferred.
- All four (model-reviewer's plan review, 649633018, 2026-12-13, accepted): the displayed trait follows the release question, never the smaller P across traits, and no tier passes between traits; D only on convincing contrary evidence, inconclusive findings recorded apart; first release: direct genome-wide leads only, C and MTAG-only findings in a research queue; A upgrades wait while independence is unknown. Folded into REQUIREMENTS.md 2026-12-16.
- **Tinnitus: no section.** Bhatt 2022 (PMID 36581688) read 2026-12-20: its tinnitus scan has exactly one
  genome-wide significant spot, rs71595470 near GPM6A at P 2.5e-8, in UK Biobank alone with no replication; the
  other nineteen loci are suggestive (P < 1e-6) and belong in the research queue by our own tiers. Its second trait,
  tinnitus-related distress, reached genome-wide significance nowhere. One tier-B row from a single cohort is not a
  section, so tinnitus is recorded here and not released. Revisit when a larger tinnitus GWAS appears.
- Next: the held items below, once the module's ear traits have shipped.
- Research queue, glaucoma, Lo Faro 2024: CCDC13 rs6442057, ZFP91-CNTF rs12361770 and MYO1B rs77136907 fell below genome-wide significance once IGGC and GGLAD were added (P 6.2e-8, 1.7e-6, 2.8e-6); F5 rs1469837390 dropped once FinnGen was left out. Its sex-specific loci (Table S4, S5) are low-frequency and unreplicated.
- Held: corneal thickness' four insertions or deletions printed without an rs number in Supplementary Data 4 (GRCh37): each sits in a repeat run with several recorded lengths (Ensembl GRCh37 overlap, 2026-12-19), so no rs number and letters can be pinned: FNDC3B 3:171992317 (TCTCT run), RABGEF1 7:66262284 (poly-T, rs34557764 has five lengths), FOXO1 13:41112152 (ATA repeat), ETS2 21:40195541 (G/GT printed, poly-T rs11422952 with six lengths). Same reason as glaucoma's rs59101260.
- Research queue, corneal thickness' conditional signals (Supplementary Data 5): six whose random-effects P is not under 5e-8, results differing between ancestry groups (COL5A1 rs3124932, TTC41P rs117789382 and rs117995094, CERS3 rs58671886, ZNF469 rs28687756, COL6A2 rs386819406); two deletions whose letters differ from Ensembl's (rs398052472: TG/T printed, TT/T in Ensembl; rs201319128: TA/T printed, A/- in Ensembl, no European frequency).
- Held: glaucoma's four X-chromosome loci (rs12846405, rs66819623, rs17146835, rs12013156), until a man's single copy can be shown (men were coded 0 or 2).
- Held: two glaucoma indels, rs200621439 (study frequency 0.32, Ensembl 0.125: maybe another variant) and rs59101260 (a run of 18 A with 17 recorded lengths, often misread).
- **Added 2026-12-27: keratoconus region 33 is a row, `rs76747345`, tier B** (asked again by the scout, 655566371).
  Table 1's band 20q13.31 is read as the slip: the chromosome, position, rs number, effect and error are this
  variant's, the main text and Supplementary Data 2 place it at chr21q2, and its three results pooled give the printed effect. Written
  for the less common G (1.72 times the odds per copy, about 1.5 % of European chromosomes). Not confirmed by the
  South Asian group, and the European replication was too small to tell; the African group has no result. What
  Supplementary Data 4's 20:55336460 is stays unexplained and is said in the row's reason. The hold as it stood:
  Held: keratoconus region 33: Table 1 prints the band 20q13.31 beside a chromosome 21 variant (rs76747345, its
  position, effect and error), Supplementary Data 4 gives 20:55336460 (GRCh37). **Read again 2026-12-27: the band
  is the odd cell of Table 1, not the rs number** (the printed effect fits rs76747345's own two results pooled;
  corpus/pmid-33649486.md, the correction). Which place the authors meant is still theirs to say, and the chromosome
  21 variant did not replicate, so no row either way. **Tried 2026-12-20 and
  it does not resolve**, so the hold is not for want of looking: Ensembl's assembly mapping puts GRCh37
  20:55336460 at GRCh38 20:56761404, where nothing is recorded, and the eleven variants within ten bases
  either way are intronic and either novel-numbered or repeat-length records, none a plausible
  genome-wide lead with a frequency. The printed position names the region's lead no better than the
  printed rs number does; the next attempt needs the study's summary statistics or its authors, not
  another lift.
- Heritability of keratoconus: none found (the scout, ec05d339); the description says it is not known.

## Done

- 2026-12-20, 380 rows (the curator's cb/cb_rows.py): corneal biomechanics, Simcoe 2020 (corpus/pmid-32716492.md,
  the reading appended at q2; q1 stays the 2026-12-16 heritability sentence), in their own group, "How the cornea
  responds to an air puff". Anton approved the section (desk 230) and sent the supplement that no automatic route
  could fetch; its 914 table lines are quoted in the note and every row cites its own.

  **380 rows for 461 associations**, because 81 spots lead both measures: one row per site, carrying both
  measurements, each with its own replication label. 17 of those 81 replicate differently for the two measures, so
  a single label on the row would have been wrong for one of its numbers.

  Replication is EPIC-Norfolk and TwinsUK pooled, independent of UK Biobank: 84 of 200 hysteresis spots and 106 of
  253 resistance-factor spots reach P < 0.05 with the same direction (tier A by the module's rule), of which 17 and
  26 survive the study's own correction, which each row says. Eight associations over seven sites were never
  tested there and are tier B saying so, since an untested spot is not a failed one.

  Effects are millimetres of mercury per copy, the same unit as an eye pressure reading. No blanket "a hundredth
  of a unit": the median absolute effect is 0.06056 and 0.07101, the largest 1.042 and 1.142, and each row prints
  its own. The section's opening text is `drafts/corneal_biomechanics.md`, cleared by the model-reviewer.

  Heritability 0.77 for hysteresis (Carbonaro 2008, twins); none found for resistance factor, which the section
  says. Nothing from the publisher's supplement is committed.

- 2026-12-20, 6 rows (the curator's ear/vrows.py): vertigo, Skuladottir 2021 (corpus/pmid-34620984.md, the reading
  appended at q2; q1 stays the 2026-12-16 heritability sentence), the six lead variants of Supplementary Data 1,
  tier B in their own group, "Vertigo: the spinning feeling that comes from the balance organs". 48,072 cases and
  894,541 controls over Iceland, the UK, the US and Finland, fixed-effect meta, GRCh38; odds ratio per copy.
  Supplementary Data 1 is cached as pmid-34620984.supp-moesm4.txt and each row quotes its own line.

  **The study's threshold is weighted by predicted functional impact, not a flat 5e-8**, so rs10152563 (P 1.02e-8)
  and rs7541515 (3.16e-8) pass a flat threshold but not the study's own. They are quoted in the note and go to the
  research queue: the study that found them does not count them, and neither do we.

  Two of the six show significant between-dataset heterogeneity (rs428549, rs10862089); both rows say the four
  groups did not agree closely on the size, and that the association holds when that is allowed for, since all six
  stay significant under a random-effects model. rs612969 runs the other way in Finland alone and its row says so.
  rs2272744 is a C/G pair at 0.42 and carries strand_unconfirmed.

  Heritability 0.12–0.23, the Icelandic and UK estimates. All six pass `curate check rows` and `curate check
  alleles`.

- **Tinnitus: no section** (decided 2026-12-20, see above).

- 2026-12-20, 27 rows (the curator's ear/oto.py): otosclerosis, Ramo 2023 (corpus/pmid-36653343.md), all 27
  genome-wide significant leads of Table 2, tier B in their own group, "Otosclerosis: a stiffened ear bone that dulls
  hearing". The first ear trait in the module. 3,504 cases and 861,198 controls in a fixed-effect meta-analysis of
  FinnGen, the Estonian Biobank and UK Biobank; odds ratio per copy, as stated; positions GRCh38, the other two
  cohorts lifted from GRCh37 by the authors. Every row is B for one reason: the three cohorts are the discovery and
  there is no separate replication sample. The RELN locus had been reported in an earlier otosclerosis GWAS, but by a
  different lead variant (rs3914132), so rs39375 is not replicated either, and its row says so.

  **No row for rs753138805**, the MEPE frameshift Table 2 prints in italic: the legend says it was seen only in
  FinnGen and was not part of the meta-analysis at all. It is quoted in the note so the exclusion can be checked.

  Two leads the paper itself marks as resting on the Finnish cohort carry that in the reader's own words:
  rs181831514 near MEPE (frequency 0.24 %, odds ratio 12.3, very rare outside Finland) and rs13192457 at SUPT3H (not
  nominally significant in UK Biobank, absent from the Estonian cohort). Both are kept rather than dropped, with the
  weakness stated where the reader meets it, not only in the row's reason.

  Heritability: 0.15–0.27, the span across the three methods the paper used (LDSC, LDAK-THIN, BLD-LDAK). Half of
  patients have a positive family history, which is not a heritability figure and is not reported as one.

  All 27 pass `curate check rows` and `curate check alleles` against their GRCh38 records and European frequencies.

- 2026-12-19, 2 rows (eyes/lofaro.py): glaucoma, Lo Faro 2024 (corpus/pmid-38382466.md), the two GBMI novel loci that stayed genome-wide significant with IGGC and GGLAD added: LINC01280/RPL37A rs12476634 (African and Hispanic American ancestry) and INTU rs1355927, tier B in their own group. GBMI shares UK Biobank and Biobank Japan with Gharahkhani 2021, so neither replicates the other. The Beta's scale is not stated: no odds ratio, no per copy.

- 2026-12-19, 16 rows (the curator's eyes/cojo.py, after cct.py): corneal thickness' further independent signals from Choquet 2020's conditional and joint analysis (Supplementary Data 5), all tier B in their own group, "Corneal thickness, second signals near known spots"; each beta is given the region's other signals; WNT10A rs121908120 (−12.83 µm per A) among them.

- 2026-12-16, 237 rows (the curator's eyes/first.py, cct.py and kc.py, run in that order), all waiting for the model-reviewer:
  - Fuchs dystrophy, Gorman 2024 (corpus/pmid-38582945.md), 12 loci: 1 S (TCF4 rs11659764, OR 7.15, genome-wide
    significant in four separate samples), 6 A (genome-wide significant in the Million Veteran Program alone, replicated in
    Afshari 2017), 5 B (only with both combined). No per-copy model stated but for TCF4, so `(×1.61)`, never per copy.
  - Open-angle glaucoma, Gharahkhani 2021 (corpus/pmid-33627673.md), 121 autosomal loci: 1 S (MYOC rs74315329, OR 5.47),
    113 A (replicated in 23andMe), 7 B (five not replicated there, two not available). Per copy, as stated.
  - Central corneal thickness, Choquet 2020 (corpus/pmid-32528159.md), 70 loci: 36 A (genome-wide significant in GERA or
    IGGC alone and seen in the other), 34 B. Micrometres per copy; the effect allele is proved from the supplement's A1
    column, since the table does not name it.
  - Keratoconus, Hardcastle 2021 (corpus/pmid-33649486.md), 35 of 36 regions: 34 rows (6 A, 28 B) and SMAD3's rs12912010,
    which keeps its corneal thickness row and gains the study. Odds ratios computed as exp of the printed log odds.
    Many are B because the replication tested a neighbouring variant, not the final lead.
- 2026-12-26, the review of 0.3.4 (the curator's holds1226/eyes.py): the air-puff re-test said as it pointed, 187 same and 26 opposite
  (pmid-32716492 now quotes the group's size and the overall agreement); the neighbouring spots of seven keratoconus regions, from
  Supplementary Data 2; vertigo's and glaucoma's case definitions.
- 2026-12-26, the hold of 0.3.6: two section titles named in plain words, "Corneal thickness after accounting for a nearby DNA change" and
  "Open-angle glaucoma in studies across several continents".

## For the README: how common is it (written 2026-12-26, for the module seat)

Every figure is quoted in its paper's note in `corpus/`. A measurement is something everyone has. No row for: Corneal thickness; Corneal thickness after accounting for a nearby DNA change; How the cornea responds to an air puff.
Nothing may multiply a percentage by an odds ratio (docs/ROADMAP.md, the item on this table).

| Report section | How common | Population | Source |
|---|---|---|---|
| Fuchs corneal dystrophy | about 7 in 100 over 30 show signs on examination; 1 in 100 over 65 have the diagnosis | four studies worldwide; health records in the United States | PMID 35462618, PMID 37906001 |
| Glaucoma (open-angle) | after age 70: 6 in 100 white, 16 in 100 black and 3 in 100 Asian people | 46 studies worldwide | PMID 17003413 |
| Open-angle glaucoma in studies across several continents | after age 70: 6 in 100 white, 16 in 100 black and 3 in 100 Asian people | 46 studies worldwide | PMID 17003413 |
| Keratoconus | about 5 in 1,000 at ages 20 to 29, the age with the most | worldwide; very uncertain, from 1 to 28 in 1,000 | PMID 40833011 |
| Otosclerosis: a stiffened ear bone that dulls hearing | at least 10 in 1,000 women and 5 in 1,000 men at ages 50 to 59 | South Australia, 1984, counting only people who were operated on | PMID 6333941 |
| Vertigo: the spinning feeling that comes from the balance organs | about 7 in 100 have had it | adults in Germany, by interview | PMID 16186531 |

## For the README: heritability figures that replace "not yet found" (written 2026-12-26, for the module seat)

The entries are in `vocab.yaml`; the README table follows at the next build, and `check rows` fails on these lines until it does.
Each figure is quoted in its paper's note in `corpus/`.

| Report section | Genes overall | Who was studied | Source |
|---|---|---|---|
| Fuchs corneal dystrophy | 30 % for severe disease, 37 to 39 % for how far it has gone | 322 families picked for having it | PMID 22045388 |

Keratoconus stays "not yet found"; its reason no longer says that nothing has been published, and names the 18 pairs of twins (PMID 22682160).

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported. Only S also says that the effect is large. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| S | A strong effect that matters by itself, at least double the odds, and confirmed in two or more separate groups of people. |
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. |
| B | Found in one very large study at the strict standard such studies use; a check in a separate group of people was not made, or did not confirm it. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. No result in this module has this letter yet. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. No result in this module has this letter yet. |
