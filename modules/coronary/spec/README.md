# Coronary Artery Disease (coronary) — version 2.4.19

This module reports DNA spots linked to coronary artery disease (CAD): narrowing of the heart's own arteries,
which can cause chest pain (angina) or a heart attack. Each result says whether your version of a spot is
linked to a slightly higher, slightly lower or typical chance, compared with people who carry two copies of
the other version. At many spots, but not all, that other version is the more common one. Almost every spot has a small effect on its own. Blood pressure, cholesterol, smoking,
diabetes and family history matter far more than any single spot, and nothing here is a diagnosis.

## How to read the evidence letter

- **Tiers.** The letter says how well a spot's link to coronary artery disease is supported, never how large its
  effect is. **S**: an effect large enough to matter by itself, odds at least one and a half times higher or a
  third lower, and well supported. **A**: found in a very large study, and reported again by at least one
  further study with the same version and the same direction. The second report was looked up in a public catalogue of
  such studies, so a result may list only the first paper. **B**: found in one large study only.
  **C**: reported, but weaker than the strict standard that large studies use, so it may be chance. **D**: contradicted,
  or looked for in a large study and not found.

## How heritable is it

One row per report section. **Genes overall** (twin or family studies) says how much of the differences between people
comes from genes at all. **Common DNA spots** says how much of it spots like the ones in this module can see. When that
share is low, most of what genes do for that trait lies outside spots like these. Both figures describe differences across a
population: neither says how much one spot, or this module, tells about one person. "Not yet found" means no published
figure has been read yet for that exact measure; a figure for a related measure is labelled "related:" and never stands in for it. Each figure is for the section's own trait. A few spots in a section also carry a study of another trait,
because they lead two traits at once; that other trait's figure is in its own section or module, never this one. Where a
section holds rows of more than one trait, its row names each.

| Report section | Genes overall (twin or family studies) | Common DNA spots | What it means |
|---|---|---|---|
| Coronary artery disease | 40 to 60 % (twins, fatal coronary disease) | 30 to 36 % (across four ancestry groups in the Million Veteran Program) | Moderate |

## How common is it

How many people get the disease at all, so that "higher odds" means something. The figure is for the people named beside it, and it may
differ where you live. Do not multiply a percentage here by the odds of a DNA spot: the answer would be wrong.

| Report section | How common | Population | Source |
|---|---|---|---|
| Coronary artery disease | From age 40 on, 49 in 100 men and 32 in 100 women get it | Framingham, United States: people examined in the 1970s, an older generation. Chest pain from the heart counts | PMID 10023892 |

## What changed in 2.4.19

- **Three results now have their next step marked.** For people with the version that raises the odds at rs3798220 or rs55730499, the report can list the result
  among those to confirm with a doctor, with the step beside it: one blood test for lipoprotein(a). At rs5742904 the step is an LDL cholesterol test
  and a talk with a doctor about it, because close relatives are advised to have a genetic test.
- **Two results on the X chromosome are now said to be less certain:** rs5929743 and rs5975828. The study's own tables do not agree on how sure these findings are, so it
  is uncertain whether the links are real. Both moved from evidence letter B to C.
- No spot, figure or direction of a result changed.

The public version 2.4.18 is 2.4.17, rebuilt by the registry with the same content.

## What changed in 2.4.17

- **Two results on the X chromosome now say that the size of their effect is uncertain:** rs5929743 and rs5975828. Two figures in the study's table do not agree with each other there:
  the uncertainty it prints does not fit the probability it prints.
- No spot, figure or direction of a result changed.

Version 2.4.16 was a test build and was never released.

## What changed in 2.4.15

- **Eight results at spots on the X chromosome no longer count copies wrongly for men.** Two equal letters in a person's file mean two copies with two X chromosomes and one copy with
  one X, as most men have. Earlier versions told everyone "two copies". The spots are
  rs1410127, rs147967693, rs2342572, rs398484, rs5929743, rs5934659, rs5975828 and rs7884019.
