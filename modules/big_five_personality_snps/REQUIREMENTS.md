# Big Five Personality: requirements

Draft 1, 2026-11-30, by the curator, on Anton's word (644573457: "update or even rework our current big five
personality module based on it"), from the new anchor, Schwaba et al. 2026, *Nature*, "Robust inference and
correlates from genetic associations with personality", PMID 42686911 (PMC13589609, open access; title checked
2026-11-30), its full text and Supplementary Tables 1-49. Anton reads and corrects it. The decisions below each carry
the default the work follows.

## Why a rework, not an update

The published module (2.1.2, 330 variants) is not a Big Five module in substance. Its variants come from the GWAS
Catalog for neuroticism (153), worry (78), mood instability (49), wellbeing (33), loneliness (12) and extraversion
(4); agreeableness, conscientiousness and openness are absent. It was cut by two filters with no evidence behind
them: protein-coding loci only, and a normalised |weight| >= 1.0. Against Schwaba 2026, only 10 of the 330 are lead
variants and 39 appear among the independent significant variants of any lead (computed 2026-11-30 from
Supplementary Tables 6-10).

## What the module reports

Common DNA variants associated with the five broad personality traits (extraversion, agreeableness,
conscientiousness, neuroticism, openness to experience). Each result says whether the reader's version of a spot
was linked to slightly higher or lower scores on a trait, compared with the most common version. Every effect is
tiny: common variants together explain 4.8-9.3 % of the variance in a trait, and no single variant says anything
useful about one person. Upbringing, life experience and chance matter far more. Not a diagnosis, not a
psychological assessment.

## Seed list

- **Anchor:** the lead variants of Schwaba 2026, Supplementary Tables 6 (extraversion), 7 (agreeableness),
  8 (conscientiousness), 9 (neuroticism), 10 (openness): 1,266 lead rows across the EUR-like, transancestry,
  AFR-like and MAMA analyses, 822 marked novel. Effect allele, EUR frequency, beta, SE and P per row.
- **Legacy:** the 330 variants of 2.1.2 (frozen in `seed/`), each read against the anchor (see Decisions 2 and 3).

## What counts as evidence

| Tier | Holds when |
|---|---|
| A | a lead variant of the anchor (P < 5e-8) whose table marks it "Replicated" (reported by an earlier GWAS, same trait) |
| B | a lead variant of the anchor marked "Novel": genome-wide significant in the anchor only |
| C | genome-wide significant in its own earlier GWAS for the row's trait (one of the five, or a related affective trait: worry, loneliness, wellbeing, mood instability), not a lead in the anchor (widened from neuroticism and the affective traits on 2026-12-13, D14 change 2, when Lo 2017's extraversion table was reached) |
| D | contradicted by the anchor (the opposite direction for the same trait), or no genome-wide significant support |
| U | source table unverified: a seed variant whose earlier study's own table could not be reached; the row cites the GWAS Catalog record, keeps the study unchecked, names the missing table (`source_table_missing:`) and shows no effect, direction or genotype prediction; the reader sees "Source table unverified". Not D: unknown is not a lack of support (added 2026-12-13 on model-reviewer's review of D14, 649641312) |

No tier S: no common variant here has an effect that matters on its own.

- **Replication** is the anchor's own column ("Comparison with past published results"); earlier personality GWAS
  (GPC, UK Biobank, 23andMe) are partly inside the anchor's 46 cohorts, so "Replicated" means reported before, not
  independently confirmed; the row says so.
- **Within-family evidence** (Supplementary Table 47) is the paper's check against family confounding; where it
  covers a trait, the row may cite it, but it does not change a tier.
- **Effect numbers** come from the supplement's own tables, the table and row named.
- **Significance labels**: `significant` at P < 5e-8, `suggestive` at P < 1e-5 (the GWAS convention), else
  `not_significant`.
