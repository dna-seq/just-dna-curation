# Coronary Artery Disease: curation progress

The curator's order of work for this module, and why that order (REQUIREMENTS.md, "Order of curation").

## Next

2. rs515135 (APOB, legacy at D, carrying risk weights): the anchor (Aragam 2022) gives the T allele OR 0.9435, so the
   legacy rows that score T/T as risk may be reversed; read first among the legacy rows.
3. rs5742904 again: the scout queued five later studies (2ca48b3); Benn 2016 (PMID 26908947) and Beheshti 2018
   (PMID 29593013) full texts are the best chance of a per-mutation replication; Shen 2010 replicates calcium only.
4. The other 26 legacy rows, then the Tier A leads against their supplement tables.

- Cross-check from DNA Complete (5d109b6): its coronary report rests on Koyama 2020 (Biobank Japan CAD GWAS),
  unreadable in Drive. Look at it as a possible East Asian extension once the seed's rows are read; its coronary
  calcification report (Kavousi 2023) shares 3 rsIDs with ours.

## Done

- rs5742904 (APOB R3527Q): kept at S; one study at abstract depth, replication asked of the scout.
- rs76353203 (APOC3 R19X): kept at S; the OR is pooled over four LoF variants, read at full text.
- rs186696265 (PLG / LPA region): kept at S from Aragam's Supplementary Tables 3, 10, 31; the workbook is cached,
  so the other Tier A leads read from the same file.
- rs3798220 (LPA I4399M, legacy): kept at S on three studies; the seed's aspirin sentence removed.