- **These eight results now give the measured odds per copy,** where the text said "slightly lower" or "slightly higher".
- **Two figures are corrected to the study's own table:** rs5929743 from 1.031 to 1.024 times the odds per copy, and rs5975828 from 1.042 to 1.029. The uncertainty
  the study prints for these two spots does not fit the probability it prints, so their size is less certain. Two others are more exact: rs5934659 is 0.964 (it was 0.96) and rs7884019 is
  0.972 (it was 0.97).
- The nearest gene to rs7884019 is named TDGF1P3, as the study names it.
- No spot or direction of a result changed.

## What changed in 2.4.14

- **One spot is left out, rs527052, because its result misled people.** Earlier versions said that people with A/A carry the common version. The study counted the
  other version, G, on about 10 in 100 copies of this place, but sequenced genomes of people of European ancestry show it on fewer than 1 in 1,000. So
  a person's file cannot tell which version the study would have counted.
- **Ten spots are new.** They come from the main study behind this module, and earlier versions had left them out. The module now has 351 spots.
  - Three are changes of a single letter: rs10857147, rs12468870 and rs4345341.
  - Seven are short pieces of DNA that some people have and others lack. The module names them by their place (GRCh38), because their rs numbers cover more
    than one change: 7:140060740 (rs5887949), 9:120964471 (rs41312891), 10:33227445 (rs75082222), 11:13274204 (rs11316597), 11:111750675 (rs11410951),
    19:41284181 (rs60315715) and 21:43698032 (rs35219138).
  - Three of the ten were seen again in a second study: rs12468870, 9:120964471 and 19:41284181. Each was seen
    through a neighbouring spot. For 19:41284181 the second group was separate; for the other two, some people were also in the main study.
- **The APOB change rs5742904 now has advice for relatives:** an international expert panel recommends genetic testing for close relatives of people
  with this inherited high cholesterol.
- **The lipoprotein(a) result at rs55730499 now names the blood test** that guidelines advise.
- A table says how common coronary artery disease is.

Version 2.4.13 was a test build and was never released.

Version 2.4.12 was made by the registry itself when its file format changed. It has the same content as 2.4.11.

## What changed in 2.4.11

- **A sentence that named the wrong comparison group is gone** from seven texts at four spots: rs4977574, rs3184504, rs17514846
  and rs1333049. It said that the result of a neighbouring spot is compared with the most common combination there, and it is not.
- **rs12413409 now counts its less common version, A.** About nine copies in ten are the other version, so nearly everyone was marked
  at higher odds. The study's figure is the same, told from the other version.
- rs1333049's text gives the same figure as its headline. Two spots with weak evidence, rs6922269 and rs8055236, say so in the headline.
- For two copies at rs5742904 and at rs76353203, the data file no longer gives a figure.
- This page says more exactly who a result is compared with.
- No spot was added or removed.

## What changed in 2.4.10

- **One sentence was false and is corrected.** At rs2943634, 2.4.9 said that no size was measured at the spot itself. Smaller
  studies did measure one; the figure given comes from a nearby spot, rs952227, in over a million people.
- Four more study details and 21 texts are in plain words.
- The key to the letter A says where the second report was looked up.
- No spot was added or removed, and no figure, direction or evidence letter changed.

## What changed in 2.4.9

- **The study details of 61 spots are said in words.** They no longer print a P value, an abbreviation or a note
  about the row itself. Every odds figure and range they gave is still there.
- **All headlines have one form**, for example "Higher odds: 1 G (1.19× odds/copy)". Sixty-five had another.
- One spot, rs2943634, no longer reads as if a size had been measured there: the 4 % in its text belongs to a
  nearby spot, and the text says so.
- The evidence letters S to D are explained for a reader under "How to read the evidence letter" above.
- The note on the polygenic score says that it was built and tested in people of European ancestry from one
  biobank, and that no figure is published for the score without age and sex.
- No spot was added or removed, and no figure, direction or evidence letter changed.

## What changed in 2.4.8

- Six study details had words cut short or run together, and they are whole again. No result changed.

## What changed in 2.4.7

**At four spots a headline and its result disagreed, and they now agree.** If you read an earlier report, look at these again.

