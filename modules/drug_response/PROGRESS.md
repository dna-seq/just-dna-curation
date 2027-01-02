# Drug response: curation progress

The curator's order of work for this module, and why that order.

## Next

- **Requirements first.** Anton, 20 Dec (652996251): "can you put them under curation and have a topic on them ... It is ok to fork them with other name". The lead's brief (652996569): one module named drug_response from the twelve ClawBio panels other than SLCO1B1; no "test" in any name; compare with production pharmgkb 1.0.3 so no drug is answered twice; CPIC and PharmGKB as the evidence; a gene the chip did not read fully shows as unknown, as statin_response does.
- **First release: clopidogrel and CYP2C19** (the model-reviewer's plan review, 652996398). One question: what this test can say about clopidogrel, and what to discuss with a prescriber. Check the full CPIC allele definitions before reading anything into a default *1 call: the panel README names four scope SNPs, but haplotypes.csv defines its alleles over five distinct sites (rs4244285, rs4986893, rs28399504, rs12248560, and rs3758581 G for *1), and it can call *1, *2, *3, *4 and *17 only (model-reviewer 653046163).
- Then, in order of how much each adds: CYP2D6 (codeine, tamoxifen, antidepressants), CYP2C9 with VKORC1 (warfarin), TPMT and NUDT15 (thiopurines), DPYD (fluorouracil), CYP3A5 (tacrolimus).
- Statin advice stays in statin_response; SLCO1B1 is not curated here.

## What the twelve panels carry (pulled 2026-12-20, `curate pull`; counts re-read from the CSVs, model-reviewer 653019459)

| Panel | Diplotype lines | ClinPGx variant rows |
|---|---|---|
| CYP2D6 | 263 | — |
| CYP2C19 | 188 | — |
| CYP2C9 | 48 | 3 |
| CYP3A5 | 20 | — |
| TPMT | 15 | 3 |
| CYP2B6 | 12 | 9 |
| UGT1A1 | 12 | — |
| NUDT15 | 6 | 9 |
| MTHFR | — | 33 |
| DPYD | — | 30 |
| VKORC1 | — | 15 |
| CYP1A2 | — | 6 |

Four panels carry both kinds (CYP2C9, TPMT, CYP2B6, NUDT15), four diplotypes only (CYP2D6, CYP2C19, CYP3A5, UGT1A1),
four variant rows only (MTHFR, DPYD, VKORC1, CYP1A2). No panel carries studies. An earlier note in this file called
eight of them "tables only", which was wrong for the four that carry both.
Each panel's own tables are kept under `panels/<gene>/` as source material; they are not this module's spec.

## Overlap with production just-dna-seq/pharmgkb 1.0.3 (read from the registry, 2026-12-20)

That module holds 1,531 ClinPGx annotation rows over 35 genes. Six of the twelve panel genes appear in it by name:
**CYP2B6, DPYD, MTHFR, NUDT15, UGT1A1, VKORC1**; three of those six also carry diplotype lines here (CYP2B6, NUDT15,
UGT1A1). Six panel genes are absent from it: **CYP2C19, CYP2C9, CYP2D6, CYP3A5, TPMT, CYP1A2**.

**A shared gene is not a repeated answer** (model-reviewer 653019459). Two rows duplicate only when the same drug, the
same clinical context and the same claim are stated twice. Nothing here is settled by the gene list: before any row,
each candidate is compared with pharmgkb's rows on drug, context and claim, and the comparison is written in the row's
reason. The gene list only says where a duplicate is possible at all.

Where this module adds what a per-site row cannot: a two-copy (diplotype) result and what it means for a named drug.
That holds for all eight diplotype panels, including the three whose gene pharmgkb also names.

### The comparison itself, run drug by drug (2026-12-20)

pharmgkb 1.0.3's authored table was downloaded and every drug named in it matched against every drug named in the
twelve panels. Same drug **and** same gene, so a duplicate is possible and must be settled before any row:

| Panel | Drug | pharmgkb's gene for it |
|---|---|---|
| CYP2B6 | efavirenz | CYP2B6 |
| DPYD | fluorouracil, capecitabine | DPYD |
| MTHFR | methotrexate | MTHFR (also ATIC, SLC19A1) |
| NUDT15 | azathioprine, mercaptopurine | NUDT15 |
| VKORC1 | warfarin | VKORC1 (also CYP4F2) |

Same drug, different gene, so no duplicate, but worth naming in the row's reason so a reader meeting the drug twice
knows why: CYP2C19 clopidogrel against pharmgkb's CES1 rs71647871 (six rows, evidence 2B, on how fast the body
hydrolyses clopidogrel rather than how it is activated); CYP3A5 tacrolimus against pharmgkb's CYP3A4; TPMT
mercaptopurine against pharmgkb's NUDT15.

No overlap of any kind: CYP1A2, CYP2C9, CYP2D6, UGT1A1 (pharmgkb names UGT1A1 but for other drugs).

**The first release is clear.** pharmgkb 1.0.3 holds **no CYP2C19 row at all**, and its only clopidogrel rows are the
six CES1 ones above: a different gene and a different claim. So the clopidogrel–CYP2C19 rows repeat nothing in
production, and each row's reason says so in those terms.

## Acid blockers and the two antidepressants are rows (2026-12-27)

