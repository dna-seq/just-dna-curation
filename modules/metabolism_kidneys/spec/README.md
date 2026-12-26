# Metabolism and kidneys, version 0.1.3

A module about two things: the level of urate in the blood, and kidney stones. Urate is a waste product the body makes as it recycles old cells and digests some
foods, and the kidneys clear most of it. When the level stays high for years, crystals can form in a joint, which is
gout. Many people with a high level never get it. Each row says which version of a DNA spot went, on average, with a slightly higher or lower urate level among the
participants of one very large study. **Most effects here are tiny.** About half of the spots move the level by roughly
0.02 mg/dl or less, where a usual level is about 5 mg/dl; twelve move it by 0.1 mg/dl or more, and the largest by about 0.4 mg/dl.
Nothing in this module tells a person what their urate level is, or whether they will have gout. Not a diagnosis. A
blood test measures the level itself, and kidney function, body weight, alcohol and some medicines move it too.

A kidney stone is a hard lump of minerals that forms in the kidney and hurts when it moves. The kidney stone rows say
which version of a spot was more or less common among people who had a stone. Each moves the odds a little, and none
says whether a person will have one. How much a person drinks, and their diet, matter too.

This module reports the urate level and kidney stones for now. Its plan also covers gout as a diagnosis, kidney
function, type 2 diabetes, weight and waist, and fatty liver; those sections wait for their studies to be read, and
will arrive in later versions.

Curated in just-dna-curation from `modules/metabolism_kidneys/`: what the module reports and what counts as evidence
are in its `REQUIREMENTS.md`, each variant's reading in `rows/`, the order of work in `PROGRESS.md`.

## What each trait is

- **Urate in the blood: a waste product that raises the chance of gout when it stays high:** the amount of urate in a blood
  sample, in milligrams per decilitre (mg/dl). A level that stays high raises the chance of gout, and many people with a
  high level never get it. The rows come from a study that pooled 1,029,323 people of several
  ancestries, most of them European or East Asian, and found 351 places in the DNA; 348 are listed here. The study
  gives each figure for one version of a spot against the other, and does not say how two copies compare with one, so
  no figure here is "per copy". The study did not check its findings again in a separate group of people, so every
  row rests on that one study.
- **Kidney stones: hard mineral lumps that form in the kidney and hurt when they move:** a stone of the kidney or of the
  tube that drains it, as recorded in health records; some of the British cases were reported by the person. The rows
  come from a study of 17,969 people with a stone and 702,230 without, all of European ancestry, from the United
  Kingdom and Finland. It found 28 regions of the DNA not reported before, and all 28 are listed here. Japanese data
  also supported 23 of them, and the texts of the other five say that it did not. That support is for the region,
  never for the exact spot. The study's own leading spot in 14 regions known before it is listed too. Thirteen more
  spots come from a later study that pooled the same British and Finnish people with Japanese and Chinese ones,
  31,715 with a stone and 943,655 without. Eight of those thirteen held up in a separate group, American veterans.
  For sixteen spots of the first study the text also gives the result of the Japanese and Chinese people alone; five of the sixteen are
  clearly confirmed there.
  Each figure compares one version of a
  spot with the other, and the study does not say how two copies compare with one.

## How heritable is it

One row per report section. **Genes overall** (twin or family studies) says how much of the differences between people
comes from genes at all. **Share explained by common DNA spots** says how much of it spots like the ones in this
module can see. Both figures describe differences across a population: neither says how much one spot, or this
module, tells about one person.

