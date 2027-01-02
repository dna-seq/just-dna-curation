# Coronary Artery Disease: curation progress

The curator's order of work for this module, and why that order (REQUIREMENTS.md, "Order of curation").

## Next

- Ten leads of the anchor that the seed had left out are rows (2026-12-26, the curator's coronary_leads/rows.py). The seed had skipped every
  insertion, deletion and mirror-letter pair among them, 20 by the scout's list of 2026-12-14. Written: rs10857147, rs11316597, rs4345341,
  rs5887949, rs11410951, rs35219138, rs75082222 at tier B; rs41312891, rs12468870 and rs60315715 at tier A, the last on US veterans alone.
  rs5887949 and rs60315715 are the anchor's rs756142636 and rs768453105, older names. The seven insertions and deletions were held against
  GRCh38 by hand and by `check indels`. Their files are named by GRCh38 position (11-13274204-AT-A and so on), the rs number standing in the
  verdict's reason: dbSNP holds the change both ways under each number (held by the module seat, 2026-12-26).
- **Nine of the 20 are left out on purpose**: rs10131894, rs10176176, rs11585169, rs2492304, rs8000794, rs884811, rs2285219, rs7622417,
  rs8176893. Each is A/T or C/G with both versions near half in Europeans, so two of the same letter cannot be matched and the row would
  say nothing to about half of its readers. Take them only if the strand rule changes. The twentieth, rs2457480, is rs527052, held already.
- **rs527052 is corrected**: the anchor puts G at 10 %, sequenced genomes show it below 0.1 %, so A/A in a sequenced file does not tell which
  version a person carries; its headline now says so. All 264 spots that the anchor's tables list were compared with gnomAD or 1000 Genomes
  (coronary_leads/freq2.py): no other is off like this. rs6475608 differs by 0.10 (T 0.397 against 0.293) and is left as it is.
- Headlines as numbers (Anton 649789926, 2026-12-14; RM16): the 47 rows' phenotypes read `Coronary disease: k E (OR x/copy)`
  (`Coronary disease: not confirmed (OR x)` for the four unconfirmed legacy leads), E and x from the row's effect block,
  else one study of the row by role (anchor, replication, null, other; Aragam 2022, then CARDIoGRAMplusC4D 2015, then
  CARDIoGRAM 2011), never a proxy study (generator: the curator's coronary/headlines.py). rs17514846 and rs7692387,
  whose only OR is a proxy lead's, read `Coronary disease: k E (proxy rsN)`, E the row's higher-risk allele
  (model-reviewer 649790937). The 894 seed lines get theirs from the export's `seed_values` (lead 649790621). The
  risk-protection bar is just-dna-lite's (asked 649790127, 649790040).
- Scout queue read through for coronary (2026-12-13): the rs5742904 cohort papers (2026-11-30) and the last five
  (corpus/pmid-33981765, 29432934, 37770635, 40313769, 39673284); none moves a tier or adds a row. Kavousi 2023,
  de Vries 2025 and Jain 2024 name none of the three leads still at B in their main text.
- Six Table 17 leads re-tiered A to B (2026-12-01, the seed cited no further publication): rs11721038 (MECOM),
  rs12641981 (GNPDA2), rs62405422 (TFAP2B), rs3935875 (GPSM1), rs7903146 (TCF7L2), rs16968377 (PIP4K2B). Look for an
  independent genome-wide replication of each (same allele and direction, sample not inside the anchor's); one found
  moves that row back to A.
  Tcheandjieu 2022 (PMID 35915156, supplementary tables cached) replicates three (rs7903146, rs11721038 through
  rs16853198, rs12641981 through rs10938398): back at A, 2026-12-01. Still B: rs62405422 (TFAP2B), rs3935875 (GPSM1),
  rs16968377 (PIP4K2B), none of them among its loci.
  Search of 2026-12-13 (literature_search by rsid, Semantic Scholar rate-limited for two of the three): only the anchor
  for rs62405422 and rs3935875; for rs16968377 Jordà 2025 (corpus/pmid-41022758), an MTAG on the anchor's own
  statistics, so no replication. All three stay at B; look again when a CAD GWAS without UK Biobank or
  CARDIoGRAMplusC4D appears (FinnGen's own release, if its sample is outside the anchor's, is the one to check).
- From the module seat's run of 2.2.0 on the two genomes (644916106): the seed's 621 tier B lines still open
  "Single-study signal" and then say "well established statistically"; curated B rows now open "Genome-wide in one
  large study". Rewriting the seed lines means a row per lead (scripted, weights unchanged, as for the indels) or an export-level
  text substitution; the neutral lines also call two copies of the common version "the usual result" where most people
  carry the other version. Done 2026-12-01 through the lead's seed_text_fixes (0c786e2): 1,204 lines fixed. And
  legacy hand-set weights score the common genotype as risk beside leads that call the same people neutral (CDH13
  G/G -1.7 at tier C, rs501120 T/T -1.4, MIA3 C/C -1.2, ...): the requirements keep legacy weights, so that is a
  question for Anton: desk #122 (tier C weights to 0?) and #123 (re-centre legacy weights?), defaults keep them.
- Open with Anton on the desk, defaults applied: #118 (older consortium papers count as the second study; chat
  644898600) and #119 (a lead below r2 0.8 standing in for the anchor, keep A with the anchor leg inferred: rs1746048,
  rs501120, rs11206510, rs1122608; chat 644906545). A different answer re-tiers those rows.
- rs2943634 (kept at B): Klarin 2017 read 2026-12-13 (corpus/pmid-28714974): rs2972146 is genome-wide only with UK
  Biobank, inside the anchor; no independent replication, B stands. Quotes checked against the cached copy (2026-12-13).
- CARDIoGRAM 2011's Table 1 (corpus/pmid-21378990.md q5 to q11) also covered rs4977574 and
  rs1122608: both rows now cite it.
4. Legacy rows: all read (WTCCC 2007 Table 4 fetched through PubMed Central, 2026-12-01). Then the 2026 leads against their supplement tables. A first scripted pass (2026-12-01) of
   the 256 seed anchor-study lines not yet in a row: every Table 3 lead's effect allele, OR and P match Table 10 but
   for five indels and two leads absent from Table 10 (rs6919211, rs17080093: both read in Table 3, both match the
   seed); the 29 Table 17 lines match its Biobank Japan-inclusive P, and none of the 29 is genome-wide in the primary
   analysis alone, which their texts now say (two scoped seed_text_fixes, 2026-12-01); the two Table 17 lines first not found carry an asterisk in the table
   (rs5867305, rs75655731), and both are now rows (rs75655731's texts say it is genome-wide only with Biobank Japan,
   2026-12-01). The five indels (rs34229028,
   rs36002015, rs35510806, rs72447384, rs5820757, and rs62956461 in Table 17) carry the seed's shifted allele
   notation (C/CC where the anchor writes A/AC); a VCF never matches it (the module seat, 644911562), so all six are
   now rows in the anchor's and VCF's allele strings, weights unchanged (2026-12-01).

- Cross-check from DNA Complete (5d109b6): its coronary report rests on Koyama 2020 (Biobank Japan CAD GWAS),
  unreadable in Drive. Look at it as a possible East Asian extension once the seed's rows are read; its coronary
  calcification report (Kavousi 2023) shares 3 rsIDs with ours.

- From the module seat's review of 2.1.0's reports on the two open genomes (644585488), to take when coronary
  resumes, first among the legacy rows:
  - legacy rows beside their Tier A lead (r2 0.88 to 1.00): all eight read and kept with `locus_overlap:` (see
    Done). Weaker overlaps: all read (see Done); no pair returned for the other legacy rows near a lead;
  - legacy studies repeat one paper's description under every PMID (rs4977574, rs17465637, rs1122608, rs8055236);
  - typos in legacy text ("increases increases", "x1,3", "arthery", "ia NOT", "allelle");
  - tier labels: done 2026-12-01, every curated row's texts open with one (A and B as the seed words them; S "Well
    established, larger effect", the LPA row "moderate effect", C "Weak evidence", D "Not confirmed", each "(research
    grade)"); a row read later takes its tier's label;
  - Tier A neutral text ("the usual result", then "the other version" carried by 56-66 in 100) misreads: reword
    when the Tier A rows are read.

- From just-dna-lite's two readings (Codex, Claude) of the open genomes' reports, forwarded by the lead (644591010): 94 study rows quote a different PMID than their own (rs8055236's rows for 19956433 and
  20017983 carry "[PMID 17554300]"); the template contradiction "single-study signal" with "well established" in
  Tier B conclusions. Both are seed text; curated rows replace them.

## Done

- WTCCC legacy rows (2026-12-01), on its Table 4 now cached: rs383830 (APC) re-tiered C to D, weights 0, the seed's
  risk allele A contradicted by WTCCC and the Chinese study (both T); rs7250581 (VSTM2B) and rs17672135 (FMN2) kept at
  C. rs5867305 (SKP2), a seventh shifted indel found by the module seat, rewritten as C/CA, weights unchanged. Legacy
  rows: all read. CARDIoGRAM 2011's supplement, now cached, moved rs688034, rs17672135 and rs7250581 to D.
- rs181100621 (PKN2-AS1, legacy): kept at C with `ancestry_specific:EAS` (2026-12-01), on the Korean GWAS's Table S4
  (A, OR 2.2, P 9.6e-6, hypertension subgroup). Left for the PubMed Central fetch: rs17672135, rs383830, rs7250581
  (WTCCC 2007 Table 4) and rs688034.
- rs8055236 (CDH13, legacy): kept at C (2026-12-01), direction G risk as seeded; WTCCC 2007 Table 4 agrees but is
  only on PubMed Central's page, which `curate fetch` does not cache, so it is not quoted.
- rs964184 (ZPR1/APOA5, legacy): kept at A (2026-12-01); the variant is itself an anchor lead (C lower-risk, so G
  higher-risk, P 4.4e-17), with CARDIoGRAM 2011 Table 2 genome-wide (G, OR 1.13); legacy direction agrees, so no
  re-scoring.
- rs6922269 (MTHFD1L, legacy): re-tiered B to C (2026-12-01): not shown genome-wide in the anchor (its regional
  lead rs17080093 is largely separate, r2 at most 0.24); PAGE reports P 5.1e-10 without an allele, which no tier fits
  (raised with desk #119); a Lebanese study found the opposite direction; hand-set weights kept.
- rs4977574 (9p21): its further publication is now CARDIoGRAM 2011's own result for it (G, OR 1.29, P 1.4e-22),
  in place of the rs1333049 route (2026-12-01).
- rs1122608 (LDLR, legacy): kept at A (2026-12-01) on three consortium papers (CARDIoGRAM 2011, CARDIoGRAMplusC4D
  2013 and 2015); the anchor's own result for it is not in the tables read (its LDLR lead rs55997232 is at r2 0.20),
  so the anchor leg is inferred; no `locus_overlap`.
- rs17228212 (SMAD3, legacy): re-tiered C to D, weights 0 (seed -0.55, -1.1) (2026-12-01): the 2007 locus did not
  replicate in 11,550 cases (PMID 19164808) and showed P 0.009 in the 2015 meta-analysis; r2 0.11 with the SMAD3
  lead, so no `locus_overlap`.
- rs11206510 (PCSK9, legacy): kept at A beside the anchor lead rs34232196 (r2 0.55) with `locus_overlap:`
  (2026-12-01), on CARDIoGRAMplusC4D 2015's Supplementary Table 2 (T, OR 1.08, P 2.3e-8). A strand check of the ten
  unread legacy rows against Ensembl found every seed allele pair on the forward strand (rs501120 was the one
  exception, fixed).
- rs501120 (CXCL12, legacy): re-tiered C to A (2026-12-01), its genotypes relabelled from the seed's A/T to the
  forward-strand C/T (the seed's A is the forward T), weights kept by meaning; A rests on two proxies, the anchor's
  lead rs494207 (r2 0.71) and rs1746048 (r2 0.99, CARDIoGRAM 2011 genome-wide).
- rs1746048 (CXCL12, legacy): kept at A beside the anchor lead rs494207 with `locus_overlap:` (2026-12-01), on
  CARDIoGRAM 2011's Table 1 (C, OR 1.09, P 2.1e-10); r2 0.70, the frequencies pair its T with the lead's A.
- rs55730499 (LPA, legacy): kept at A beside the anchor lead rs10455872 with `locus_overlap:` (2026-12-01), on
  CARDIoGRAMplusC4D 2015's Supplementary Table 5 (T, OR 1.37, P 5.4e-39; the supplement now cached); not S, the per-copy
  ORs read are below 1.5.
- rs2943634 (2q36.3, IRS1 region, legacy): kept at B beside the anchor lead rs952227 with `locus_overlap:` (2026-12-01);
  no further genome-wide result read (PAGE P 6.7e-6, WTCCC/German nominal); two small nulls; stroke sentences dropped.
- rs3184504 (SH2B3, legacy): kept at A beside the anchor lead rs10774625 with `locus_overlap:` (2026-11-30), on
  CARDIoGRAMplusC4D 2013's Table 1 (T, OR 1.07, P 5.4e-11); CARDIoGRAM 2011 suggestive. The seed's rat-study
  mechanism sentence dropped.
- rs7692387 (GUCY1A1) and rs515135 (APOB): re-tiered B to A (2026-11-30). Both had been held at B on the reading
  that CARDIoGRAMplusC4D 2013's stages 1-2 lie inside the anchor; corrected to unknown, which counts under Decision 3
  (asked in human decisions, 644898600, default applied).
- rs17514846 (FURIN, legacy): re-tiered B to A beside the anchor lead rs7183988 with `locus_overlap:` (2026-11-30),
  on CARDIoGRAMplusC4D 2013 (A, P 4.5e-10 over stages 1-2, overlap with the anchor unknown); r2 0.89 and the
  frequencies pair its A with the lead's T. The anchor's main text cached and read for its samples (q26, q27).
- rs12413409 (CNNM2, legacy): kept at A beside the anchor lead rs77787671 with `locus_overlap:` (2026-11-30), on
  CARDIoGRAM 2011's Table 2 (G, OR 1.12, P 1.0e-9 combined). The seed's aspirin citation (PMID 31228190) is about
  GUCY1A3, not CNNM2.
- rs6725887 (WDR12, legacy): kept at A beside the anchor lead rs148812085 with `locus_overlap:` (2026-11-30), on
  CARDIoGRAM 2011's Table 1 (C, OR 1.14, P 1.1e-9); r2 1.00 and matching frequencies pair its C with the lead's T.
  The seed's mechanism and stroke sentences dropped; the small Iranian null listed with no effect allele (its labels do not match European frequencies).
- rs17465637 (MIA3, legacy): kept at A beside the anchor lead rs17163363 with `locus_overlap:` (2026-11-30), on
  CARDIoGRAM 2011's Table 1 (C, OR 1.14, P 1.4e-8). A first pass re-tiered it to B, having missed that table, whose
  main text is cached (corpus/pmid-21378990.md); the Codex review caught it. rs599839 now cites the same table.
- rs599839 (SORT1, legacy): kept at A beside the anchor lead rs12740374 with `locus_overlap:` (2026-11-30); the
  further genome-wide result is Linsel-Nitschke 2010's pooled meta-analysis (G 13 % lower odds, P 2.2e-9); the
  G-T pairing follows from r2 0.94 at matching minor frequencies; the seed's uncited OR 1.29 removed. All eight
  rows' and leads' 1000 Genomes frequencies are in db-ensembl-116 (q236 to q267).
- 9p21 legacy rows rs1333049 (C, Schunkert 2008 OR 1.24 meta) and rs4977574 (G, Xu 2018 Asian meta) kept at A beside
  the anchor lead rs2891168 with `locus_overlap:` (2026-11-30); their seed genotype figures, absent from the abstracts
  read, replaced.
- rs688034 (SEZ6L, legacy): kept at C; WTCCC unchecked (abstract only), Framingham null; texts say the evidence
  is weak (2026-11-30).
- rs7692387 (GUCY1A1, legacy): kept at B beside the anchor lead rs3796587 with `locus_overlap:` (r2 1.00 EUR, 0.99
  EAS; Decision 2), its aspirin advice removed (2026-11-30). A first pass had dropped it and ten other proxies; the
  Codex review caught that Decision 2 keeps them, and the drops were undone.
- rs11591147 (PCSK9 R46L, legacy): re-tiered A to B (second Codex review): the anchor's own signal (OR 0.778, P
  1.3e-28) is genome-wide significant, Benn 2010's Copenhagen studies (OR 0.70) are not; the uncited "two to three
  fold" removed. rs7692387 now cites the anchor's lead rs3796587 as proxy evidence for its B.
- rs5742904 again (2026-11-30): the scout's five later studies read. Shen 2010 (Amish, independent) replicates the
  effect on coronary calcium and is now a replication on the row; Benn 2016, Beheshti 2018 and Khera 2016 are
  paywalled (abstracts only), and they and Trinder 2020 pool R3527Q with other FH variants. S kept.
- rs5742904 (APOB R3527Q): kept at S; one study at abstract depth, replication asked of the scout.
- rs76353203 (APOC3 R19X): kept at S; the OR is pooled over four LoF variants, read at full text.
- rs186696265 (PLG / LPA region): kept at S from Aragam's Supplementary Tables 3, 10, 31; the workbook is cached,
  so the other Tier A leads read from the same file.
- rs3798220 (LPA I4399M, legacy): kept at S on three studies; the seed's aspirin sentence removed.
- rs515135 (APOB, legacy at D): direction was reversed; re-scored on the anchor (T protective, OR 0.944), tier B.
- 2026-12-25, the review of 2.4.10 (the curator's coronary_review/review_2_4_10.py): seven texts at rs4977574, rs3184504, rs17514846
  and rs1333049 no longer say that the neighbouring spot is compared with the most common combination; it is compared with the
  pair without the raising version. rs12413409 counts the less common A (0.89 per copy, oriented_from G), because G is on about
  91 % of chromosomes. rs1333049's texts give the headline's pooled 1.24 and name the seven new studies' 1.29 beside it.
  rs6922269 and rs8055236 say "weak" in the headline; six words is the limit, so "weak evidence" with the figure does not fit.

## For the README: how common is it (written 2026-12-26, for the module seat)

Every figure is quoted in its paper's note in `corpus/`. 
Nothing may multiply a percentage by an odds ratio (docs/ROADMAP.md, the item on this table).

| Report section | How common | Population | Source |
|---|---|---|---|
| Coronary artery disease | 49 in 100 men and 32 in 100 women, from age 40 on | Framingham, United States, people examined in the 1970s, an older generation; chest pain from the heart counts | PMID 10023892 |

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported. Only S also says that the effect is large. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| S | A strong effect that matters by itself, odds at least one and a half times higher or a third lower, and well confirmed. |
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. |
| B | Found in one very large study, at the strict standard such studies use, and not yet confirmed in a separate group of people. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. |