- **A row is dropped** when its effect allele cannot be resolved on GRCh38 (the source's pair is not the record's).
  A strand-ambiguous pair (A/T, C/G) at a frequency between 0.4 and 0.6 reads the same on either strand, so no
  reference record can confirm its orientation: such a row is kept with the effect allele as its source prints it
  and the flag `strand_unconfirmed` (amended 2026-11-30 on the second-model review; it first said the anchor's
  harmonisation placed it, which the anchor's Methods leave implicit). A legacy row whose seed genotypes were written on an allele pair the source table did not test takes the table's
  pair when the GRCh38 record holds it; where the record also holds that pair's other-strand reading, or the pair is
  A/T or C/G, nothing confirms which strand the table used, and the row carries `strand_unconfirmed` (2026-11-30,
  second-model review); amended 2026-12-25: a pair that is not A/T or C/G carries no flag where Europeans, the people studied, carry only the
  table's own two letters, since the table cannot then have meant the other strand. Eleven rows lost the flag so).
- `trait`: one of the five, or one of the four affective traits on a legacy row. The one record that named no trait, rs2146180, named one after all: its study was reached on 2026-12-23 and reports it under openness, so `personality_unspecified` is gone from the vocabulary and the module reports no section for it;
- `gene`: the 2.1.2 seed's gene where the seed holds the variant; otherwise the gene Ensembl VEP 116 names for it
  (the containing gene, or one within 5 kb up- or downstream, by VEP's picked consequence; else the nearest
  protein-coding gene in Ensembl 116, searched up to 2.5 Mb either side),
  a label for the spot and never a causal claim, so the text of a row with a VEP gene does not name it;
- `tier` and its cites; `effect_allele`, `effect_size` (beta per allele), `effect_unit` (as the paper scales each
  trait, confirmed from its Methods when the vocabulary is written), `direction`;
- `analysis`: EUR-like, transancestry, AFR-like or MAMA, from the anchor table; `ancestry` of the supporting data;
- `locus_overlap:` where one variant leads two traits (Supplementary Table 14);
- `in_lead_set:` where a legacy variant is listed among an anchor lead's independent significant SNPs: the anchor
  places it in that lead's signal but prints no effect of its own, so the row keeps its earlier GWAS and names the lead;
- a tier C row whose study gives a Z (or a beta of unstated scale) rather than a usable beta carries no `effect`
  block (the scale weighs nothing, so none is needed): the direction is the study's sign for its allele, written in
  the study entry and the text;
- a reader's genotype is compared with the most common version where the source gives an allele's frequency (the
  anchor's leads); where it gives only a minor allele frequency without saying which allele is minor (the earlier
  GWAS behind tier C), the text compares the two versions, the heterozygote said to sit in between;
- a verbatim quote (the anchor's table row) for every effect claim.

## Order of curation

1. The 10 legacy variants that are anchor leads, and the 29 more inside a lead's independent set: the overlap
   between old and new.
2. The anchor's "Replicated" leads, trait by trait (tier A).
3. The "Novel" leads (tier B), checked against the tables by `curate check`, not by hand.
4. The remaining legacy variants, read against their own GWAS (tier C or D).

## Decisions left to the module's author

1. **Scope: the five traits only, or also the four affective traits?** Default: the five traits are the module; the
   affective-trait legacy rows stay as a separate group, tier C at best, so nothing a user saw disappears silently.
   Against it: a "Big Five" module carrying worry and loneliness is muddier.
   **Decided 2026-12-13 (D14, https://github.com/longevity-genie/desk/issues/110):** Anton: "Keep the five traits as
   the module's core, and keep the old mood-related variants as a separate group, marked with the lowest evidence level
   that their own earlier studies support. Nothing users saw before vanishes." The 74 rows for worry, mood instability,
   wellbeing and loneliness are group `affective_legacy`, category "Related mood traits (earlier studies)"; the rest are category "Big
   Five personality". Since 2026-12-14 (model-reviewer 649800899: the report's Phenotype column reads the category) each
   group is split by trait, so the category names the trait ("Neuroticism"; "Worry (earlier studies)" for the related
   mood traits, which keeps them apart).
2. **Size: every anchor lead (about 1,260 variants, 3,800 genotype rows) or a subset?** Default: every lead, as the
   lipid module keeps every GLGC index variant; the report orders by tier. Against it: a large module of tiny
   effects, which Anton has warned can confuse users.
3. **Weights.** Default now: no per-variant weights (`scale: none`): each row shows direction and tier; any aggregate
   comes only from a published, validated personality PGS. This follows the module seat's recommendation for new
   modules (644586245; Codex reached the same answer), which applies unless Anton says otherwise. Against it: the
   app shows no number for a trait, only direction and certainty.