For Anton's request for specific advice (655298484): 126 rows, the 21 CYP2C19 pairs for each of omeprazole,
lansoprazole, pantoprazole, dexlansoprazole, citalopram and escitalopram, one clinical setting each (`any_use`,
exported as the panel's `general`), since both guidelines give one recommendation per phenotype. The 90 pairs the
panel holds are `kept`: its phenotypes and strengths match CPIC's Table 2 (2020, pmid-32770672) and Table 3a (2023,
pmid-37032427) line for line. The 36 pairs with *38 are `added`, as clopidogrel's are. `release_drugs` names all
seven drugs; the phenotypes' `says` lines now name the enzyme's work, which holds both for a drug it switches on and
for one it breaks down. The two new sections need their heritability lines in the README, which is the module seat's
(asked 2026-12-27); until then `curate export` refuses. A trial export with those two lines wrote 126 new lines.

Corrected 2026-12-27 after the model-reviewer's reading (655418887): the first version of these rows cited each guideline's
phenotype definitions table for the advice and the strength, because the script took the first table line starting with the
phenotype's name. The dosing rows of Table 2 (q13 to q17 of pmid-32770672) and Table 3a (q10 to q14 of pmid-37032427) are now
quoted and carry those claims; the definitions are cited by `phenotype_call` alone. Script `curator-scripts/drugs/fixq.py`.

## Thiopurines, TPMT only (2026-12-27)

45 rows, the 15 TPMT pairs for mercaptopurine, azathioprine and thioguanine, from CPIC's 2018 guideline
(corpus/pmid-30447069.md, 26 quotes: Table 1's six phenotype assignments, the two dosing tables' names, and the
eighteen dosing cells with their grades). The panel names no drug for TPMT or NUDT15, so every answer is `added` and
written from the guideline. Script `curator-scripts/drugs/thio_notes.py` and `thio_rows.py`.

**NUDT15 is released beside TPMT (2026-12-27, afternoon).** The retired name `*2` is declared in
`panel_additions/UNDEFINABLE.csv` (`source_defines_none`: CPIC's definition record for it carries no defining place,
and `*3` now covers its insertion; read from CPIC's interface the same day). `check rows` fails without that line
and passes with it. Nine rows stand: `*1/*1`, `*1/*3`, `*3/*3` for the three drugs. The nine for pairs naming `*2`
were not kept, since no genome can be matched to them; a person carrying what was `*2` reads here as `*3`, which has
the same function. Each gene's text now names the other's result in the same section (`curator-scripts/drugs/
nudt_release.py`). **`thio_rows.py --write` is not safe to rerun for TPMT**: it rewrites the 45 TPMT rows without
their later sentences; restore them from git if it is run. What follows is the state before that.

**NUDT15's 18 rows are written and held back.** Releasing a thiopurine makes NUDT15 a used gene, and `check panel`
then fails on the four seed pairs naming `*2`, which no authority defines any more (it became a sub-allele of `*3`;
panel_additions/SOURCES.md). Rerun `thio_rows.py --write` once that is settled; the rows pass every other check.

## DPYD: six rows written 2026-12-30, waiting for review

Three places of the gene, each for fluorouracil and for capecitabine: rs3918290 (c.1905+1G>A) and rs55886062 (c.1679T>G),
which leave no working enzyme, and rs67376798 (c.2846A>T), which leaves a weaker one. Each row has three results, read at
its place alone with the other copy taken as working. The advice is CPIC's for the score that gives: the label's dose with
no change, half the starting dose with one copy, and avoiding both medicines with two copies of a no-function change.

**The section below was wrong on one point.** It says no newer update of the 2017 guideline exists. No newer paper exists,
but CPIC's database, read 2026-12-30 (`db-cpic-2026-12-30`), advises half the starting dose for one copy of c.2846A>T, where
the paper printed 25% to 50%, and says that two copies of it may need more than half. The rows follow the database and say
what the paper printed.

Every conclusion says that its result is for its place alone and that a change at another place lowers activity further;
the model-reviewer reads for that before release. The level 1A and the annotation number on each call are the seed's own
toxicity line, carried and not graded here. Both medicines stand in `waiting_drugs`. The module's README needs a
heritability line for the new section, which is the module seat's.

## DPYD, read 2026-12-27 and not written: the module has no variant table

DPYD is answered per place in the gene, and `spec/` holds only the three panel tables, so `seed/` has nothing for a
variant row to export against: the spec must gain `pharm_variants.csv` and the seed grow with `curate seed --add`,
which is the module seat's (asked 2026-12-27). What our rows would add over production pharmgkb 1.0.3, which holds
all three places for both fluorouracil and capecitabine at evidence level 1A from the same annotations, is the dose
step alone: pharmgkb says "increased risk and increased severity of drug toxicity", CPIC's 2017 guideline (cached as
pmid-29152729; no newer update exists, searched 2026-12-27) says half the starting dose for one changed copy and
avoid the drug for two.

Next by what each adds: DPYD (fluorouracil, capecitabine) and TPMT with NUDT15 (thiopurines), each first compared
with pharmgkb 1.0.3's rows on the same drug and gene; then CYP2D6, CYP2C9 with VKORC1, CYP3A5.

## The format landed; the fifteen clopidogrel rows are written

The blocker recorded here on 2026-12-20 is gone. The lead landed the diplotype row on main (1d5b5c8f, 7936acca):
`curate check rows` reads a row keyed on a gene, an allele pair and a clinical context; `curate seed` takes a panel
spec's `diplotypes.csv`, `haplotypes.csv` and `allele_function.csv`; `curate export` writes one `diplotypes.csv` line
per context and carries the other two tables byte for byte. `docs/FORMATS.md` holds the shape.

