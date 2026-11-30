# Coronary Artery Disease: curation progress

The curator's order of work for this module, and why that order (REQUIREMENTS.md, "Order of curation").

## Next

4. The other 26 legacy rows, then the Tier A leads against their supplement tables.

- Cross-check from DNA Complete (5d109b6): its coronary report rests on Koyama 2020 (Biobank Japan CAD GWAS),
  unreadable in Drive. Look at it as a possible East Asian extension once the seed's rows are read; its coronary
  calcification report (Kavousi 2023) shares 3 rsIDs with ours.

- From the module seat's review of 2.1.0's reports on the two open genomes (644585488), to take when coronary
  resumes, first among the legacy rows:
  - rs11591147 (PCSK9 R46L): "two to three fold reduced risk", uncited and overstated;
  - legacy risk rows beside their Tier A lead: the clear proxies are dropped (below). Left to read, with
    `locus_overlap:` where they stay: CXCL12 rs1746048 and rs501120 (r2 0.70 and 0.71 with rs494207 in EUR), PCSK9
    rs11206510 (0.55 with rs34232196), SMAD3 rs17228212 (0.11 with rs56062135), LDLR rs1122608 (0.20 with
    rs55997232); no pair returned for the other legacy rows near a lead;
  - rs688034 C/T names "the risk allele" and OR 1.11 (0.98-1.25) without saying it is not significant;
  - legacy studies repeat one paper's description under every PMID (rs4977574, rs17465637, rs1122608, rs8055236);
  - typos in legacy text ("increases increases", "x1,3", "arthery", "ia NOT", "allelle");
  - curated rows rs186696265 and rs515135 do not open with the tier label as the 2026 rows do: add it, and to the
    other curated rows, so all rows read alike;
  - Tier A neutral text ("the usual result", then "the other version" carried by 56-66 in 100) misreads: reword
    when the Tier A rows are read.

- From just-dna-lite's two readings (Codex, Claude) of the open genomes' reports, forwarded by the lead (644591010): 94 study rows quote a different PMID than their own (rs8055236's rows for 19956433 and
  20017983 carry "[PMID 17554300]"); the template contradiction "single-study signal" with "well established" in
  Tier B conclusions. Both are seed text; curated rows replace them.

## Done

- Ten legacy rows dropped as LD proxies (EUR r2 0.88 to 1.00) of an anchor lead the module scores (2026-11-30):
  rs12413409 (CNNM2), rs1333049 and rs4977574 (9p21, both of rs2891168), rs17465637 (MIA3), rs17514846 (FURIN),
  rs2943634, rs3184504 (SH2B3), rs55730499 (LPA), rs599839 (SORT1), rs6725887 (WDR12); LD lines in db-ensembl-116.
- rs7692387 (GUCY1A1, legacy): dropped as an LD proxy of the anchor lead rs3796587 (r2 1.00 EUR, 0.99 EAS); its
  aspirin advice goes with it (2026-11-30).
- rs5742904 again (2026-11-30): the scout's five later studies read. Shen 2010 (Amish, independent) replicates the
  effect on coronary calcium and is now a replication on the row; Benn 2016, Beheshti 2018 and Khera 2016 are
  paywalled (abstracts only), and they and Trinder 2020 pool R3527Q with other FH variants. S kept.
- rs5742904 (APOB R3527Q): kept at S; one study at abstract depth, replication asked of the scout.
- rs76353203 (APOC3 R19X): kept at S; the OR is pooled over four LoF variants, read at full text.
- rs186696265 (PLG / LPA region): kept at S from Aragam's Supplementary Tables 3, 10, 31; the workbook is cached,
  so the other Tier A leads read from the same file.
- rs3798220 (LPA I4399M, legacy): kept at S on three studies; the seed's aspirin sentence removed.
- rs515135 (APOB, legacy at D): direction was reversed; re-scored on the anchor (T protective, OR 0.944), tier B.