| Report section | Genes overall (twin or family studies) | Share explained by common DNA spots | What it means |
|---|---|---|---|
| Urate in the blood: a waste product that raises the chance of gout when it stays high | 30 to 70 % (as the study's introduction gives it from an earlier source, which this module has not read itself) | about 9 % in Europeans and about 12 % in East Asians (8.74 % and 11.87 %, in the study these rows come from) | Moderate: genes matter for the level, and the common spots found so far explain a small part of that |
| Kidney stones: hard mineral lumps that form in the kidney and hurt when they move | 46 % in women and 57 % in men (a twin study, as a later paper of the same group cites it; this module has not read the twin study itself) | about 19 % (in the study these rows come from) | Moderate: about half of the differences between people in who gets a stone come from genes, and common spots explain under half of that |

## What changed in 0.1.3

- **Sixteen kidney stone spots now give the result of Japanese and Chinese people too.** Five of them are clearly confirmed there and move from
  evidence letter B to A: rs838717, rs10051765, rs1155347, rs2206271 and rs77924615.
- No spot was added or removed, and no figure or direction changed.

Version 0.1.2 was made by the registry itself when its file format changed. It has the same content as 0.1.1.

## What changed in 0.1.1

- **The urate section has a truer name.** It said that urate causes gout when it stays high. A level that stays high raises
  the chance of gout, and many people with a high level never get it.
- Four results whose text says "effect unknown" no longer carry a figure in the data file.
- No spot was added or removed, and no result changed its direction.

## What changed in 0.1.0

The first release: 403 places in the DNA, in two sections: 348 for the urate level, from one study, and 55 for
kidney stones, from two. No polygenic score yet.

## How the rows were chosen, for anyone checking the module's work

- **Source.** Cho 2024 (PMID 38658550), Supplementary Data 2: the 351 leads of its cross-ancestry meta-analysis of UK
  Biobank, the CKDGen consortium's earlier results and the Korean Genome and Epidemiology Study. Each effect allele's
  frequency comes from the summary statistics the authors deposited (GWAS Catalog GCST90319904), because the table
  prints none.
- **Kidney stones.** Hao 2023 (PMID 37980427), Table 1 and Supplementary Data 5: the leads of its 28 new regions, each
  with its lookup in the Michigan Genomics Initiative where that holds one. Supplementary Data 1, 2 and 3: its own lead
  in each of 14 regions known before it, the odds ratio worked out from the table's log-odds figure, which is our
  arithmetic. Two more known regions' leads, rs9895661 and rs17216707, also lead the urate scan and sit in urate rows.
  Cao 2025 (PMID 40216741), Table 1 and Supplementary Data 2: the leads of its 13 new regions, each with its lookup
  in the Million Veteran Program; it pools Hao 2023's own UK Biobank and FinnGen data, so its pooled result confirms none of Hao's leads.
  The Japanese lookup confirms a region and never the lead itself, and its results were
  derived from a meta-analysis that holds UK Biobank, so it raises no row to tier A. Two of Hao's rows are tier A because the
  lead itself held up in the Michigan Genomics Initiative, in people outside both pooled collections, at the threshold
  the paper states for its Japanese lookup; applying that threshold to Michigan is the curator's reading. Five more are tier A
  because the same lead is genome-wide significant in the East Asian half of Cao 2025 alone (Biobank Japan and the China Kadoorie Biobank), whose
  people are outside Hao's data. Eight of Cao's rows are tier A because the lead held up in the Million Veteran Program. The other 40 are tier B.
- **Three urate leads are left out.** rs62257806, whose rs number and position disagree, and rs587601104 and rs10910845,
  where the strand differs between GRCh37 and GRCh38.
- **Tiers.** The letter says how well a spot's link to the trait is supported, never how large its effect is. B: found in one large study. A: found in one large study, and the same spot held up in a separate group of people. Fifteen kidney stone spots are A; every other spot is B.
- **Why the urate rows are all B.** Each is a lead of the source study, genome-wide significant there only. The 22,607
  further Koreans in the paper served a score, not a replication. The study contains UK Biobank and CKDGen, so a later
  study that reuses either cannot confirm a lead.
- **Units and model.** The paper states mg/dl for its own UK Biobank and Korean analyses and does not state the unit of
  the consortium results it pools with them. It states no dosage model, so `effect_model` is unknown.
- **Effect alleles are not re-oriented.** The effect allele is exactly the one the table prints.
- **Strand.** Twelve A/T or C/G spots carry `strand_unconfirmed`: for them, a reader with two copies of one letter is
  told the study's letters cannot be lined up with theirs, and is given no result.
- **No weights.** Every result is marked neutral, whichever way it points, and nothing here is added up.
- **A level, not a diagnosis.** Gout as a diagnosis waits for a study of diagnosed people.