All fifteen CYP2C19 clopidogrel pairs are now rows, three contexts each, forty-five exported lines: the five
phenotypes CPIC calls over the five alleles the panel reads. Every strength matches the panel line for line — strong
for all three indications only at `*1/*1`; strong, none, moderate for every intermediate pair; strong, moderate,
moderate for every poor one; and strong, none, none for the two increased-function pairs. `curate check rows
drug_response` passes on all fifteen (92 checks), and the note's nineteen quotes are all located verbatim.

Two of the lead's corrections are kept, and both were right. `phenotype_call.phenotype` holds the CPIC term, not the
reader's headline: it exports to the panel's phenotype column, and the plain words belong in each context's headline.
And with a seed in place `verdict: added` is wrong for a pair the panel already holds, so all fifteen read `kept`.

What still waits on the module seat: `drug_response` has no `spec/` yet, so `curate seed` and `curate export` cannot
run here. The rows are checked but not exported.

## Done

- 2026-12-20: the twelve panels pulled from the polygon and inventoried; overlap with pharmgkb 1.0.3 read from the registry.
- 2026-12-20: the diplotype-to-phenotype mapping confirmed complete in the panel itself — fifteen allele pairs over
  five callable alleles, each already carrying its phenotype, and clopidogrel's forty-five lines being those fifteen
  across three clinical contexts. Nothing had to be derived; the panel states it.
- 2026-12-20: the pharmgkb overlap run drug by drug against the downloaded table, not by gene name alone. The first
  release is clear of it; five same-drug same-gene pairs are named above for the releases that reach them.
- 2026-12-20: the CPIC clopidogrel guideline read in full and noted (corpus/pmid-35034351.md, 15 quotes, all located
  verbatim). It settles the three indications, confirms the panel's forty-five lines are faithful to its two tables,
  and gives the guideline's own sentences for the ten rows that carry no recommendation — the guideline declined,
  rather than this module failing to find its advice. It also states why a reduced result means less effect and not
  more, and that raising the dose is not an answer to one.
- 2026-12-20: the first release's row text drafted whole (`drafts/cyp2c19_clopidogrel.md`): five headlines and
  fifteen conclusions, five results across three indications, each read from the guideline note. Format-independent,
  so it is ready for whatever row shape lands.
- 2026-12-20: the format gap found and filed to the lead — the rows cannot be written until the row format can key on
  an allele pair.

## CYP2D6: the three opioids are rows (2026-12-27)

Codeine, tramadol and hydrocodone, 63 rows over the panel's 21 pairs, from CPIC's 2021 opioid guideline
(corpus/pmid-33387367.md, 27 quotes, full text). Every strength matches the panel's own line; the plan went to the
model-reviewer first (655475007). Scripts `curator-scripts/drugs2d6/opioid_notes.py`, `opioid_rows.py`.

- **The panel cannot count the gene's copies**, so no ordinary result is an all-clear: the codeine and tramadol
  texts for a normal result say that extra working copies are not seen, and that the guideline tells such people to
  avoid the drug. Every text names the limit.
- **The `*41` version's activity value differs between this guideline's examples and CPIC's later tables**; for every
  pair the panel reads the phenotype is the same under either (asserted in `opioid_rows.py`), so rows state no score.
- `check rows` fails on the README alone until the module seat adds the heritability line for the section
  "Codeine, tramadol and hydrocodone: how your body switches them on".

Next for this gene, each from its own guideline, all fetched as full text: tamoxifen (pmid-29385237), paroxetine and
venlafaxine (pmid-37032427, in the corpus), nortriptyline and desipramine (pmid-27997040), atomoxetine
(pmid-30801677), metoprolol (pmid-38951961).

## CYP2D6: tamoxifen, and the reviewer's wording for every CYP2D6 text (2026-12-27)

- **Tamoxifen is 21 rows**, from CPIC's 2018 guideline (corpus/pmid-29385237.md, 14 quotes) and CPIC's database read the
  same day (corpus/db-cpic-2026-12-27.md). Scripts `curator-scripts/drugs2d6/tam_notes.py`, `tam_rows.py`, `cpic_db.py`,
  `common.py`.
- **Four of the panel's tamoxifen lines carry the wrong grade, and four of its nortriptyline lines do too.** CPIC keys
  these two drugs on the activity score, not on the phenotype's name: at a score of 1.0 (`*1/*4`, `*1/*6`, `*2/*4`,
  `*2/*6`) the grade is optional in the paper's Table 2 and in CPIC's database, and the frozen seed says moderate. The
  rows follow the guideline; the tier is A under either grade. The other eight CYP2D6 drugs of the panel were compared
  line by line with CPIC's database and agree. Told to the lead and the module seat for the upstream drafter.
- **The model-reviewer's wording (655476269) is in all 84 CYP2D6 rows**: the text says what the markers match or fit,
  then that the test cannot count copies or see all rearranged versions and needs confirming, before any dose language;
  a pair of two identical versions is read conditionally; no text says that a missing copy means less enzyme. An
  ordinary result's headline says "copies not counted".
- `check rows` fails on the README alone until the module seat adds the heritability line for "Tamoxifen: how well your
  body switches it on".
- **The tamoxifen section is named by its scope** (the model-reviewer, 655478675): "Tamoxifen after surgery for early
  oestrogen-sensitive breast cancer", so the use the guideline covers stands above the comparison. The README's
  heritability line takes this name, not the earlier "Tamoxifen: how well your body switches it on".

## CYP2D6: nortriptyline and desipramine (2026-12-27)

- **42 rows over the panel's 21 pairs**, from CPIC's 2016 tricyclic guideline (corpus/pmid-27997040.md, 20 quotes, full
  text) and CPIC's database (corpus/db-cpic-2026-12-27.md). Scripts `curator-scripts/drugs2d6/tca_notes.py`,
  `tca_rows.py`. Plan sent to the model-reviewer before the rows (655479490).