| Spot | What was wrong | Now |
|---|---|---|
| rs964184 | one copy of G was marked as raising the odds under the headline "Lower odds" | "Higher odds: 1 G", and no copy of G is the ordinary result |
| rs1746048 | one copy of C was marked as protective under the headline "Higher odds" | marked as raising the odds, and no copy of C is the ordinary result |
| rs2943634 | two copies of C were marked as raising the odds, one copy as neither | A is the version counted: "Lower odds: 1 A", and no copy of A is the ordinary result |
| rs599839 | two copies of G were marked as protective, although no copy of the version studied is there | the ordinary result |

- **rs1333049 no longer gives a result for two of the same letter.** Its two versions are letters that mirror each other on the two
  strands of DNA, and they are about equally common, so your file cannot settle which one the studies counted. The text names two
  neighbouring spots that can be read instead.
- Five spots that larger studies did not confirm no longer show a figure in the headline. Neither does rs181100621, which rests on
  one small Korean study.
- The texts no longer print P values, and the study details say in plain words how each study was done.
- The polygenic score, PGS004309, was built in 269,710 White British people of UK Biobank, the same biobank it was tested in, so
  it may do less well elsewhere.

## What changed in 2.4.6

- **One small polygenic score instead of three very large ones.** PGS004309 (GenoBoost, Ohta 2024) adds up 3,000
  spots. Tested in 67,428 Europeans, it told people with coronary disease from people without it with an area under the
  curve of 0.76, a figure that includes age and sex. The three scores of earlier versions each added up about a million
  spots; a score that large may partly fit noise in the data it was built on, and two of them are on our curated
  catalogue's excluded list. A score is for research only and places a person within a reference group; it is not a
  chance of getting the disease.
- 2.4.3 never reached production, whose 2.4.3 and 2.4.4 are the registry's own recompiles of 2.4.2; 2.4.6 carries
  2.4.3's change below.

## What changed in 2.4.3

- **The three LPA results say what a blood test does, and who decides on it.** They read "A one-time Lp(a) blood test shows your actual level"; they now read "A single blood test measures lipoprotein(a) directly", and say that whether to have one, and what it means for you, is a decision for your doctor. The old wording told a reader to go and get a test; this one tells them what the test does and leaves the decision where it belongs.
- **"Lp(a)" is spelled out as lipoprotein(a)** everywhere this module writes it. Checked against a rendered report on both public genomes: the abbreviation appears 0 times, and so does "one-time". Each genome reads two of the three LPA spots, so two of the three new sentences were seen rendered and the third is the same text from the same source.
- Six results changed their wording and nothing else: 0 added, 0 removed, no result changed its section, what it concludes or which way it points, and the list of studies is byte-identical to 2.4.2's.

## What changed in 2.4.2

- **Odds in words.** Headlines read "Coronary disease: 1 T (1.10× odds/copy)" instead of "OR 1.10/copy", and no text names
  OR or HR. Same variants, values and tiers as 2.4.1.
- PCSK9 rs11591147 names the statin module it also appears in (`also_in:statin_response`).

## What changed in 2.4.1 (whole-genome scores)

The module now names three published polygenic scores for coronary artery disease, which add up about a million or more
spots each: PGS003725 (GPS_Mult, Patel 2023, tested in five ancestry groups), PGS000018 (metaGRS_CAD, Inouye 2018, tested mostly
in Europeans) and PGS005296 (Jorda 2025, tested once in Europeans). A score is shown only when at least half of its spots can be
read from the file. It places a person within a reference group and is for research only: it is not a chance of getting the
disease. The single spots are still never summed.

Headlines now say "Higher odds" with the odds ratio per copy. Study lines carry the unit, the ancestry and whether an effect
is a one-variant estimate. No variants, tiers or effect sizes changed. APOB rs5742904 T/T, two copies of the rare version,
no longer says "risk", as no study measured it.

## What changed in 2.4.0 (headlines as numbers)

