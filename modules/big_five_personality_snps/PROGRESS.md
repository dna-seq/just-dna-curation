# Big Five Personality SNPs: curation progress

The curator's order of work for this module, and why that order.

## Next

- **The page review of 3.2.12 (cohort page 57eb744), the curator's points, done 2026-12-25** by
  `curator-scripts/big_five_review/review_3_2_12.py`. No result, tier, letter or figure changed; 1,566 rows changed in
  their words. In 151 rows the one-copy text now counts the version its headline counts. The texts no longer print a
  coefficient: they give the direction and say that the study's scale has no stated unit, and the figure stays in the
  effect entry and the study line. "Slightly" is gone as a grade of an effect, and "lead variants" reads "main
  findings". 793 population cells and 57 analysis cells are in a reader's words, with no P value, tool or cohort code.
  Four heritability figures from common spots are in `vocab.yaml`, one per trait from the anchor's Table 1.
  **Left as they are, with the reason:** rs2146180 stays tier C, because REQUIREMENTS defines C as significant in the
  row's own earlier study, which it was, and the failed repeat is said in its headline and text; a lower tier would
  need the tier's definition changed, which is the person's file. The section intros do not say how small the effects
  are; they are the README's.
  **Found on the way and done the same evening** (`big_five_review/tieru_write.py`): nine rows still read "source table
  unverified" at tier U though their tables were read on 2026-12-23. They are tier C now, each with a direction:
  six on Turley 2018, two on Kim 2022, one on Wendt 2023 (men). **Four of the Turley rows had quoted the wrong panel**
  of its Table 14, the neuroticism lines of rows that are about well-being; they quote the well-being lines now
  (new quotes in the article's note). rs149866169's mirror-letter flag is lifted on frequency. Three rows gained the
  anchor lead whose signal they sit in. Only rs7554469 (Okbay 2016, table never reached) stays tier U.
  **Not in the changelog:** that file held another seat's uncommitted lines when this was committed.

- **The seed's unchecked catalogue records, 2026-12-23: 48 of 54 are now checked, 6 are left.** Each of these
  entries came from the 2.1.2 seed as a GWAS Catalog record and was marked `quote_absent: unchecked`, because the
  per-variant results sit in supplementary tables that no route served when the rows were written. Every one
  checked so far matched its record exactly, so no number changed; what changed is that each now names the table
  it comes from, and several gained the effect allele their catalogue record never carried.

  Done: Hill 2020 (14), Turley 2018 (8), Ward 2020 (5), Bralten 2021 (2), Kichaev 2019 (3), Kim 2022 (3),
  Kim 2013 (1), Hindley 2023 (3), Day 2018 (3), Wendt 2023 (2), Ward 2018 and Abdellaoui 2019 (1 each).

  **Six are left, and five of them are one paper.** Shen 2020 (`pmid-31972866`) serves no text by any route:
  `curate fetch` returns nothing, the publisher answers 403 to curl, both repository copies answer 403, and a
  headless browser meets a Cloudflare check at the publisher and a plain 403 at each repository. Every route
  this seat knows is spent, so the file is at the point where a person with a library login may be asked for
  it; nothing is blocked meanwhile, since all five entries are further studies on rows that stand on other
  anchors.

  The sixth is rs7554469 on Okbay 2016 (`pmid-27089181`). Its life-satisfaction result is in that paper's
  Supplementary Table 7, which no route has served: the file list carries no URLs, every Springer name
  answers 403, and the accepted manuscript at an institutional repository holds the main text without that
  table. Europe PMC's archive was asked seven times over three hours, four of them twenty-five minutes apart,
  and answered 500 three times, a dropped connection once, and three times a 200 carrying
  `Failed: HTTP error code: 429` in an XML body rather than a zip. A backoff does not open it; do not spend
  another night on that route for this article. **One thing not to do**: Kim 2022's Supplementary Table 1
  prints this variant's figures, but that half of the table is a copy of the GWAS Catalog's own columns, so it
  restates the record rather than checking it.

  **The routes that made it possible**, in the curator's notes too: Springer's own host at
  `static-content.springer.com/esm/art%3A<doi>/MediaObjects/<file>`; for an Elsevier article, Crossref's
  `alternative-id` then `ars.els-cdn.com/content/image/1-s2.0-<id>-mmc1.pdf`; and Europe PMC's
  `supplementaryFiles` archive, which is slow enough that a short timeout truncates it silently.

  **Two of the seventeen looked like a misattribution, and were read out on 2026-12-23. They are not one.**
  rs4245154 and rs527528 carried a catalogue record on Bralten 2021 for "worry too long after an embarrassing
  experience", while that paper's own table prints the two variants for sociability at other probabilities. The
  paper ran a genome-wide scan of each of the four questions behind its sociability score as well as of the score,
  and the third question is the one about embarrassment; Supplementary Table 4 gives its probabilities, 3.5e-11
  for rs527528 and 8.9e-09 for rs4245154, which are the catalogue's own figures. The catalogue also holds the
  score's own record on the same paper, so the two records are two analyses, not one record on the wrong paper.
  Nothing suggests the seed misattributes records elsewhere.

  That table prints probabilities alone: no effect allele, no effect size, and the catalogue record gives the
  effect allele as unknown. So both rows now carry the result with its probability and no direction, beside a new
  entry for the sociability score, which the paper's own table does orient.

  **A second surprise, the same night**: the one record whose study named no trait named one after all. Kim 2013
  is open access at the publisher, and its Table 2 lists rs2146180 under openness, with the G version 0.31 lower
  on the openness score at 1.67e-08 in 1,089 young Korean women; it did not replicate in the paper's second
  sample. That row moved from tier U to tier C, the vocabulary lost `personality_unspecified` and its group, and
  the section merges into Openness. The module's README still carries a heritability row for the old section,
  which is the module seat's file to change (told in 654164678).

  **One finding for the module seat before any republish**: until those 6 are checked, the rows carry them
  without telling a reader, and the lead has ruled that a republish either confirms them first or says plainly,
  where those results appear, that they rest on a catalogue record nobody held against the paper.

- Done 2026-12-14 (the curator's big_five/headlines.py): **the headline names the trait** (model-reviewer 649790586,
  after Anton 649790144; 1,975 results showed a bare number): `Neuroticism · 1 G (−0.0169 each)`,
  `Neuroticism · 0 G (reference)`, direction-only `Worry · 2 A (higher)`, unverified `Wellbeing: source table
  unverified`. All 1,568 rows, 4,704 headlines; check rows passes. Next: the module seat's 3.2.2 build, then the
  reviewer's collapsed-view check and both genomes.
- Done 2026-12-13 (curator-scripts/big_five/realvalues.py): **real values in the text** (Anton, 649712820: "your two copies different/same is stupid. Can we just give real
  values?"; 649712907, of the Result label "One A, one G: in between": "bullshit, why do we have such column at
  all?"; lead 649713020; model-reviewer 649713025). Draft of five rows posted (649713052). The rewrite, all 1,568 rows:
  - the `phenotype` label (Lite's Result column) carries the value, never "in between", "no copy of", "very slightly":
    A/B rows "<trait> +0.021 vs T/T" (k copies x beta against the other homozygote; that homozygote "<trait> baseline");
    C rows with a beta in their table (Kim, Baselmans, Day, Schoeler) the same on their scale; C rows with a Z only
    (Nagel, Luciano, Baselmans 2019, Lo) "<k> <allele> copies: lower <trait>" with no number; U "Source table unverified";
  - the conclusion: the direction sentences (templates "each copy of the X version went with a very slightly ...", "The
    less common X version ... went with ...; you have ...", "... so one of each sits in between", "The study reports
    the direction ... not how large") replaced by one numeric sentence: per-copy effect on the study's scale, this
    genotype's difference from the other homozygote, P, N; the allele frequency kept; the anchor's unit unstated, said
    once; every other sentence (replicated/new, strand caution, lead-set, locus overlap, disclaimers) kept as is;
  - anchor numbers from each row's anchor study entry (effect_size, effect_allele, p_value, sample_size) and the
    frequency from the conclusion's own "on about N %" (already the table's EUR frequency);
  - check rows, check quotes, export; model-reviewer reviews a sample; module rebuilds (3.1.0's production ask
    withdrawn by the lead, 649713050).
- D14 (Anton, 2026-12-13, https://github.com/longevity-genie/desk/issues/110): the five traits stay the core; the old
  worry, loneliness and mood variants become a separate group at the lowest evidence tier their own earlier studies
  support; none is dropped. Step 1 done 2026-12-13: group `affective_legacy` (74 rows), categories set; plan to
  model-reviewer 649634243. Model-reviewer (649634481) accepted with two changes: the label "Related mood traits (earlier studies)" (done); and the
  24 seed variants with no row (72 genotype lines, the unreachable tables) mapped old-to-new: each by its source trait
  into the core or the mood section, its tier C only on direct evidence for that trait, D only on documented lack or a
  same-trait contradiction, unknown where the table is unreachable; every old result accounted for once. Then each
  affective conclusion opens as a related mood trait, and the module seat checks both rendered reports. Was: To do after coronary's text fixes: group and re-tier those rows, plan sent to
  model-reviewer first (D13). https://github.com/longevity-genie/desk/issues/111 (all 1,260 leads or the 440) still open.
- D14 change 2, mapping read 2026-12-13 (the 24 seed variants with no row, each by its source study's own table):
  - **C, table reached (8, all `affective_legacy`)**: wellbeing rs34841991, rs79520962, rs7618327 (Baselmans 2018,
    pmid-30279531, Table 1 in the text); rs238150, rs6904596, rs11827828 (Kim 2022, pmid-35589828, Suppl. Table 3,
    European meta; rs238150's pair there is T/C, not the seed's A/T); loneliness rs773020 (Abdellaoui 2019,
    pmid-31518406, its table; Day 2018 pmid-29970889 Suppl. Data 1 as a second study), rs72833342 (Schoeler 2023,
    pmid-37106081, Suppl. Table 4, weighted GWA P 3.28e-8; standard GWA P 1.8e-4).
  - **Unknown, table not reachable (16)**: wellbeing, Turley 2018 MTAG (supplement served nowhere) rs148466862,
    rs7218235, rs34761973, rs149866169, rs114658852, rs1400867, rs6124977; Kim 2022 cross-ancestry (main text abstract
    only) rs7128071, rs4269101; Okbay 2016 rs7554469 (supplement not scriptable) -> `affective_legacy`. Extraversion,
    Lo 2017 Table 1 (not in the cached text, supplement inventory not determinable) rs1426371, rs6481128, rs57590327,
    rs2164273; neuroticism, Wendt 2023 (abstract) rs4484649 (the anchor lists it in two neuroticism lead sets,
    rs6982308 and rs13270267, `in_lead_set:`); "personality dimensions", Kim HN 2013 (no supplement found) rs2146180
    -> `legacy`. The anchor also lists rs7218235 (neuroticism, rs12938775) and rs114658852 (extraversion, rs682026) in
    lead sets of other traits: noted, not evidence for wellbeing.
  - No D: no reached table contradicts any of them, and no same-trait null was found.
  - The 8 C rows landed (92ac40d), accepted by model-reviewer (649641312).
  - Pilot U row rs6124977 written; check rows, check quotes and export pass (U in the mood section, no direction). The plugin's 0.9 compiler refuses the spec's 0.11 literature column, so the strict build and Lite display go to the module seat. Then the other 15 (d14u.py; rs1426371 also has a Nagel 2018 worry record in the Catalog, P 2e-8, to read in Nagel's cached supplement).
  - Lo 2017's full text fetched 2026-12-13: Table 1 checks the four extraversion variants (rs1426371, rs57590327, rs2164273, rs6481128), now tier C in the core; rs1426371 keeps Nagel 2018's worry result (S26, P 1.6e-8) as a further study. REQUIREMENTS' C line widened to the five traits. 12 left for U (the pilot rs6124977 and 11 more).
  - Done 2026-12-13: the pilot passed (module 649673955: 3.1.0-pilot strict, both genomes, U badge and headline, neutral); the other 11 written (model-reviewer 649674154). Every seed rsid has a row. Next: the module builds 3.1.0 and checks both reports reconcile all 24 once; model-reviewer reviews.
  - The unknowns as tier `U` (plan) (model-reviewer 649641312): `U` defined in vocab.yaml (tiers, neutral_tiers,
    priority low) and REQUIREMENTS' tier table; reader text "Source table unverified"; the tier cites the actual GWAS
    Catalog record (a `db-gwas-catalog-<release>` note), the study `quote_absent: unchecked`, the missing table recorded
    in the row; no effect values, no directional headline, no genotype prediction; rs2146180's trait left unspecified;
    rs4269101 never given a G effect from A/T. A row with no valid tier cite is held. **Pilot one real U row** through
    check rows, check quotes, export, strict build and the Lite display (U visible, distinct from D, in its section)
    before the other 15; a reader refusing U goes verbatim to the lead, the status pending. Then all 24 reconciled
    once in both reports (module seat), and model-reviewer told.
- With D14 (module 649633860): seed lines rs4269101 (3:18722051, alts A,C,G) and rs238150 (20:49235382, alts A,C) are
  written A/T; both open genomes carry T/G or T/C there, so their calls get no text. Read the alleles from the source
  when these lines get rows.
1. Done 2026-11-30: read the new anchor at full text and its supplement: Schwaba et al. 2026, Nature, PMID 42686911 (PMC13589609;
   queued by the scout, a34a3cb): 46 cohorts, 611k to 1.14M people, 1,260 lead variants (824 novel), within-family
   GWAS. Title-check the PMID first.
2. Done (6eb0dfe): draft REQUIREMENTS.md from it: what the module reports, the inclusion rule (its lead-variant table), tiers, what
   becomes of the 330 seed variants (kept where the new GWAS supports them, re-tiered or dropped otherwise).
3. Done (49af91a): vocab.yaml.
4. Rows, the 39 legacy variants that are anchor leads or in a lead's independent set first. The 10 that are leads
   themselves are in (all neuroticism, tier A, kept; the seed's alleles were wrong for rs7502590 and rs7025144 and
   its orientation for rs75614054). The 29 inside a lead's independent set: the anchor prints no effect of their
   own, so each keeps its earlier GWAS at tier C and names the lead by `in_lead_set:` (vocab and REQUIREMENTS, this
   batch). Verdicts are `re-tiered` with `previous_tier: none` (the lead, ca88515). 11 done from Nagel 2018 (pmid-29942085, Supplementary Table 2; the seed's "betas" are its Z column; three
   more seed genotype sets on the wrong alternate, fixed from Ensembl 116). Next: the 9 from Nagel's item-level
   paper (pmid-29500382: worry, mood swings, loneliness; full text cached, its Supplementary Data to find), 5 from
   Luciano 2018 (pmid-29255261, Supplementary Table 6): 4 done, plus Luciano as a second study on rs7107356 and
   on three batch-1 leads. Baselmans 2019 (pmid-30643256, Suppl. Tables 6-7): 3 done (one positive affect, trait wellbeing), plus a second study on rs7830939 and rs6982308. Nagel's item-level GWAS (pmid-29500382, Suppl. Data 6, 8, 11, 17): 8 done (mood swings 4, worry 2, loneliness 1, sum-score 1). The 3 left wait: rs114658852 and rs7218235 rest on Turley 2018 (MTAG, pmid-29292387), whose supplement no
   source serves now (Europe PMC empty, PMC 404) and whose main text does not name them; rs4484649 on Wendt 2023
   (pmid-36244801), abstract only. They stay seed rows until a table is reachable.
   Then the Replicated leads (tier A): 424 rows written from the anchor alone (one row per rsid, its smallest-P
   Replicated trait; a second trait it leads is a second anchor study and `locus_overlap:`), gene from Ensembl VEP
   116 (REQUIREMENTS' gene rule), nine strand-ambiguous pairs placed by the GRCh38 record. rs8189402 held: the
   anchor's A/C is not the GRCh38 record's T/A/G (likely the other strand). Verdict `added` (1055cf7). Codex
   reviewed a sample of 40: no number wrong; fixed "typical" and "as most people do" (a chromosome frequency does
   not say that), and strand-ambiguous rows now say their orientation is unconfirmed (flag `strand_unconfirmed`,
   REQUIREMENTS' drop rule amended), 11 rows.
   Then the Novel leads (tier B): 815 rows the same way (3 AFR-like, 3 multi-trait, 34 strand-ambiguous); every
   allele pair is in the GRCh38 record on a primary chromosome (rsid-matched: the anchor's IDs are GRCh37), none
   held, every one has a VEP gene. Codex reviewed a sample of 40: no number wrong. Fixed in tiers A and B: the
   reason no longer says Novel means significant "in the anchor alone" (q2: outside the 250 kb locus of, or
   LD-independent of, past hits; two leads are in LD with a past hit further away); AFR-like rows say their study's
   people had African-like genomes; strand-ambiguous rows' text warns the reader's file may name the two versions
   the other way round (and the db note no longer says the record places the allele); the common homozygote's
   headline names the less common allele. Scope and size went to the desk (#110, #111), defaults in force.
   Then the legacy variants outside the anchor's lead sets: 198 rows at tier C, each resting on the first
   genome-wide significant result among Nagel 2018 (Tables 2, 26), Luciano 2018 (Table 6), Nagel item-level
   (Data 6, 8, 11, 17) and Baselmans 2019 (Tables 4-7); the other tables' results kept as further studies, a seed
   record no table holds kept unchecked. Codex reviewed 30, then re-checked 16 after the fixes: no number wrong.
   Fixed: no "very slightly" (a Z or an unscaled beta gives no size); cohort overlap said as UK Biobank and 23andMe
   shared, not all cohorts nested (the two notes' intros too); UK Biobank-only SNPs said so, with their own N; the
   worry cluster a different analysis from the worry item; C/G pairs near 0.5 flagged; the common allele named
   where Baselmans gives a frequency; positive affect not broadened; seed values traced to the analysis that
   prints them. The 26 in-lead-set rows regenerated with the same wording.
   Then 39 of the 41 whose seed genotypes were on a pair the table did not test: every site multi-allelic in Ensembl
   116 with both pairs, so the rows take the table's pair (db-ensembl-116, the last reading); Codex reviewed 10: no
   strand flip explains the seed's pairs. Where the record also holds the other-strand reading, or the pair is A/T
   or C/G, the row is `strand_unconfirmed` (18; REQUIREMENTS and vocab amended).
   Then 18 more, once 15 cited papers had title-checked notes (records unchecked). Codex reviewed 15: tier C holds.
   Fixed across the generator's rows: the anchor's Table S33 lists 10 of them as independent significant neuroticism
   SNPs (mapped to genes, no effect, no lead), now said in the text and cited; unchecked records keep the seed's
   phenotype label, accession and allele; Luciano's UK Biobank discovery beta named where it is the seed's value.
   24 left: 20 with no genome-wide significant result in a cached table (well-being and loneliness GWAS, mostly;
   rs114658852 among them); rs4484649, rs7218235 (lead sets, tables unreachable); rs2164273 and rs1426371 (Lo 2017
   Table 1, extraversion: a trait question for REQUIREMENTS) wait for that table. rs7829975 and rs12682352 now in, citing Ward 2017 and Smith 2016's own tables (Codex reviewed
   both). On that review, every strand-unconfirmed row's homozygote headline now says "possibly" (71 rows, all tiers).
   Then 13 more on Nagel item-level Supplementary Data 15 (worrying too long after an embarrassing experience, now
   cached), which also checks about 40 rows' seed records. On Codex's review, every row resting on a single yes/no item
   (mood swings, worrier, loneliness, embarrassment worry) now says it was a higher or lower chance of answering yes.
5. After each batch: a second model's review of the new rows (Anton: ChatGPT 6.2 sol). Batch 1 reviewed by Codex
   (it named itself GPT-6; the relay ran Codex's default model): every allele, beta, P, direction and tier matched
   Table S9. Fixed: the seed's "z statistic" was an inference, now not claimed; headlines name the allele and compare
   with the common version; the Ensembl lookups cited (db-ensembl-116); "Replicated" explained as reported before
   in overlapping cohorts. Open: the earlier GWAS (Nagel 2018 x2, Luciano 2018, Baselmans 2019) go into each lead
   row's studies, and the affective rows' own results with them, once their notes are read; `kept` is the nearest
   verdict for a seed row that had no tier (asked of the lead; now `re-tiered` from `none`, ca88515).
   Batch 2 (the 26 tier C rows) reviewed by Codex: every allele, sign, P, N and all 48 `in_lead_set:` flags matched.
   Fixed: the rows had not entered a commit (`commit --only` on a directory skips new files; now `git add` first);
   the text compares the two versions where the source does not say which allele is common (REQUIREMENTS amended);
   the seed's other studies kept (read where found, else `unchecked`) so the export drops none; Baselmans'
   independence `unknown`; rs1002655's strand note and rs11090045's seed value corrected.

## Next (after 3.0.0, from the module seat's run on the two open genomes, 644652306)

1. Done (2026-11-30): rs7720482 dropped; the anchor's ID puts it on chromosome 1 (1:61738636), Ensembl 116 maps the rsID to chromosome 5. Every other anchor row's chromosome matches.
2. Done: rs6982308 and rs1002655 carry the caution and "possibly" (rows.py, rows2.py).
3. Done: tier A rows say reported before with shared participants, tier B rows say new (genA, genB, rows.py).
4. The 24 seed lines keep 2.1.2's text (sex-specific results shown to anyone, no "Not a diagnosis", no strand
   caution): either rows for them at C or D, or the export's seed lines carry a minimal corrected text (ask the lead).
5. Done: a row leading two traits names the second in its text.
6. Done: at 45-50 % the text says "slightly less common" and "slightly more common"; inferred-reference genotypes (no call in the file) are
   the app's wording, reported to just-dna-lite by the module seat.

## Done
- 2026-12-15, from just-dna-lite's V6 run against the PGS Catalog: rs1400867 moved from U to C, its source table now read
  (Turley 2018 Supplementary Table 14, A raises subjective well-being, the seed's allele confirmed). The strand caution of 11
  rows at sites with all four bases no longer says a non-palindromic pair "reads the same on either strand": it says the
  site also carries the other strand's pair.
- 2026-12-26, the hold of 3.2.16 (the curator's holds1226/bigfive.py): loneliness's common-spot share from Day 2018 and Abdellaoui 2019;
  rs1150752, rs62551639, rs72765272, rs2282040, rs12524535 and rs28510415 say how common the counted version is; the mood, wellbeing,
  worry and loneliness texts no longer read the 2026 study's silence as evidence; its size per trait for extraversion and openness.
  Left: worry's own share (a supplementary figure of Nagel 2018) and wellbeing's (Baselmans 2018, Okbay 2016).

## For the README: how common is it (written 2026-12-26, for the module seat)

Every figure is quoted in its paper's note in `corpus/`. A questionnaire score is something everyone has, so only loneliness has a share. No row for: Agreeableness; Conscientiousness; Extraversion; Mood instability; Neuroticism; Openness; Wellbeing; Worry.
Nothing may multiply a percentage by an odds ratio (docs/ROADMAP.md, the item on this table).

| Report section | How common | Population | Source |
|---|---|---|---|
| Loneliness | about 3 in 100 adults under 60 in northern Europe and 8 to 10 in eastern Europe; from age 60 about 5 and 21 | national surveys in Europe, one question on loneliness | PMID 35140066 |

## For the README: a heritability figure that replaces "not yet found" (written 2026-12-26, for the module seat)

`check rows` fails on this line until the README follows.

| Report section | Genes overall | Who was studied | Source |
|---|---|---|---|
| Mood instability | about 31 % (27 to 35 %), on a scale of quick, strong shifts of mood | 5,533 twins and 1,202 brothers and sisters, three countries | PMID 20695804 |

Worry stays "not yet found": a PubMed search on 2026-12-26 for twin studies of worry found one review, which gives none for worry itself (PMID 28867940).
Wellbeing already has both its figures (PMID 25715755), so that point of the list above is closed.

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported, never how large its effect is. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| A | A main result of the largest study of personality, and marked there as seen before in earlier work. |
| B | A main result of the largest study of personality, and new there. |
| C | Found at the strict standard in an earlier, smaller study of the same or a closely related trait, and not a main result of the largest study. |
| D | Contradicted by the largest study, or never found at the strict standard that large studies use. No result in this module has this letter yet. |
| U | Not checked: the earlier study's own table could not be reached, so the report shows no direction for this spot. |