- **Every text opens with the scope**: the guideline's table applies where the drug is started at the higher doses used
  for conditions such as depression (its footnote b, quoted). The section is named "Nortriptyline and desipramine at
  the doses used for depression".
- **The 2016 paper used the older scoring**, in which a score of 1.0 and a pair of two reduced versions were normal
  metabolizers. Phenotypes here follow today's scoring, as the panel's do, and the grade follows CPIC's database by
  score. For nortriptyline at 1.0 (`*1/*4`, `*1/*6`, `*2/*4`, `*2/*6`) that is optional where the frozen seed says
  moderate; the text says the pair was counted as normal in 2016. Desipramine's lines agree with the seed: optional for
  every reduced result, because the advice is carried over from amitriptyline and nortriptyline.
- **The model-reviewer's wording (655479754)**: headlines "clearance uncertain without copy count", "may leave your
  body slowly", "may accumulate in your body"; the side-effect risk is in the text below. An ordinary result's text
  says that extra working copies, if a copy-counting test showed them, would clear the drug faster, and that the
  guideline prefers another medicine for that confirmed result. Monitoring is said as the prescriber checking the
  amount of the medicine in the blood.
- `check rows` fails on the README alone until the module seat adds the heritability line for the new section.

- **Ultrarapid metabolism is not "extra working copies"** (the model-reviewer, 655481797): `*2x2/*10` has an extra copy and
  counts as normal. Study labels in every CYP2D6 row name ultrarapid metabolism, and an ordinary text says "Extra
  copies can matter, depending on which version you carry", with the alternative tied to what a fuller test predicts.

## CYP2D6: paroxetine and venlafaxine (2026-12-27)

- **42 rows over the panel's 21 pairs**, from CPIC's 2023 antidepressant guideline (corpus/pmid-37032427.md, its third
  reading, quotes q15 to q35) and CPIC's database (corpus/db-cpic-2026-12-27.md, second reading, q31 to q48). The
  panel's lines agree with the database at every score, so every row is `kept` and no grade is corrected. Scripts
  `curator-scripts/drugs2d6/pv_notes.py`, `pv_rows.py`, `cpic_db2.py`. Plan to the model-reviewer in 655481734.
- **Paroxetine blocks its own enzyme**; every paroxetine text says so, since it limits what any result predicts, and
  the intermediate advice is optional for that reason.
- **Venlafaxine with an intermediate result is strength `none`, tier B**: the guideline recommends no action for lack of
  evidence, and CPIC's record lists the pair at ClinPGx level 1A (db note q48). The text says the guideline declined,
  not that the result makes no difference.
- `check rows` fails on the README alone until the module seat adds heritability lines for the two new sections.

## CYP2D6: atomoxetine (2026-12-27)

- **21 rows over the panel's 21 pairs, each with two contexts**, adults and children, from CPIC's 2019 guideline
  (corpus/pmid-30801677.md, 37 quotes, full text) and CPIC's database (corpus/db-cpic-2026-12-27.md, third reading,
  q49 to q67). Scripts `curator-scripts/drugs2d6/atx_notes.py`, `atx_rows.py`, `cpic_db3.py`. Plan to the
  model-reviewer in 655486184, its answer 655486574.
- **Four pairs carry different advice than the panel's lines** (`*1/*4`, `*1/*6`, `*2/*4`, `*2/*6`, a score of 1.0):
  the panel keys the advice on the phenotype's name and gives them the slow start; the guideline and the database give
  a score of 1.0 without `*10` the ordinary start. The grades agree everywhere: moderate, and strong for a poor result
  in children. Such a row's tier is the children's and each text states its own grade.
- **`*41/*41` moved between the paper and today**: 1.0 without `*10` in 2019 (ordinary steps), 0.5 now (slower steps,
  as the database and the panel have it). The row's reason says so.
- **The direction is two-sided and the texts say both sides**: slower clearance brings more side effects and more
  improvement; an ordinary result responds less often than a poor one. No text calls a result good or bad.
- **No dose figure in a reader's text**: the steps are said in words, the figures stay in the quoted table lines. A
  blood-level check comes before any increase for a child who clears the drug slowly (the model-reviewer).
- **Headline at a score of 1.0 is "Atomoxetine may clear somewhat more slowly"**: the reviewer's own wording has
  seven words and `check rows` holds a headline to six.