Every headline gives the study's real value in place of a word grade ("slightly higher coronary risk"):
`Coronary disease: 2 T (OR 1.10 each)`, the odds ratio per copy of the effect allele, with the gene or site in the text.
A genotype with no copy of the effect allele reads `Coronary disease: 0 T copies`. The two carrier variants (APOC3
rs76353203, pooled; rs5742904) read `carrier (OR …)` and `non-carrier`, with no per-copy number, since their studies
compared carriers with non-carriers. Seed lines carry the same form (the vocabulary's `seed_values`), and each study line
carries its effect unit. 2.3.9 on the test registry is the registry's own format-0.11 recompile of 2.3.8. Same variants and
tiers as 2.3.8.

## What changed in 2.3.0 (the rest of the legacy rows)

37 variants are now curated rows (2.2.0: 33), from the curator's batch reviewed on the two open genomes. The three
legacy rows still in 1.x text (rs383830, rs17672135, rs7250581) and SEZ6L rs688034 are read against WTCCC 2007 and
CARDIoGRAM 2011's supplement, and are at tier D: null in 81,000-84,000 people. rs5867305 is written in the GRCh38 VCF
alleles, so a genome file matches it. Tier B lines open "Genome-wide in one large study"; 2.3.1 carries the same
wording into the seed's lines (1,204 text fixes through the vocabulary's `seed_text_fixes`), so no line says
"Single-study signal" any more. 2.3.2: each legacy row beside an anchor lead says which genotype it is compared
with, so a reader sees why the two can point different ways; high Lp(a) is called a risk factor, not a cause. The legacy rows' weights waited on the
owner; 2.3.6 drops every weight (https://github.com/longevity-genie/desk/issues/121). 2.3.3: the 31 anchor leads from its Supplementary Table 17 (rs75655731 now a
curated row among them) say they reach genome-wide significance only once the Japanese sample is added, not in the
main, mostly European analysis; weights unchanged. 2.3.4: six of those leads (rs11721038, rs12641981, rs16968377,
rs3935875, rs62405422, rs7903146) move from A to B, since no further publication replicates them; genotype shares
are said as estimates from allele frequencies; weights unchanged. 2.3.5: three of the six go back to A on Tcheandjieu 2022 (PMID
35915156, with the Million Veteran Program; cohorts partly shared with the anchor): rs7903146, rs11721038, rs12641981. 2.3.6: no weights (below); built with just-dna 0.11, `resolution.csv` re-derived
under it (same coordinates and alleles; the six indels now placed by ClinVar and dbSNP together). 2.3.7: the 2.3.6
review's text fixes: no conclusion mentions weights or hand-set scores any more, and rs1333049 G/G is said as the
comparison group ("No raised risk at 9p21"). 2.3.8: rs2943634 (IRS1) A/C no longer says "in between": its headline
is "Linked result at rs952227" and its text gives the study's own comparison, A against G at rs952227, with its OR,
P and N.

## What changed in 2.2.0 (the legacy rows re-read)

33 variants are now curated rows (2.1.0: 5), each citing a verbatim quote, the study's ancestry and its sample size;
the other 309 are as in 2.0.1. Most of the 27 legacy rows from 1.x were re-read against their own GWAS and the
anchor (Aragam 2022):

- Where a legacy variant sits in an anchor lead's signal, it is kept beside that lead and says so
  (`locus_overlap:` the lead): PCSK9 rs11206510, CDKN2B-AS1 rs1333049 and rs4977574, SORT1 rs599839, LPA rs55730499,
  CXCL12 rs1746048 and rs501120, MIA3, WDR12, CNNM2, FURIN, SH2B3, GUCY1A1, IRS1.
- Tiers moved where the evidence did: FURIN rs17514846 B to A, CXCL12 rs501120 C to A, GUCY1A1 rs7692387 B to A
  (its aspirin advice removed), APOB rs515135 to A; PCSK9 rs11591147 A to B; MTHFD1L rs6922269 B to C; SMAD3
  rs17228212 C to D, weight 0. SEZ6L rs688034, CDH13 rs8055236 and PKN2-AS1 rs181100621 (East Asian) stay at C.
- Six anchor insertions and deletions (FNDC3B, RASGEF1B, CENPW, CNPY2, C1S, ZNF652) are written in the GRCh38 VCF
  alleles a genome file uses; the 2.0.1 notation (C/CC for A/AC) matched no file. rs5867305 is still in the old
  notation, for the next batch.
