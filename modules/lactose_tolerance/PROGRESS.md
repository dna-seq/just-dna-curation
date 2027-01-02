# Lactose Tolerance & Lactase Persistence: curation progress

The curator's order of work for this module, and why that order.

## Next

- Pulled 2026-12-16 from the production registry (eric-mods/lactose_tolerance 1.0.5, two variants: rs4988235, the
  European -13910*T, and rs182549, -22018*A, its tag), on Anton's ask (650560449, the lead 650561228): extend it with
  the trait, its heritability and the lactase persistence variants of other ancestries.
- Evidence read so far (curate fetch): Liebert 2017 (PMID 29063188) names the five functional enhancer variants;
  Tishkoff 2007 (PMID 17159977): -14010*C (rs145946881) associated with lactase persistence in Kenya and Tanzania,
  meta-analysis P 2.9e-7 over 470 people; -13907*G (rs41525747) and -13915*G (rs41380347) not significant after
  correction there (P 0.001, 0.002). GRCh38 records read 2026-12-16: the papers number the gene's strand, so each
  derived allele is the record's alternative on the forward strand (rs41525747 C, rs41380347 C, rs869051967 C,
  rs145946881 G; rs4988235 A). Still to read: the Arabian studies of -13915*G and -13907*G, the Ethiopian study of
  -14009*G, the full text of Enattah 2002 (PMID 11788828, abstract only) and Khan 2024 (PMID 39425916, abstract only),
  and a heritability figure.
- Then: REQUIREMENTS.md draft (the trait is close to single-gene and dominant: one persistence allele suffices; the
  genotype predicts the enzyme, not symptoms), vocab, rows, review.

- 2026-12-16, six rows (the curator's lactose/lt.py; vocab, notes): rs4988235 S (Enattah 2002, Olds 2003, Khan 2024's
  58 / 5 / 7 % intolerant by genotype in the headline), rs182549 B (a marker), rs41380347 -13915*G S (Jones 2013
  Ethiopia P 9.63e-24, Imtiaz 2007 Saudi biopsies, Enattah 2008 in vitro), rs41525747 -13907*G A (Jones P 1.91e-16),
  rs869051967 -14009*G A (Jones P 0.00008), rs145946881 -14010*C A (Tishkoff 2007 meta P 2.9e-7; Jones too rare, P 0.076).
  No weights (Decision 2's default changed: a dominant single switch has no meaningful sum). Waits for the
  model-reviewer, then the module seat. Heritability has no
  figure: no study read computes one, so the vocabulary has no entry. For the description, in place of "not known":
  "Whether the enzyme stays active in adults is strongly inherited: in a Hungarian study all 52 pairs of identical twins
  matched (PMID 6432676). Symptoms depend on more than this gene."

## Done

## For the README: how common is it (written 2026-12-26, for the module seat)

Every figure is quoted in its paper's note in `corpus/`. 
Nothing may multiply a percentage by an odds ratio (docs/ROADMAP.md, the item on this table).

| Report section | How common | Population | Source |
|---|---|---|---|
| Lactase persistence | about 72 in 100 in western, southern and northern Europe and 32 in 100 worldwide keep digesting milk sugar | people aged 10 and over, 89 countries; worked out from those who do not, 28 and 68 in 100 | PMID 28690131 |

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported, never how large its effect is. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| S | The strongest: a change shown in the laboratory to keep the milk-sugar enzyme working, and linked to measured milk digestion in two or more separate groups of people. |
| A | Linked to measured milk digestion in one group of people, at a strict standard, with support from a laboratory test. |
| B | Linked to measured milk digestion only at a looser standard, or a marker that travels with a working change without being one itself. |
| C | Support from a laboratory test or from how common the change is only, with no measured milk digestion behind it. No result in this module has this letter yet. |