- New in `vocab.yaml`: the contexts `adults` and `children` (exported as the panel's "adults" and "pediatrics"), the
  group `atomoxetine_cpic`, the drug in `release_drugs`.
- Not read: the Dutch working group's advice on atomoxetine. If it differs from CPIC's, the texts must say so, as
  venlafaxine's do.
- `check rows` fails on the README alone until the module seat adds the heritability line for the new section.

Next for this gene: metoprolol (pmid-38951961). Before it: the thiopurine texts against CPIC's updated guideline
(the model-reviewer, 655485420).

## Thiopurines rewritten from the 2025 guideline (2026-12-27)

All 54 rows, 45 for TPMT and 9 for NUDT15, now give CPIC's 2025 advice, which is set by both genes together
(corpus/pmid-41618934.md, read whole; its 2026 correction, corpus/pmid-42050374.md, changes the phenotype table only
and touches no pair of this panel; CPIC's database lines by both genes are q68 to q125 of
corpus/db-cpic-2026-12-27.md). The model-reviewer held the 2018 texts (655485420), passed the dosing advice on all 54
rows (655492825) and passed the wording (655493634). It checks the grades in context once a cohort report exists.

- A row is one gene's pair and cannot see the other gene, so each text gives the advice for every result the other
  gene can have: missing (named first, never taken as ordinary), ordinary, one non-working copy, two.
- The grade a row carries is the database's for that gene's result with the other unassigned. Where the grade moves
  with the other gene, the text keeps each grade beside its condition: azathioprine is moderate where both genes have
  one non-working copy, thioguanine is moderate wherever a gene has one and neither has two.
- Headlines are "<Medicine>, usual / reduced / little or no <gene> activity".
- Azathioprine's advice covers conditions that are not cancers, thioguanine's covers cancers, mercaptopurine's both.
- Grades as exported: mercaptopurine and azathioprine strong on all 18 pairs each; thioguanine moderate on 5 pairs
  (the four TPMT and one NUDT15 pair with one non-working copy) and strong on 13.
- For the module seat: the README still names the 2018 guideline for this section (its drug paragraph, its table row,
  its count of strong and moderate answers, and its list of sources).

Next for CYP2D6: metoprolol (pmid-38951961).

## CYP2D6: metoprolol (2026-12-27)

- **21 rows over the panel's 21 pairs, one context**, from CPIC's 2024 beta-blocker guideline (corpus/pmid-38951961.md,
  36 quotes, full text read whole) and CPIC's database (corpus/db-cpic-2026-12-27.md, fifth reading, q126 to q137).
  The panel's lines agree with the database at every score in phenotype, grade and advice, so every row is `kept`:
  7 normal pairs (strong, usual start), 11 intermediate (moderate, usual start), 3 poor (moderate: lowest starting
  dose, a careful rise, a closer watch for a slow heartbeat, or another beta-blocker). Scripts
  `curator-scripts/met/notes.py`, `db5.py`, `nl_note.py`, `rows.py`. Plan to the model-reviewer in 655495898, its
  answer 655496152.
- **An intermediate result is neutral, a poor one risk** (the model-reviewer): the guideline advises the usual start
  for an intermediate result despite the higher drug level and names no harm.
- **The Dutch advice is stated beside CPIC's, as conditional steps and not as a disagreement.** It is read from the
  abstract of NCBI's Medical Genetics Summaries chapter (corpus/pmid-28520381.md), a third party's summary, and every
  text says so; the chapter's Table 3 is not read. For intermediate and poor results: smaller dose steps, a lower top
  dose, or both, where the heart rate should fall gradually or a slow heartbeat causes symptoms. For ultrarapid
  metabolism, which the panel cannot show, a normal row sets CPIC's lack of advice beside the Dutch conditional one.
- **Poor rows carry the guideline's two limits on its own advice**: no reduced dose and nothing that stops the dose
  being raised to the tolerated or recommended level; and no change for someone who already tolerates the medicine,
  provided dose, other medicines and health stay the same, which the guideline bases mainly on expert opinion.
- **One sentence on children in every text**, the model-reviewer's: most evidence comes from adults, and prescribers
  need extra caution in applying it to children. No separate context for children.
- No dose figure and no fold figure in a reader's text. The texts name no blocking medicine, because the guideline's
  own text names none (the NCBI chapter does; its sentence is quoted in the note only).
- The phenotype is cited from this guideline's own Table 1, which uses today's activity values.
- New in `vocab.yaml`: the group `metoprolol_cpic`, the drug in `release_drugs`.
- `check rows` fails on the README alone until the module seat adds the heritability line for the section
  "Metoprolol, a beta-blocker for the heart and blood pressure".
- **Passed the model-reviewer's source review** (655498025, then the focused check 655499386). Its corrections are in:
  in a poor result's text CPIC's two limits stand before the Dutch paragraph and open "CPIC does not specify a fixed
  dose reduction"; the stability conditions name the dose, other medicines, health and way of life; every text says
  "The Dutch working group, as summarised by NCBI (the US National Center for Biotechnology Information)". The
  rendered cohort report is a separate check.

## CYP2C9: what the panel holds, before a plan (2026-12-27)

- **The panel's `*1/*2` line is wrong for all five anti-inflammatory medicines** (celecoxib, flurbiprofen, ibuprofen,
  meloxicam, piroxicam). CPIC's database keys the advice on the activity score and gives a score of 1.5 the usual
  starting dose; the frozen seed gives `*1/*2` the advice of a score of 1.0 (for meloxicam, half the lowest starting
  dose). The other five pairs agree in text, and all six agree in grade and phenotype, for every medicine. Compared
  line by line on 2026-12-27; told to the module seat and the lead (655499461). The rows will follow the database.
- **Phenytoin's advice is keyed on HLA-B and CYP2C9 together** in the database (40 lines, two contexts), and the panel
  cannot read HLA-B: its texts need the conditional shape the thiopurine rows have.
- **Warfarin has no advice-by-result line in CPIC's database** (the query returns none): the advice is a dosing
  calculation over CYP2C9, VKORC1, CYP4F2 and more. CPIC's record of the pairs names PMIDs 21900891 and 28198005 for
  it; neither is read or title-checked yet.
- CPIC's record names PMID 32189324 for the anti-inflammatory medicines and 25099164 and 32779747 for phenytoin;
  none is read or title-checked yet.

## CYP2C9 anti-inflammatory medicines: plan approved, source read (2026-12-27)

- **Plan** sent in 655501129 and approved by the model-reviewer in 655501304: the five medicines of the panel
  (celecoxib, flurbiprofen, ibuprofen, meloxicam, piroxicam), six pairs each, one context, 30 rows. Lornoxicam and
  tenoxicam are deferred.