- Weights kept 2.0's two scales until the owner decided on weighting; 2.3.6 drops them all
  (https://github.com/longevity-genie/desk/issues/121).
- Three quoted sources are non-commercial (PMID 21804106, CC BY-NC; 28614256 and 30278588, CC BY-NC-ND) under a
  CC-BY module: the owner's call, the same as Big Five's (desk #114).

## What changed in 2.1.0 (re-curation from full text begins)

Five variants were re-read from their papers, and each now cites a verbatim quote, the study's ancestry and its
sample size: APOB R3527Q (rs5742904), APOC3 R19X (rs76353203) and PLG/LPA rs186696265, all at tier S; LPA I4399M
(rs3798220), kept at S on three studies, with its aspirin advice removed; and APOB rs515135, whose direction was
reversed and which was re-scored on the anchor GWAS, moving from tier D to tier B. Every other row is as in 2.0.1.

## What changed in 2.0.0 (2026 evidence rebuild)

Version 1.x carried 27 hand-curated variants (Olga Borysova). Large GWAS now report hundreds of CAD loci,
so this version adds every independent genome-wide-significant lead variant from the largest 2022 CAD
meta-analyses, plus a few rare functional variants with large effects. The 27 original rows are kept unchanged.

| Tier | What | Variants | Genotype rows | Source |
|---|---|---|---|---|
| A | GWAS lead variants, Aragam et al. 2022 (anchor) | 257 | 771 | PMID 36474045, Suppl. Tables 3 and 17 |
| A | Distinct novel loci, Tcheandjieu et al. 2022 | 56 | 168 | PMID 35915156, Suppl. Tables 2 and 3 |
| B | Rare functional variants (APOB R3527Q, APOC3 R19X) | 2 | 6 | PMID 9603795, PMID 24941081 |
| C | Legacy expert-curated rows (O. Borysova) | 27 | 81 | v1.1.0 |
| | **Total** | **342** | **1,026** | 63 papers, 437 study rows |

### Response to co-author comment C68 ("too few meaningful SNPs")

The comment was right for v1.x: 27 variants were a literature-triage selection, not a systematic one.
v2.0.0 applies a stated, reproducible inclusion rule. Every conditionally independent genome-wide-significant
signal of the largest CAD GWAS (Aragam 2022: 241 signals at 198 loci in 1.17 million people, plus 38
cross-ancestry loci with Biobank Japan) is included. So is every novel multi-ancestry locus from the Million
Veteran Program study (Tcheandjieu 2022) that lies outside those regions, including the first X-chromosome
CAD loci. Rare high-impact variants come from primary literature. Of 374 anchor candidates, 340 passed the
locus-distinctness rule. 24 of those were then dropped because their effect allele could not be established
safely (strand-ambiguous SNPs, multi-allelic indels, an allele mismatch), and 3 were already legacy rows.
The module now covers 342 variants near 283 genes. Every dropped candidate and its reason is listed in
`REBUILD_REPORT.md`.

## How the rows were chosen (for anyone checking the module's work)

1. **Tier A — anchor.** Aragam KG et al., *Nat Genet* 2022 (PMID 36474045): all 241 conditionally independent
   associations (GCTA-COJO, p<5e-8) of Supplementary Table 3, and all 38 loci of Supplementary Table 17
   (p<5e-8 after meta-analysis with Biobank Japan).
2. **Tier A — merge.** Tcheandjieu C et al., *Nat Med* 2022 (PMID 35915156): novel lead SNPs from Supplementary
   Table 2 (Whites, 33) and Table 3 (multi-population, 62) with fixed-effect (METAL) p<5e-8, kept only if they lie more
   than 500 kb (GRCh37) from every Aragam lead and from each other. Result: 61 distinct leads; 3 MR-MEGA-only loci
   were excluded (no single per-allele effect).
3. **Allele checks.** Strand-ambiguous A/T or C/G SNPs are kept only if the study effect-allele frequency is
   ≤0.40 or ≥0.60 **and** the study's minor allele equals the 1000 Genomes minor allele (Ensembl). Indels are kept
   only if the study's two alleles map uniquely to the GRCh38 resolved ref/alt pair by length. rsIDs merged in
   dbSNP are authored under the current ID (rs2457480 → rs527052, a spot that 2.4.14 left out).
4. **Tier B.** Rare functional variants with a published carrier odds ratio: APOB R3527Q (R3500Q, familial
   defective apoB-100; ClinVar Pathogenic/Likely pathogenic, 2 stars; OR 7.0 for ischaemic heart disease, PMID 9603795) and
   APOC3 R19X (loss-of-function; carrier OR 0.60 pooled across four APOC3 LoF variants, PMID 24941081). LPA
   rs10455872, PCSK9 R46L, ANGPTL4 E40K, APOE ε2/ε4, the LDLR splice variant rs72658867 and the 9p21 signals are
   already Tier A anchor leads. LPA rs3798220 and PCSK9 R46L also stay as legacy rows.
5. **Tier C.** All 27 legacy variants kept unchanged. Where a legacy rsID is itself an anchor lead (rs11591147,
   rs964184; rs515135 until 2.1.0, now re-scored on the anchor), the legacy rows are kept and only the anchor study was added to `studies.csv`.

## No weights (since 2.3.6)

The module carries **no per-variant weights**: every genotype's `weight` is empty (the owner's call, desk issue
https://github.com/longevity-genie/desk/issues/121, option 1). Until 2.3.5 it carried two scales in one column
(-ln(OR) per allele for the 2026 rows, Olga Borysova's hand-set scale for the 27 legacy rows), and the report
header summed them into one number that meant nothing. Each row now shows the direction of its association, its
effect size as the source reports it (`effect_size`, `effect_measure`, `effect_allele`) and its evidence tier.
Several legacy rows sit in the same region as a lead (9p21, SORT1/CELSR2, LPA, PCSK9, LDLR, SMAD3, MIA3, CXCL12,
GUCY1A1 and others), and the rows are correlated: the module is a set of per-variant annotations, not a polygenic
score. For an aggregate, use a published, validated PGS (e.g. from the PGS Catalog).

## Populations and limits

Effect sizes come mostly from people of European ancestry; the Tcheandjieu and Aragam Table 17 loci add
African American, Hispanic and East Asian data. Effects may differ in other ancestries. Eight leads are on the X
chromosome (Tcheandjieu). Genotypes are written as two-copy (female) calls; a man's single X copy usually appears
as a homozygous call, and how the study scaled male dosage is not stated.
GWAS leads mark regions; the nearest gene named in each row is not necessarily the causal gene. Gene labels
use current HGNC symbols where the source used an old one (e.g. GUCY1A3 → GUCY1A1, PPAP2B → PLPP3). The label
is blank where the source named only an unnamed transcript.

## Sources (for anyone checking the module's work)

* Aragam KG et al. Discovery and systematic characterization of risk variants and genes for coronary artery
  disease in over a million participants. *Nat Genet* 2022. PMID 36474045. Supplementary Tables 3 and 17
  (file 41588_2022_1233_MOESM4_ESM.xlsx).
* Tcheandjieu C et al. Large-scale genome-wide association study of coronary artery disease in genetically
  diverse populations. *Nat Med* 2022. PMID 35915156. Supplementary Tables 2 and 3 (41591_2022_1891_MOESM3_ESM.xlsx).
* Clarke R et al. Genetic variants associated with Lp(a) lipoprotein level and coronary disease. *NEJM* 2009. PMID 20032323.
* Tybjærg-Hansen A et al. Association of mutations in the apolipoprotein B gene with hypercholesterolemia and the
  risk of ischemic heart disease. *NEJM* 1998. PMID 9603795.
* TG and HDL Working Group of the Exome Sequencing Project. Loss-of-function mutations in APOC3, triglycerides,
  and coronary disease. *NEJM* 2014. PMID 24941081.
* Legacy citations (59 papers) are in `studies.csv`, rows 1–118.

Effect sizes were transcribed from the supplementary workbooks; per-row `provenance_quote` cells are left empty,
and the source table of each row is named in `studies.csv` → `statistical_test`.

## Authorship and review

Original expert curator: Olga Borysova (v1.x, all `expert-curated` rows). The 2026 rebuild (new rows, studies,
README, weighting) was AI-assisted (recorded in `authorship:` as `kind: [ai, agent]`). No human has reviewed
the new rows yet. The independent lay-reader and scientific reviews described in module-voice have not been run.

## What each evidence tier means (for anyone checking the module's work)

Every variant carries an evidence tier in `flags` (`tier:S` … `tier:D`) and in `priority`
(S = high, A = medium, B/C/D = low). The tier is evidence only: the module carries no weights (since 2.3.6). Most variants in this module are
weak signals, so the top tier is **S**, kept for the few variants that matter on their own. New (2026) rows
also start their conclusion with the tier's label.

| Tier | Meaning | Variants (2.3.5) |
|---|---|---|
| S | Strong evidence: an effect large enough to matter on its own (OR/HR ≥ 1.5 or ≤ 0.67, or ≥ 0.5 SD), robustly supported | 4 |
| A | Well established, small effect (research grade): genome-wide significant in the anchor GWAS and in ≥ 1 further publication, same direction | 120 |
| B | Genome-wide in one large study, small effect (research grade): genome-wide significant in the anchor GWAS only | 210 |
| C | Early evidence (research only): not genome-wide significant for this trait | 3 |
| D | Not supported: contradicted, or null in large GWAS / meta-analysis | 5 |

S is rare here on purpose: almost every CAD GWAS lead raises risk by a few percent per copy (median OR 1.04). Replication was read from the GWAS Catalog (REST v2, retrieved 2026-11-03; cohorts of different
publications may overlap). `also_in:<module>` marks the 23 variants that also appear in another just-dna
module: a reader adding up findings across modules would count those signals twice. The rules are adapted from the Longevity Map v2
requirements (`docs/longevitymap_v2/`).

## Corrections to the original expert-curated rows (for anyone checking the module's work)

The 2026 audit of the Generation I content (Supplementary Table S14 of the Just-DNA-Lite paper) found errors that were still present in v1.1.0. Version 2.0.0 corrects them, changing only the cell that was wrong. Each change is recorded with its reason in `provenance.json` and `logs/authoring.log`.

| Variant | Genotype | Field | What was wrong |
|---|---|---|---|
| rs4977574 | G/G | conclusion | closing sentence said GG 'does not contain the risk' while the row scores GG as risk (-1.54) |
| rs383830 | T/T | weight | T/T is the non-risk homozygote: the row's own text says the T allele is not associated with CHD in Europeans and the module names A as the risk allele, so the non-zero risk weight (-0.2) contradicted its own conclusion |
| rs17514846 | A/C | weight | the conclusion says AC carriers have increased CAD risk but every genotype carried weight 0 |
| rs17514846 | A/A | weight | the conclusion says AA carriers have increased CAD risk but the weight was 0 |
| rs12413409 | G/G | conclusion | removed two sentences describing a different SNP (rs7692387, GUCY1A3: aspirin trial, PMID 31228190), which this module covers in its own rs7692387 rows |
| rs12413409 | A/G | conclusion | as G/G: removed the rs7692387 aspirin-trial sentences, which describe a different SNP |
| rs7250581 | A/G | weight | the row's own cited estimate for AG (OR 1.06, 95% CI 0.79-1.43, PMID 17554300) is not significant, so a risk weight (-0.5) asserted an effect the cited study did not find |
| rs7250581 | A/G | conclusion | removed a stray file name ('OA-icon.png') pasted into the PMID bracket and stated that the cited estimate is not significant, matching the corrected neutral weight |
| rs688034 | C/T | weight | the row's own cited estimate for CT (OR 1.11, 95% CI 0.98-1.25, PMID 17554300) is not significant, so the risk weight (-0.4) asserted an effect the cited study did not find |
| rs17228212 | C/T | weight | the text gives a per-allele OR (1.26, PMID 17634449), so one copy carries half the two-copy weight (-1.10) on the module's own scale |
| rs11206510 | C/T | weight | heterozygote and homozygote both carried -0.6 |