- **Source:** CPIC's 2020 guideline, corpus/pmid-32189324.md, full text read whole, 51 quotes; its supplement is not
  read. CPIC's database agrees with its Tables 2 to 4 at every score (read 2026-12-27; not yet a reading in the
  `db-` note). The rows cite the score's own line.
- **The reviewer's rules for the texts:** four headline levels (usual, mildly reduced at 1.5, reduced at 1, little or
  no at 0.5 and 0); the test described as limited to the versions it can detect; ibuprofen names use without a
  prescription, and for a reduced start or another medicine asks the reader to check with a pharmacist or prescriber
  before taking it, with no milligrams, no tablet splitting and no instruction to raise the dose themselves; CYP2C8
  is a possibility, never a measured result; the lowest effective dose for the shortest suitable time stays in view;
  where CPIC asks for monitoring, blood pressure and kidney function are named; the wait before an increase is the
  medicine's own and holds only if treatment continues (poor result: at least eight days for celecoxib, five for
  ibuprofen and flurbiprofen; a score of 1 on meloxicam: at least seven), never a minimum course.
- **Owed to the reviewer:** examples spanning those cases and the piroxicam alternative; CPIC's current record
  checked before export.
- **Ten `*1` lines of CYP2C9 have neither an rs number nor a reference letter**, the gap that stopped TPMT and
  NUDT15. They cannot go into `panel_additions/fills/haplotypes.csv` yet: `curate export` refuses a fill for a gene
  that no medicine of `release_drugs` uses ("fills no line of haplotypes.csv", tried 2026-12-27). When a CYP2C9
  medicine is released, add them with a section in SOURCES.md. CPIC's `*1` record (allele definition 777668,
  version 190) holds, on chromosome 10: 94938719 T, 94938788 C, 94942018 T, 94942226 G, 94947907 A, 94949129 A,
  94949163 T (a one-letter deletion, `g.94949163del`), 94972123 C, 94972183 A, 94981199 G; the panel's `allele`
  cell agrees on all ten. Read them again from CPIC on the day they are filled.

Next: CYP2C9 with VKORC1. The frozen seed holds no warfarin line keyed on a CYP2C9 pair (its CYP2C9 lines are five
anti-inflammatory medicines and phenytoin, six pairs each), and VKORC1 is a variant-only panel: the plan must say what
a warfarin row would be keyed on before anything is written.

## CYP2C9: the five anti-inflammatory medicines are rows (2026-12-27)

- **30 rows, six pairs for each of celecoxib, flurbiprofen, ibuprofen, meloxicam and piroxicam, one context**, group
  `anti_inflammatory_cpic`, written by `curator-scripts/nsaid/rows.py` (`--write` rewrites all 30, so a later edit
  goes into the script). Every row is `kept` in grade and phenotype. The five `*1/*2` rows carry the corrected
  advice, the usual starting dose of a score of 1.5, and their verdict reason says what the frozen line holds instead.
- **Four headline levels**: usual (a score of 2), mildly reduced (1.5), reduced (1), little or no (0.5 and 0)
  CYP2C9 activity. The first two are `neutral`, the last two `risk`.
- **What each text holds, by the model-reviewer's rules (655501304):** the test reads two places and detects only
  `*2` and `*3`; no milligrams; the wait before an increase is the medicine's own and is said to be a wait, not a
  minimum course (eight days for celecoxib and five for ibuprofen and flurbiprofen at a poor result, seven for
  meloxicam at a score of 1); blood pressure and kidney function wherever CPIC asks for monitoring; for ibuprofen,
  use without a prescription, and at a score of 1 or below the ask to check with a pharmacist or prescriber first;
  CYP2C8 as a possibility this test does not read, on every ibuprofen row whose pair holds `*2`.
- **A pooled figure stands only on the row of the pair it was measured in**: `*1/*2` for celecoxib and ibuprofen,
  `*1/*3` for celecoxib, ibuprofen and meloxicam, `*3/*3` for celecoxib. No `*2/*2` or `*2/*3` row carries one.
- **The line on a higher risk at an intermediate result is written only where CPIC's database carries it** for that
  medicine and score: every score of 1.5, and a score of 1 for all but piroxicam, whose advice there is another
  medicine.
- **CPIC's record was read again before the rows** (seventh reading, q168 to q170 of corpus/db-cpic-2026-12-27.md):
  the function and value of `*1`, `*2` and `*3`, and all 25 advice lines fetched again and found unchanged since the
  sixth reading. CPIC's guideline list names one guideline for CYP2C9 and these medicines.
- **Checks:** `check quotes` locates all 509; `check reader` passes; `check rows` fails on 31 lines, all the module
  seat's to clear: the five medicines are not in `release_drugs` (30), and the README's heritability table has no
  row for "Anti-inflammatory painkillers: how fast your body clears them" (1).
- **The model-reviewer's first reading (655504245), done in 5f357bef4:** the five `*1/*2` texts say nothing about
  safety over a range of doses; the four ibuprofen rows that advise a lower start open with the ask to check with a
  pharmacist or prescriber; in every row the prescriber is the one who raises a dose.
- **Deferred to the next editing pass, by the model-reviewer, not holding a build:** move the repeated study methods
  and the lists of other medicines out of the main result (the longest text, ibuprofen `*2/*3`, is 820 words).
- **The module seat also owes** the ten `*1` reference letters of CYP2C9 (listed in the block above), which
  `curate export` accepts only once a CYP2C9 medicine is released.

## CYP2C9: phenytoin, six rows written and held (2026-12-27)

- **Held from every build by the roadmap** ("No phenytoin or fosphenytoin row is released until the compiler counts
  HLA genes"): the compiler team asked that no phenytoin row be drafted or published from CPIC until their 0.15.1.
  I wrote the six rows without rereading the roadmap after a reset, which was my miss. The lead ruled the same day
  (655506319) that the rows may stay and be reviewed, and that neither medicine goes into `release_drugs`; the
  model-reviewer withdrew its clearance until the hold lifts (655506383). Nothing of them is exported.
- **When it lifts** (the installed just-dna-compiler at 0.15.1 or later, the twelve lines drafted again): read the
  fresh draft against the guideline and against these rows, then ask the model-reviewer for its recheck, with the
  examples it asked for (`*1/*2` and `*2/*3`, both contexts).

- **Source:** CPIC's 2020 guideline, corpus/pmid-32779747.md, full text read whole, 65 quotes
  (`curator-scripts/phen/notes.py`, keys in `phen/q.json`); its supplement is not read. CPIC's database, eighth
  reading, q171 to q202 of corpus/db-cpic-2026-12-27.md (`phen/db8.py`; keys in `drugs2d6/db_q.json` as
  `phenytoin|<population>|<HLA-B>|<score>`, the population `PHT naive` or `PHT use >3mos`, HLA-B `No Result`,
  `*15:02 negative` or `*15:02 positive`).
- **The advice is keyed on HLA-B first, then CYP2C9.** The database has lines for no HLA-B result, which carry the
  CYP2C9 advice alone with the grade of the HLA-B negative line: the case of this panel. Grades by score: 2 strong,
  1.5 moderate, 1 moderate, 0.5 and 0 strong.
- **The panel's `*1/*2` line is wrong here too, in both contexts**: it carries the advice of a score of 1 (about a
  quarter less than the usual maintenance dose) where the guideline and the database give 1.5 no change.
- **Plan** sent to the model-reviewer in 655504173 and approved in 655504529: six pairs, both contexts, the `*1/*2`
  correction, the four headline levels and their states.
- **6 rows, two contexts each, written** by `curator-scripts/phen/rows.py` (`--write` rewrites all six), group
  `phenytoin_cpic`. The contexts are `never_taken_phenytoin` and `phenytoin_over_three_months` in `vocab.yaml`;
  they export as words ("never took phenytoin", "took phenytoin over 3 months, no skin reaction") and not as the
  panel's codes, so a reader is never shown `PHT naive`. Each row's strength is that of CPIC's line for no HLA-B
  result.
- **The reviewer's conditions, each held by an assertion or a fixed sentence in the script:** "This test does not
  check HLA-B*15:02" stands before any dose advice, with what CPIC advises a carrier in that context and its grade
  kept apart from the CYP2C9 grade; ancestry is said not to settle carrier status; the three-month context opens by
  saying it does not cover shorter or interrupted use, an uncertain history or an earlier rash; at a score of 1 or
  below that context says nothing in it is an instruction to lower a settled dose, with blood level, response and
  side effects first; the fractions are a prescriber's step for the first regular dose; `*3` and the severe skin
  reaction is a possibility on the three rows whose pair holds `*3`, which cannot predict it or stand in for an
  HLA-B test.
- **Checks:** `check quotes` locates all 608; `check reader` passes; `check rows` fails only on `release_drugs`
  (the module seat's: phenytoin, and the five anti-inflammatory medicines).

Next after phenytoin: warfarin, where the plan must first say what a row can honestly be without the dosing
calculation.

## Warfarin: source read, plan sent (2026-12-27)

- **No hold on it** in the roadmap (read 2026-12-27; the phenytoin hold names HLA genes, and warfarin's advice has none).
- **Source:** CPIC's 2017 guideline, corpus/pmid-28198005.md, full text read whole, 52 quotes
  (`curator-scripts/warf/notes.py`, keys in `warf/q.json`). Its supplement, which holds the two dosing calculations, is
  not read; Figure 2 is a flow chart whose footnotes alone are in the cached text. Its predecessor (21900891) is an
  abstract only and is not used. Both titles checked against PubMed.
- **CPIC's database has no advice-by-result line for warfarin** (asked again 2026-12-27, an empty answer), and its
  guideline record says why: "Warfarin recommendation does not follow simple diplotype to phenotype translation."
- **The VKORC1 panel is a copy of production and is not curated here** (REQUIREMENTS decision 2). All 15 lines of
  `panels/vkorc1/pharm_variants.csv` stand in production pharmgkb 1.0.3 with the same annotation number, grade,
  category and sentence (compared line by line, 2026-12-27; the artifact's digest matched the registry's). pharmgkb
  also answers warfarin at CYP4F2 rs2108622, at rs12777823 and at six more VKORC1 places.
- **A CYP2C9 row for warfarin repeats nothing**: pharmgkb 1.0.3 holds no CYP2C9 row at all.
- **The plan** went to the model-reviewer in 655549863 and came back in 655550933 with one change: a grade stands
  only on a context that names the complete testing its branch of the guideline's chart needs, since the chart's
  "Dose clinically" box, where a CYP2C9 result alone ends, carries no grade. The chart was read from CPIC's own PDF
  and is described in the note.

## Warfarin: six rows written, waiting for the reviewer's recheck (2026-12-27)

- **6 rows, two contexts each**, group `warfarin_cpic`, verdict `added`, written by `curator-scripts/warf/rows.py`
  (`--write` rewrites all six, `--show` prints four texts). The contexts are in `vocab.yaml`:
  `warfarin_start_with_vkorc1` (not of African ancestry, VKORC1 also tested; strong) and
  `warfarin_start_african_ancestry_full_test` (VKORC1 and CYP2C9 `*5`, `*6`, `*8`, `*11` also tested; moderate).
- **What every text holds, each by an assertion in the script:** it opens "This report alone cannot tell you what
  dose to take"; no milligrams and no percentage; the missing inputs are named before the advice; the grade is said
  to belong to the calculation with complete testing and not to this result alone; ancestry is the reader's to state.
- **Three headline levels:** no tested change (`*1/*1`, neutral); slower clearance (`*1/*2`, `*1/*3`, `*2/*2`, risk);
  much slower clearance (`*2/*3`, `*3/*3`, risk). The phenotype is CPIC's 2020 call (pmid-32189324), since the 2017
  guideline scores no pair; `*2/*2` is intermediate and does not carry the sentence on another blood thinner, which
  stands only on the two poor pairs, as a prescriber's consideration.
- **Checks:** `check quotes` locates all 660; `check reader` passes; `check rows` fails only on what is the module
  seat's: `release_drugs`, and the README's heritability table, which has no row for the new section.
- **Not for export yet:** warfarin stays out of `release_drugs` until the model-reviewer has rechecked the rows and
  the rendered page has been read for one thing: whether the grade printed beside a row looks like a grade of the
  CYP2C9 result itself. If it does, the export is held and the lead is told (the reviewer's condition).

## CYP2C9: what the panel reads, corrected in all 42 rows (2026-12-27)

- **The frozen panel defines `*1` over 88 positions, `*2` and `*3` over one each** (`seed/haplotypes.csv`). The texts
  had said the test "reads two places" and that any other version "would be reported as the common form"; neither is
  known. The model-reviewer found it and withdrew that part of its clearance of the painkiller rows (655556440).
- **All 42 rows** (30 painkiller, 6 phenytoin, 6 warfarin) now say: "This report distinguishes *2 and *3. It cannot
  reliably identify other reduced-function versions", and on `*1/*1` "Finding neither does not prove usual enzyme
  activity". The reasons say the same. Done in the three scripts (f476a6954).
- **Warfarin texts reordered:** the finding first, the clotting-time target in the scope sentence, the calculation
  explained once, and a separate wider test said to take precedence over this limited call.
- **The module seat was asked by the reviewer** to try a changed call at an unsupported position and a missing
  position in the compiled panel before release, and to report whether each stays unresolved.
- Waiting: the model-reviewer's recheck of the edited texts (asked in the message after 655556440).


## Warfarin: source review passed, the cohort page is next (2026-12-27)

- **The model-reviewer passed the six warfarin rows at source** (655562338, at ac77f6391): the eventual daily dose
  wording in all twelve contexts, the separate-test wording in the six wider-test contexts. All 42 CYP2C9 rows are
  now reread on the corrected panel wording: the five painkillers passed in 655561254.
- **Ready for a test build once the panel is ready** (the module seat's: the ten `*1` letters, `release_drugs`, the
  README's heritability row). Production still waits on the reviewer's reading of the cohort page: whether a reader
  sees each grade beside the testing conditions it belongs to. If the grade looks like one of the CYP2C9 result
  itself, the export is held and the lead told.
- **`waiting_drugs`** (the lead, 655562063): `vocab.yaml` takes a second list, of medicines whose rows are checked
  as any row and left out of the export. The lead puts the seven waiting medicines on it; a medicine moves from that
  line to `release_drugs` when it is released. Not on main yet as this is written: the lead pushes after the suite.

## Painkiller rows shortened and passed by the reviewer (2026-12-27)

- **All 30 rows rewritten by `curator-scripts/nsaid/rows.py`** on the model-reviewer's order (655563256); the text
  before is `nsaid/rows.before-shortening.py`. The longest text fell from 804 words to 657, a usual-activity text from
  243 to 206; a row that advises no other medicine is 345 to 460 words.
- **Order now:** the pharmacist warning first where it stands; the medicine and the finding; what the report cannot
  identify; the measured figure where one exists; the warfarin caution before the advice; the advice with its grade
  directly after its first sentence; waits and monitoring; other medicines only on a row that advises one; one short
  statement of uncertainty; "Other cautions for this medicine" (kidney, heart, gut, children) in two sentences.
- **Cut:** the score arithmetic, the second description of the enzyme, the reasoning that side effects grow with the
  dose, "whatever the length of treatment", "just one of the things a prescriber weighs". The study lines for the
  three cut statements went with them. The script asserts each cut and the order.
- **Checks:** `check quotes` locates 660, `check reader` passes, `check rows` fails only on the 42 lines naming a
  medicine outside `release_drugs`. Warfarin and phenytoin are untouched.
- **Passed the model-reviewer's recheck** (655565143): grades and phenotypes unchanged, the four ibuprofen warnings,
  the waits, monitoring and interaction cautions all kept. No further cut before the cohort page is read. For the
  next text edit: "the enzyme works more slowly" reads better than "reduced enzyme work".

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported, never how large its effect is. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| S | An international expert group that writes prescribing guidance from genes (CPIC) gives a strong recommendation for this gene and medicine. |
| A | The same expert group gives a recommendation for this gene and medicine that it grades moderate or optional. |
| B | A public reference on genes and medicines (ClinPGx) rates the link at its highest level, and no prescribing recommendation exists for this case. |
| C | The same reference rates the link at its second level, or a published finding stands alone: of research interest, not a basis for prescribing. |
