# SCOUT notes

Working state of the scout seat.

## State, 2026-12-23

- Per-trait source check (is there a larger or newer source, and is it replicated?) done for every module in the queue:
  heart_vessels 12c979aa, brain_ageing 5736232b, immune_inflammation 85bfbc27, metabolism_kidneys 7fc85f01; cancer_risk
  and mood_mind_habits earlier. The lead's D28 decides what a find does: replicated and same trait, the curator swaps;
  larger but unreplicated, support only; a changed trait definition is Anton's.
- Thyroid in immune_inflammation: Reeve 2026 excludes Graves' disease, Saevarsdottir 2020 includes it (3adc34dc); the
  lead put the three definitions to Anton (654089940), default: the plan stands.
- metabolism_kidneys mitochondrial and metabolite traits searched 2026-12-23: Gupta 2023 and Chong 2022 queued; metabolome waits for Decision 3.
- Open reads: Suzuki 2024 Supplementary Table 3 (its acknowledgements name the
  Million Veteran Program, so overlap is very likely); Saevarsdottir 2020 Methods (paywalled); Uffelmann 2026 full text.
- Picture: open. Tools: nothing of the seat's own kept.
- cognitive_intelligence corpus notes (the curator's split, 654305955): 22 of 24 written and pushed (last
  1457a964). Eissman 2024 (37984853, Wiley) and Rao 2022 (35764056, Karger) unreachable by every route; told
  the curator, whose rows rest on the catalogue for them. Done unless Europe PMC later serves Eissman's archive.
- openSNP module (Anton 654412510: "start doing the module"; topic #just-dna-curation>opensnp, 654413235): rows
  "people with your version said this", aggregate shares only, count shown. Scout does the data work; the lead says
  who builds the spec. Waits on the genotype 7z (another seat downloading to the datasets area's
  opensnp-2025-dump/archive). Order: lactose first as the reading check, then earwax, tanning, freckling, coriander,
  asparagus, photic sneeze; cut-grass dropped (98 % yes). Drop answers that are a genotype; drop lactose "False"/"No".
  Write each class rule down before computing. Reviewer (654413332): one user per person, skipped apart from "no",
  strand of the published variant, counts recomputed by a second independent script, hold until the lead settles citing. Anton told why openSNP closed (654413139) and may stop it.
  Cross-post (Anton 654413933, answered 654414862): only skin_looks and lactose_tolerance fit; default lactose + eye
  colour tested, tanning/freckling/hair described beside MC1R and HERC2 rows; lead rule: test or describe, never both.
  Sources queued f4bc44c9: earwax rs17822931, asparagus rs4481887 (+Markt 2016), photic sneeze rs10427255 (+Wang 2019),
  coriander rs72921001 (doi only, arXiv text cached).
  Upstream (654413324): libraries 0.12.3 vs 0.13.0, plugin pin v0.48.49 vs v0.48.53, both the lead's.
- eQTLGen (Anton, 654311969): answered 654312558. Open Targets carries no eQTLGen study (name search, and the
  molecular-QTL credible sets of rs13107325 and rs429358: ROSMAP, GTEx v10, UKB-PPP, Sun 2018 only); passed to
  just-module-creator's lead as a source to consider (654323999). Done.

- brain_ageing lead tables for the curator (654486510), in `scout/leads/`: Mishra 2022 stroke (464c42db, 48 of 60
  replicate), ILAE 2023 epilepsy (8bf56d3d) and Jansen 2020 brain volume (05da82b5). The last two publish Z scores only,
  with no effect size; said to the curator (654489492, 654489897). Parkinson's (Nalls 2019, Kim 2024) has no cached text yet.
- openSNP: class rules 1495d904, effect alleles 816d1c4e. Scripts count_a.py and count_b.py, and extract.sbatch, are in
  the dump's work/ folder in the datasets area; both scripts agree on the classed users (lactose 533, earwax 294,
  asparagus 95, photic sneeze 193, coriander 229). Extraction is job 7008543 (the first, 7008509, ran out of memory at 8G);
  output goes to the genotypes/ folder there. Next: run both scripts, compare, lactose first.

- 2026-12-24, Anton's three asks, answered: openSNP state (654507640: lactose passes the check, first shares by one
  script); curiosity modules (654507937: 1 senses and body quirks, 2 food likes from May-Wilson 2022; mostly 23andMe-only,
  replication to check per trait); nutrition (654508042: the 2026-11-29 "Food and drink" idea never reached the queue).
  Defaults said to him: gather Food and drink's sources first (caffeine CYP1A2, alcohol flush ALDH2/ADH1B, coeliac
  HLA-DQ2/DQ8, vitamin D GC, B12 FUT2), then curiosity module 1. The lead says who curates.

- Anton 654508198 "implement them please", 23andMe-only rows marked for caution: sources queued 4113a565 (Hromatka 2015
  motion sickness, Jones 2017 mosquito, May-Wilson 2022 food liking). Pickrell 2016 (monobrow, chin dimple,
  photic sneeze): files read 2026-12-30 from the publisher, `scout/leads/pmid-27182965.tsv`, nothing asked of Anton any more
  (was 654510426); the chin dimple's direction is unknown, its file never says what a 'case' is. Anton 654508354: one
  nutrition module, "Food, drink and vitamins" (curator agrees, 654508871); HFE and folate sources still to add. Next:
  lead tables for motion sickness and mosquito, the curiosity module's REQUIREMENTS draft is the lead's to assign.

- openSNP final shares, both scripts identical after the reader fix (d3d90a0a), posted in the opensnp topic. Next:
  tanning, freckling, hair beside skin_looks (write their class rules first); lead tables for motion sickness and
  mosquito. Handoff draft: the scout-tools folder, HANDOFF-2026-12-24.md (its openSNP section is now resolved).

## Credits

- The maintainer, 2026-11-29: "I also, think it is better not to go all modules curation in parallel as it may such all
  the credits". So the scout runs no parallel sub-agents and sweeps one module at a time; the DNA Complete extraction
  (three agents, ~1.3M tokens) is not a pattern to repeat.

## Before queueing

- Look the variant and the PMID up in `index/variants.csv` and `index/studies.csv` (the lead, f84818b): a paper a
  module already cites is not queued again. The index covers this repository's modules only; for a new module, the
  registries' modules still need the download check below.
- **A trait sweep searches title and abstract, never title only** (the lead, 2026-12-20, 653228177): a title-only
  GWAS filter missed Hatzikotoulas 2025 (Nature, 489,975 osteoarthritis cases, titled "Translational genomics…").
  Search `trait[tiab] AND (genome-wide association OR GWAS)[tiab] AND (loci OR cases)[tiab]`, drop Mendelian
  randomisation titles, read 40 by relevance. A study sharing a cohort (UK Biobank most often) with the source is
  never its replication; post per-trait findings, the replication question answered.
- **Cross-check every trait against the GWAS Catalog's bulk studies table** (Anton, 2026-12-22: "did you explore
  gwas catalog? ... can be downloaded to save time"): `$CURATION_CACHE/gwas-catalog-bulk/` holds the studies table and
  the full associations (release 2026-12-08, downloaded 2026-12-22); rank a trait's studies by cases. It lags new papers
  (Strom 2026 missing), so it backs the PubMed search, never replaces it. Refresh it from
  https://ftp.ebi.ac.uk/pub/databases/gwas/releases/latest/ when a new release is out.
- **Say when a module's rows came from catalogue records rather than read papers** (the curator, 654207328,
  2026-12-23): such rows look curated and are not; two of personality's surprises were records naming the wrong
  analysis or no trait. A queue entry for such a module says so.
- **RM14 sweeps are standing work, not waiting work** (Anton, 2026-12-22: "why I do not see you scouting for the new
  papers for our modules?"): when nothing is asked, sweep a module. Read the whole inbox at each wake, not only the
  lines the prompt shows: a direct ask from the lead sat 9 hours unseen behind 300 notices.

## Module ideas (asked by the maintainer, 2026-11-29)

- Now at v6 (5d109b6): eleven modules from the 153 DNA Complete reports' source studies, duplicates of ours left
  out; per-report table in `scout/dna-complete/sources.csv`. Posted in `#just-dna-curation > new module ideas`.
- Open, waiting on the maintainer's pick: for the chosen module, take each study's lead variants from the study
  itself (supplement or GWAS Catalog), dedupe across its studies, count what replicates. Default first: module 1
  (sleep, rhythm and quirks).
- The extraction cost ~1.3M tokens of sub-agents at 85% of the weekly window; the next step is cheaper per module.
- Coverage check, 2026-12-22 (Anton: "which new modules can be created?"): every one of the 153 reports' traits is named
  in a module's REQUIREMENTS.md or vocab.yaml, save three groups. Smell (Gisladottir 2020, three reports) belongs to
  the existing `smell` module (QUEUE #23, not assessed). Lifespan, healthspan and healthy ageing (Timmers 2020, Rosoff
  2023) are carried by longevitymap, which already holds all ten of Timmers' variants and 16 of Rosoff's 20. Coronary
  calcification (Kavousi 2023) brings 8 variants coronary lacks: an increment of coronary. No new module is needed.
- Sweeps: all four seeded modules had their first sweep on 2026-11-30 (coronary ecf42a9, lipidmetabolism b9042f1,
  thrombophilia 2e101ff, vo2max in the commit after). Second sweep 2026-12-13 (one new paper, thrombophilia); next reruns from 2026-12-13. sleep_rhythm_quirks and Big Five had their first sweep 2026-12-13. Sweeps now query PubMed E-utilities by entry date (curl with the proxy), since the PubMed MCP tool is gone and the module creator's literature_search filters by year only. The eleven new modules are swept when each reaches the queue; their source studies
  come first, queued ahead of the curator one module at a time (sleep_rhythm_quirks 2026-11-29; skin_looks 469808b, eyes_ears d1ee651, gut_liver_teeth 9c142ce; bones_joints_pain 2026-12-13; next heart_vessels by the QUEUE order). Big Five: Schwaba 2026 queued; the curator has it.

## How the overlap with our modules was checked (2026-11-29, for the joint table)

Our rsIDs: column 1 of each `modules/*/spec/variants.csv`, plus every module on both registries (latest version,
variant count under 5000), downloaded through `/api/v1/modules/<ns>/<name>/versions/<v>/download` and every `rs` id
in its files collected. The script, run as `uv run --no-project --with polars python -I regrs.py OUTDIR`:

```python
import json, urllib.request, io, re, sys, pathlib
import polars as pl
out = pathlib.Path(sys.argv[1]); out.mkdir(exist_ok=True)
def get(u):
    with urllib.request.urlopen(u, timeout=120) as r: return r.read()
for reg in ["https://module-registry.just-dna.life","https://module-polygon.just-dna.life"]:
    items = json.loads(get(reg+"/api/v1/modules?per_page=100"))["items"]
    for m in items:
        key=f'{m["namespace"]}__{m["name"]}'
        if m["stats"]["variant_count"]>5000: print("skip big",key); continue
        base=f'{reg}/api/v1/modules/{m["namespace"]}/{m["name"]}'
        try:
            listing=json.loads(get(f'{base}/versions/{m["latest_version"]}/download'))
            rs=set()
            for e in listing["files"]:
                b=get(reg+e["url"])
                if e["name"].endswith(".parquet"):
                    df=pl.read_parquet(io.BytesIO(b))
                    for c in df.columns:
                        if df[c].dtype==pl.Utf8:
                            rs |= {x for x in df[c].drop_nulls().to_list() if re.fullmatch(r"rs\d+",x)}
                else:
                    rs |= set(re.findall(rb"\brs\d+\b",b).__iter__().__class__ and [x.decode() for x in re.findall(rb"\brs\d+\b",b)])
            (out/f"{key}.txt").write_text("\n".join(sorted(rs)))
            print(key,len(rs))
        except Exception as ex: print("fail",key,ex)
```

## Downloads: headless browser before asking a person (Anton, 2026-12-14)

Anton (649795483): "in ALL cases after failure to download programmatically or through MCP-s a headless browser attempt must be carried out and only if it also failed, then you can ask humans". Order: curl/E-utilities, then MCP tools (fetch_supplementary, fetch_fulltext), then a headless Chromium (Playwright browsers are installed for this account), then a person. On 2026-12-14 the auto-mode classifier refused the headless step as "unauthorized access"; filed as https://github.com/winternewt/agent-seat-blueprints/issues/1252. Until it is widened, say that the classifier is the blocker and that a person can approve the step in the seat's session. Never skip TLS verification (`curl -k` was refused, rightly).

## Heritability entries waiting for a vocab.yaml (2026-12-16)

Anton asked for every trait's heritability (650560632); the lead set the place: each module's `vocab.yaml` `heritability` list (76ca0494). The four production modules have theirs. These three modules have no `vocab.yaml` yet, so their entries wait here, ready to paste as `heritability:` when the curator creates it. Every cite resolves to a quote already in the corpus, located in the cache. Not yet sourced: lactose (eric-mods, pulled by the curator in b71cb3e5: Enattah 2002 and Khan 2024 are queued), left-handedness twin and SNP (only the abstract is cached), and the immune, metabolism, brain, heart, cancer, mood, thrombophilia, vo2max and lipid modules (next).

```yaml
eyes_ears:
  - {trait: "corneal hysteresis", kind: "twin", value: "0.77", cites: ["pmid-18439682#q1"], note: "264 twin pairs, 95% interval 0.70–0.82"}
  - {trait: "corneal hysteresis", kind: "family", value: "0.40", cites: ["pmid-31229521#q2"], note: "pooled in a systematic review, 95% interval 0.29–0.51; one twin study gives 0.77"}
  - {trait: "otosclerosis", kind: "snp", value: "0.15–0.27", cites: ["pmid-36653343#q1"], note: "by estimation method"}
  - {trait: "tinnitus", kind: "twin", value: "0.21–0.68", cites: ["pmid-36581688#q1"]}
  - {trait: "vertigo", kind: "snp", value: "0.12–0.23", cites: ["pmid-34620984#q1"], note: "Iceland and UK"}


bones_joints_pain:
  - {trait: "migraine", kind: "twin", value: "0.10–0.57", cites: ["pmid-34294844#q1"], note: "depends on the kind of estimate"}
  - {trait: "multisite chronic pain", kind: "snp", value: "0.102", cites: ["pmid-31194737#q1"]}
  - {trait: "chronic back pain", kind: "twin", value: "0.40", cites: ["pmid-30261039#q1"]}
  - {trait: "chronic back pain", kind: "snp", value: "0.093", cites: ["pmid-39934103#q1"], note: "European participants of the Million Veteran Program"}
  - {trait: "forearm fracture", kind: "twin", value: "0.50", cites: ["pmid-37919453#q1"], note: "hip and forearm fractures, approximate; vertebral fractures 24%"}
  - {trait: "carpal tunnel syndrome", kind: "twin", value: "0.46", cites: ["pmid-30833571#q1"]}
  - {trait: "trigger finger", kind: "snp", value: "0.008", cites: ["pmid-36043126#q1"], note: "very low"}
  - {trait: "Dupuytren disease", kind: "twin", value: "0.80", cites: ["pmid-28886342#q1"]}
  - {trait: "muscle weakness in older people", kind: "twin", value: "0.48–0.55", cites: ["pmid-33510174#q1"], note: "muscle strength, male twins aged 45-96"}
  - {trait: "muscle weakness in older people", kind: "snp", value: "0.044", cites: ["pmid-33510174#q2"]}
  - {trait: "frailty index", kind: "twin", value: "0.30–0.45", cites: ["pmid-34431594#q1"]}
  - {trait: "frailty index", kind: "snp", value: "0.11", cites: ["pmid-34431594#q2"]}
  - {trait: "falling risk", kind: "snp", value: "0.027", cites: ["pmid-32999390#q1"], note: "very low"}
```

### Batch 2, same rule (2026-12-16): modules with no vocab.yaml yet

Before writing any entry, check that its value is printed in the quote it cites: `curate check quotes` passes a fragment cut at a decimal point (seven were, fixed in a99f0634); `curate check rows` fails such a value once the module has a vocab.yaml (230d7544). A twin concordance is not a heritability: lactase's entry was dropped for that.

```yaml
immune_inflammation:
  - {trait: "rheumatoid arthritis", kind: "snp", value: "0.14", cites: ["pmid-36333501#q1"], note: "European; non-HLA common variants only"}
  - {trait: "systemic lupus erythematosus", kind: "twin", value: "0.43–0.66", cites: ["pmid-33536424#q1"], note: "across populations"}
  - {trait: "IgA nephropathy", kind: "snp", value: "0.23", cites: ["pmid-37337107#q1"]}

metabolism_kidneys:
  - {trait: "type 2 diabetes", kind: "snp", value: "0.19", cites: ["pmid-32541925#q1"], note: "liability scale"}
  - {trait: "kidney stones", kind: "twin", value: "0.46–0.57", cites: ["pmid-37980427#q1"]}
  - {trait: "kidney stones", kind: "snp", value: "0.193", cites: ["pmid-37980427#q2"], note: "liability scale, 15% prevalence assumed"}
  - {trait: "thyroid-stimulating hormone level", kind: "twin", value: "0.65", cites: ["pmid-32769997#q1"], note: "an upper value from twin studies"}
  - {trait: "mitochondrial DNA copy number", kind: "snp", value: "0.052", cites: ["pmid-30704525#q1"], note: "not different from zero (standard error 0.079)"}

brain_ageing:
  - {trait: "epilepsy", kind: "twin", value: "0.80", cites: ["pmid-34456681#q1"], note: "approximate"}
  - {trait: "epilepsy", kind: "snp", value: "0.092–0.321", cites: ["pmid-34456681#q2"], note: "32.1% generalised, 9.2% focal"}
  - {trait: "Creutzfeldt-Jakob disease", kind: "snp", value: "0.24–0.26", cites: ["pmid-32949544#q1"], note: "sporadic form, by two models"}
  - {trait: "brain volume", kind: "snp", value: "0.353", cites: ["pmid-33154357#q1"]}
  - {trait: "Alzheimer's disease", kind: "twin", value: "0.60–0.80", cites: ["pmid-34493870#q1"], note: "late-onset Alzheimer's"}
  - {trait: "Alzheimer's disease", kind: "snp", value: "0.031", cites: ["pmid-34493870#q2"], note: "liability scale"}
  - {trait: "Lewy body dementia", kind: "snp", value: "0.1081", cites: ["pmid-33589841#q1"], note: "liability explained by common variants"}

heart_vessels:
  - {trait: "atrial fibrillation", kind: "snp", value: "0.117", cites: ["pmid-36653681#q1"], note: "liability scale, Japanese study; 0.061 on the observed scale"}
  - {trait: "hypertrophic cardiomyopathy", kind: "snp", value: "0.16–0.34", cites: ["pmid-33495597#q1"], note: "0.34 without and 0.16 with a known disease gene"}
  - {trait: "fibromuscular dysplasia", kind: "snp", value: "0.43", cites: ["pmid-34654805#q1"], note: "3% prevalence assumed; standard error 0.14"}
  - {trait: "resting heart rate", kind: "twin", value: "0.23–0.70", cites: ["pmid-37532724#q1"]}
  - {trait: "resting heart rate", kind: "snp", value: "0.10", cites: ["pmid-37532724#q2"]}
  - {trait: "heart rate variability", kind: "twin", value: "0.14–0.71", cites: ["pmid-37803156#q1"], note: "twin and family studies"}
  - {trait: "heart rate variability", kind: "snp", value: "0.0786–0.0945", cites: ["pmid-37803156#q2"], note: "two measures"}
  - {trait: "left ventricular wall thickness", kind: "snp", value: "0.17–0.28", cites: ["pmid-38036550#q1"], note: "by wall region"}

cancer_risk:
  - {trait: "testicular cancer", kind: "family", value: "0.37–0.49", cites: ["pmid-34301922#q1"], note: "family studies"}
  - {trait: "lung cancer", kind: "snp", value: "0.031–0.054", cites: ["pmid-39366959#q1"], note: "observed scale; 3.1% after accounting for smoking"}

mood_mind_habits:
  - {trait: "post-traumatic stress disorder", kind: "snp", value: "0.0547", cites: ["pmid-34865855#q1"], note: "symptom scores"}
  - {trait: "bipolar disorder", kind: "twin", value: "0.60–0.85", cites: ["pmid-34002096#q1"], note: "twin and family studies"}
  - {trait: "bipolar disorder", kind: "snp", value: "0.186", cites: ["pmid-34002096#q2"], note: "liability scale, 2% prevalence"}
  - {trait: "anxiety and stress-related disorders", kind: "snp", value: "0.28", cites: ["pmid-31116379#q1"]}
  - {trait: "autism", kind: "twin", value: "0.50–0.80", cites: ["pmid-32747698#q1"], note: "twin and family studies, approximate"}
  - {trait: "autism", kind: "snp", value: "0.117", cites: ["pmid-32747698#q2"], note: "liability scale"}
  - {trait: "dyslexia", kind: "twin", value: "0.40–0.80", cites: ["pmid-36266505#q1"], note: "reading ability as a continuum"}
  - {trait: "dyslexia", kind: "snp", value: "0.152–0.189", cites: ["pmid-36266505#q2"], note: "by assumed prevalence"}
  - {trait: "Tourette's syndrome", kind: "snp", value: "0.21", cites: ["pmid-30818990#q1"], note: "liability scale"}
  - {trait: "problematic alcohol use", kind: "twin", value: "0.50", cites: ["pmid-38062264#q1"], note: "alcohol use disorder, approximate"}
  - {trait: "problematic alcohol use", kind: "snp", value: "0.056–0.10", cites: ["pmid-38062264#q2"]}
  - {trait: "addiction (shared liability)", kind: "twin", value: "0.50–0.60", cites: ["pmid-37250466#q1"], note: "single substance disorders, approximate"}
  - {trait: "nicotine dependence", kind: "twin", value: "0.70", cites: ["pmid-33144568#q1"], note: "an upper value, the step from smoking to dependence"}
  - {trait: "nicotine dependence", kind: "snp", value: "0.086", cites: ["pmid-33144568#q2"]}
  - {trait: "cannabis use disorder", kind: "twin", value: "0.50–0.70", cites: ["pmid-33096046#q1"]}
  - {trait: "physical activity", kind: "snp", value: "0.05", cites: ["pmid-29899525#q1"], note: "self-reported; 11-14% when measured by a wrist sensor"}
  - {trait: "age at first birth", kind: "snp", value: "0.10–0.22", cites: ["pmid-34211149#q1"], note: "varies by birth cohort"}

```

- 2026-12-24, lead tables for the curiosity module: `scout/leads/pmid-25628336.tsv` (Hromatka 2015, all 35 motion
  sickness index variants, effect = the alphabetically second allele, positive = more motion sick) and
  `scout/leads/pmid-28199695.tsv` (Jones 2017, Tables 2-4, 47 variants of which 19 genome-wide; itch is scored so that
  positive means less itch, and attractiveness's cases are the "less attractive" group). One misprint flagged in the
  table (rs5756391, chromosome 2 for band 22q12.3). Already in our index: rs12055445 (itch, HLA) in big_five_personality_snps,
  rs12133641 (sub-threshold bite size) in skin_looks. Script: scout-tools/leads_23andme.py. Next: tanning, freckling and
  hair class rules for openSNP.
- openSNP tanning, freckling, hair colour: class rules 728a9f77 (every answer in the three columns covered, checked
  against the phenotype file); both scripts take trait-variant pairs (copies of the previous versions kept as
  count_a.v2.py, count_b.v2.py, outputs a.v2.tsv, b.v2.tsv). Count is job 7012444 on compute; next: check the two
  scripts agree, that the five earlier traits are unchanged, then post the shares in the opensnp topic.
- Food liking lead table `scout/leads/pmid-35585065.tsv` (May-Wilson 2022 Supplementary Data 9, the 235 testable
  associations): same direction 194, matching the paper's 82.5 %; replicated 57 with two-tailed P < 0.05 and 74 with
  one-tailed. **Neither reproduces the paper's stated 61**, so both columns are kept and a row should use the stricter.
  The paper does not say whether its beta belongs to A1 or A0: columns named as printed, to settle by allele frequency
  (curate check alleles) before any row. Workbook cached as pmid-35585065.supp-41467_2022_30187_MOESM4_ESM.txt.
- openSNP pigmentation shares posted (654602532): both scripts identical, earlier traits unchanged, every pair in the
  papers' direction. **Settled, D43 (494e85c4, 654610915):** a tally trains a model or checks one, never both,
  and reaches no reader. Colour traits are RM38 training labels (held-out split before any fit, not mine to cut);
  the eight comparisons are a direction read, never validation of skin_looks. RM39's checks: lactose, blood type,
  earwax. A tally appears only in a marked methods appendix or as rows of the openSNP curiosity module. Actinic keratosis: the
  curator recommends a skin_looks section after the current queue, rows from Eecen 2026's own figures (654586350); the lead decides.
- Epilepsy effect sizes (the curator, 654649576; answered 654651200): ILAE 2023 and 2018 print Z scores only, and no
  large scan prints a per-copy odds ratio. Lead table `scout/leads/pmid-37653029-finngen-r12.tsv`: the 30 Table 1 lead
  variants with FinnGen R12's odds ratio per A1 copy, all epilepsy (G6_EPLEPSY, 15,645 cases) and generalised (GE, 1,690),
  read from FinnGen's full public summary files (kept at the datasets area's finngen-r12/; the PheWeb variant API drops
  weak results, so it cannot say "not reported"). rs4596374 failed FinnGen QC (ExcessHet), absent. Allele frequencies
  agree with ILAE's Freq1 on every row but one: **rs62014006 does not** (T 0.47 in FinnGen, 0.05 in the paper, a
  four-allele site), which my first report missed; the table now carries a freq_check column (gap over 0.15 flagged) and
  FinnGen's own record (ref, alt = effect allele, beta, sebeta, P, af_alt, cases, controls). Cited through
  corpus/db-finngen-r12.md (cache db-finngen-r12.txt, 58 record lines, quotes all located). Curator's plan: 4 broad +
  20 generalised places, tier A where FinnGen P < 0.05 same direction; JME and CAE leads stay out. GGE leads in GE: 19 of 21 same direction, 11 at P < 0.05.
  Script: scout-tools/leads_finngen_epi.py. FinnGen R6 was in ILAE 2023's replication set only, not discovery.

- 2026-12-24, RM48 dog (lead 654692462): `scout/leads/rm48-dog-candidates.tsv` (1ebd7c5b, f50b109e). CanFam3.1
  positions from Donner 2023 S1 (36848397) for ABCB1, SLC2A9 and three PDE6B variants; the lead's rule (aa2417e4)
  lets a position come from a later paper naming its build, the evidence staying with the primary paper. TYRP1 and
  CBD103 have none: Wiley pages and the PMC/Springer supplement hosts answer scripts with a bot check, and waiting one
  out in the browser was refused by the classifier as unauthorised access (not to be worked around). Asked for the two
  open variant lists by hand (654782922); default, the module ships four genes. `curate fetch` IncompleteRead crash
  told to the lead. openSNP curiosity module: Anton asked if published (654778669): not built; the share floor and
  the seat that builds it are the lead's, asked there.
- 2026-12-24 evening, test genomes for the species modules (Anton 654797616):
  - Dogs: the public 219-dog CanFam3.1 VCF (EVA PRJEB24066, ERZ483497, 53 GB) is read by byte range with
    `tbi_range.py` in my tools folder outside the clone, because pysam seeks fail through the proxy. A Collie BAM (CL013,
    ERR2759436) is read with `bai_range.py`; recompress the output with pysam.tabix_compress before pysam reads it.
  - ABCB1: the VCF left-aligns the deletion at 14:13726593 GCTAT>G, while our row used Donner's right-aligned
    spelling. The lead proved they are the same event (654800158); the row must be keyed the way callers write it.
  - No public positive control yet: the Dalmatians and Collies exist only as reads (SRR5161902, SRR7120157,
    SRR5190659-63).
  - Cats: PRJEB87525 (ERZ25073591) has one VCF per Russian Blue cat, but on Fca126_mat1.0 (NC_0583xx contigs), not
    Felis_catus_9.0. No 99 Lives VCF was found in EVA or ENA.
- 2026-12-25, a reference base that matches proves nothing when its neighbour is the same letter: the Irish Setter
  PDE6B position I took from Donner's table was one base off (654830197). **Every coding position is checked by codon
  and protein change against the primary paper**, and a position no paper prints is marked as derived by the scout.
- 2026-12-25, cat table `scout/leads/rm48-cat-candidates.tsv`: 33 variants with copy counts by breed from 11,036 cats.
  Wrong or doubtful in the survey's own list: TRPV4, FGF5 c.474delT, ALX1 length, T c.998delT. FelCat9's own cat carries
  the cinnamon and CEP290 letters, Fca126 the chocolate, blood type b1 and long-hair c.475 letters, so those five swap
  reference on the way across. Cat test files (PRJEB87525, Russian Blues) should read two copies for dilute and solid.
- 2026-12-25, dog positions no paper prints: read the codon from the gene, then look the key up in the 219 public
  CanFam3.1 genomes (PRJEB24066) with `tbi_range.py`. This found TYRP1 bs and bd and confirmed CBD103 KB, and breed
  labels fit (Weimaraners brown and dilute, Curly Coated Retriever two KRT71 c2). 149 of the 219 have a label. Ask the
  server for at most six ranges at once; more and it drops some, which prints nothing and looks like "no variant".
- 2026-12-25, cattle (ARS-UCD2.0) and horse (EquCab3.0) genomes are in my tools folder outside git, checksums verified.
- 2026-12-25, horse and cattle tables `scout/leads/rm48-horse-candidates.tsv` (16) and `rm48-cattle-candidates.tsv` (15).
  Rows marked NOT READY: SLC36A1 (gene on an unplaced scaffold) and ST14 (residue does not match). Residues taken from
  memory are marked so in the row (SCN4A, cattle ED, Piedmontese MSTN). PLOD1 still needs its discovery paper.
  Public genomes with one column per animal, usable as test files: horses PRJEB47918 (504, EquCab3.0), cattle
  PRJEB102975 (636, single changes only) and PRJEB98152 (289, small deletions too). `vcf_range.py` in my tools folder
  reads any of them by position (.tbi or .csi) and says FAILED when the server drops a read.
- Next for species: structural changes, the three NOT READY rows with dog TYRP1 S41C, a second set where the table has none.
- 2026-12-25, for the lead: no public called genome carries the Irish Setter, Sloughi or Staffordshire change (four sets,
  the line in SEARCHES.md). All 15 dog positions taken from the 36848397 table were read on the CanFam3.1 gene: every one gives
  the paper's change. SOD1 and DNM1 count from a later start there (22 and 7 residues less), F7 G96E is codon 136.
- `vcf_range.py` said "not in the file" even when its read had stopped short. Since 2026-12-25 it says so only when it
  read a record on both sides, else UNKNOWN. Every absence in the horse and cattle tables was read again and holds.
- 2026-12-25, larger changes: `scout/leads/rm48-structural-candidates.tsv` (6). Only the Celtic polled change can be told
  from a usual variant file, by a mark at ARS-UCD2.0 1:2429319; it does not tell one copy from two. Grey needs the ends of the
  copied piece (18641652 full text or its supplement, not held). Still open after this: SLC36A1, ST14, dog TYRP1 S41C.
- 2026-12-25, the not-ready rows are settled. Dog TYRP1 bc is chr11:33317810T>A (the normal letter is Cys, so the 2002 name reads
  backwards). Horse ST14 is 7:39711541 G>T. Champagne is 14:26012449 G>C, but EquCab3.0 holds the stretch twice and callers skip
  it. New: HPS3 cocoa brown in French Bulldogs, with a two-copy dog in the NHGRI 722g set. **When a residue does not fit, place
  the paper's own GenBank sequence instead of counting codons on a newer gene model.**
  Grey: 39209879 (full text held) has the copied piece's ends in its supplement, read 2026-12-25 (see the end of these notes).
- 2026-12-25, sheep table `scout/leads/rm48-sheep-candidates.tsv` (37, ARS-UI_Ramb_v3.0). Seen in public sheep: BMPR1B FecB, TBXT,
  MC1R M73K and D121N, PRNP 154 and 171, HOXD1. Five BMP15 and GDF9 residues are from memory (FecXI, FecXH, FecXG, FecXB, FecGH):
  codon and base match, no held text prints them. Next: chicken, then pig.
- Two lookup faults that read as "not there", both caught by FecB, seen by hand first: a wrapper dropped the first record, and
  threads shared one file handle. **Run a known positive through any new lookup before believing an absence.** The EBI server
  answers slowly: fetch each block once, two connections.
- 2026-12-25, grey horse: the copied piece is placed at 25:6625296-6629873 by the paper's own clue (TCTCAG at both ends); the
  supplement still answers 503, so it stays derived.
- 2026-12-25, chicken table `scout/leads/rm48-chicken-candidates.tsv` (24, GRCg7b). **The assembly is a white broiler and carries
  the changed version** of PMEL dominant white, MC1R E92K and M71T, SLC45A2 L347M, CDKN2A R10C and TSHR G558R: those rows are written
  from it outward. Hens have one Z. The 96 Bangladeshi birds' file holds single-letter changes on ordinary chromosomes only.
- 2026-12-25, pig table `scout/leads/rm48-pig-candidates.tsv` (23, Sscrofa11.1). **The reference pig carries the changed version** of
  RYR1 (malignant hyperthermia), IGF2, NR6A1, FUT1 and MC1R A243T: 225 of 234 pigs have two copies of the healthy RYR1 letter.
- PRJEB83454 (2,764 pigs) lists common changes only, so its silence is unknown, never an absence. **Before reading an absence,
  look at the rarest change a file lists.** EBI answers 403 to seven connections at once and serves one: keep to one.
- Sheep, chicken, pig, goat and rabbit are done as first rounds. Next species is Anton's to choose; no reply yet.
- 2026-12-25, goat table `scout/leads/rm48-goat-candidates.tsv` (28, ARS1.2, 24 ready). **OMIA's variant pages**
  (`omia.org/results/?gb_species_id=TAXON&search_type=advanced&result_type=variant`) list place, gene change and PubMed id:
  read them first for a new species, then check every place on the gene. The 1,372-goat file leaves out changes seen once, so
  "not listed" there means one copy at most. The CSN2 promoter change is no stand-in for its stop: 15 goats have it, none the stop.
- 2026-12-25, rabbit table `scout/leads/rm48-rabbit-candidates.tsv` (13, ASM5122573v1). No called rabbit genomes are public, so
  versions are counted as exact 27-base strings in raw reads (PRJNA862254, 18 rabbits). **Done:** all 18 are read (job 7028205:
  each file to disk with resume, size and gzip checked, counted, deleted; a streamed download was cut mid-file every time)
  and the table's cohort column is rebuilt. One New Zealand read carries the FGF5 change; two Rex reads lack the LIPH loss. **EBI serves one download at a
  time**: a second stream gets a 199-byte error with curl exit 0, which once produced empty counts that looked like "no reads";
  the job now accepts a file only at its full size. FGF5: the Angora change is the codon's second base, not OMIA's carried-over place.
- RM14 swept 2026-12-25 for entries 2026-12-20 to 2026-12-25 (two queued), and 2026-12-26 for 12-25 to 12-26 (none: PubMed entered
  almost nothing over Christmas); next from 2026-12-25 again. Grey horse (39209879): its supplementary figure 6 confirms
  the STX17 position the scout had derived. **A fourth rung for an open-access paper's supplement**: PMC's public store lists every
  file of the article, `https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC<id>`, and served this one while all of
  Springer Nature answered 503 and Europe PMC would not serve its archive.
- 2026-12-25, Husky brown (33421162): closed on every route and no abstract. OMIA's record gives chr11:33317814G>A, Cys42Tyr, which reads
  right on the gene; absent from the 219 public dogs. The row waits for a reading of the paper; the table says so.
- 2026-12-26, twin and family figures for the seven sections left empty: searched, table at the end of `scout/SEARCHES.md`. No section got a figure
  for its own trait; vertigo and sun patches have a near one. Unread, no abstract: 5907023 (otosclerosis twins), 4100315 (constipation twins).
- 2026-12-26, how common each trait is (the roadmap item that waited on the scout, missed in the last handoff): `scout/leads/how-common.tsv` for
  bones_joints_pain and statin_response. Scripts in scout-tools/common: `prev.py QUERIES.json OUT.json` (one paced process, 14 sections in 22
  seconds), `build.py` (refuses a quote that is not in its abstract). The curator accepted the shape (655271941) and asks for figures by
  age and for women and men apart. **Done for all 18 modules with a heritability table** (`rows2.py` holds the other sixteen); 6 sections not found:
  both hands, alcohol cirrhosis, three stroke kinds, clopidogrel. dog_traits left out: it is no human module.
  A lifetime share and a share who have it now are never mixed; the two old twin papers are closed, the site answers with a bot check.
- 2026-12-26, specific steps per result (Anton, 655298484; the curator leads and has the texts and the cohort): `scout/leads/guideline-steps.tsv`,
  built by `steps.py` in scout-tools/common, which refuses a quote not in its paper. Open: the 2025 ESC/EAS lipid update is unread.
- 2026-12-27, drug genes for the curator's next step: seven lines added to `scout/leads/guideline-steps.tsv` (DPYD, TPMT with NUDT15, testing before
  clopidogrel). Use CPIC's 2025 thiopurine update (PMID 41618934), not 2018; the US fluorouracil and capecitabine labels now ask for a DPYD test.
  Sweep of 27 December: nothing. Next sweep from 2026/12/26, `rm14/sweep.py` then `rm14/diff.py`. Kit pin is v0.8.26 (taken 2026-12-28, an urgent release).
- 2026-12-27, mistakes found in papers (Anton, 655482338 and 655482745; the lead's D47): `docs/PAPER_DISCREPANCIES.md` is the scout's file, 32 entries of 22
  papers, generated by `scout-tools/common/discrep.py` (edit there, then run it). An entry is "checked" only after the model-reviewer's second look; nothing
  is sent before Anton has seen the list; all talk of it, and the email drafts, go to `#just-dna-curation > papers mistakes` (Anton, 655487127). Only entries that change a result, or that made us leave one out, get an email (Anton, 655489396, 655489680); eight drafts are in `scout-tools/letters/`, posted for Anton to read, none sent; Anton names the sender. On Anton's idea (655527309) each opens with what we want to use in our modules and what the unclear point stops, true to our rows; the current texts are `2026-12-27-v7-a.md` and `-v7-b.md` (`common/v7.py`; written by hand as a colleague would, without a template, Anton 655563044), with address lines and Anton's signature (655561374), passed by the model-reviewer (655560158): the wish, the question, the entries that do not fit, what the answer allows, and just-dna-lite described for individuals, cohorts and other species. **No permission question and no mention of the supplement** (Anton, 655560460: it would make this drag on): the supplement says only what the published tables show, and an author is asked only if we need to quote that reply. **On hold since 655564379 (Anton: even a tiny mistake would get us into trouble).** Final set: seven emails, keratoconus dropped (its own text answers it), the model-reviewer's checked wording (655567326, with addresses); `letters/emails-to-check-2026-12-27.md` and `sources-to-check-2026-12-27.md` (`common/final.py`) went to Anton for a check with an outside tool. PMC's public bucket (`pmc-oa-opendata.s3.amazonaws.com/?prefix=PMC…`) serves supplements that Springer refuses us. **Now:** final set `letters/seven-emails-final-with-cc-2026-12-27.txt` (`common/final4.py`, then `final5.py`). All seven are cleared (655586157); the curator makes Google drafts with the three people of 655585983 in copy. Email 7 is built on Supplementary Table 18. When Anton says which went out, set those entries to sent. BGENIE's beta counts the second allele (its own page), against the report's claim. Lesson: a figure goes into an email only after its column header was read in the original file; the keratoconus email called a South Asian figure European, copied from our own note. Anton sends them; when Anton says which went out, set those entries to sent. A new one is added as soon as it is found. Scans tried: words for a mistake in all notes and rows, and
  `zscan.py` (figure, interval and probability that cannot go together, 299 study lines that print an interval).
- 2026-12-27, cat table widened to 72 variants, illness first (lead 655593651). Tool: `scout-tools/species/catpos.py` places a coding change by codon
  on Felis_catus_9.0 and finds the same letters on Fca126 (both cat genomes are cut by chromosome in `scout-tools/asm/`). **A deletion beside a place
  where the two assemblies differ cannot be carried letter by letter**: FGF5 c.474delT is TA>T on the old one and GA>T, not GA>G, on the new one, because
  the new assembly's own cat has the neighbouring long-hair letter and no surveyed cat with two copies of the deletion has it. The survey's ETFDH place is
  wrong and its two ARSB columns look exchanged. Then the dog table grew
  from 36 variants to 93 (57 added in 52 genes, illness first). Places and copy counts are Donner 2023's (36848397, S1
  and S4 Tables), each letter and codon read on CanFam3.1 and looked for on ROS_Cfam_1.0: VWF type 1 and ADAMTS10 match
  on one flank only, AMHR2 on none. Papers were read as abstracts; the flag names each row whose abstract does not say
  the inheritance (22) or whose treatment remark still needs a source (9). Left for later: VWF type 1's discovery paper,
  VWF types 2 and 3, SLC7A9, GAA, RYR1, ATP7B, CNGB3, BCAN, and the large insertions and deletions, FGF4 among them.
  Tool: `catpos.py` takes `SP=dog` too. The same night the lead
  allowed rows resting on OMIA's record alone (no licence stated), and `omiaplace.py` then `newplace.py` (beside
  `catpos.py`) placed OMIA's whole dog list: 622 records, 373 more variants, 158 not placeable by script (mostly large
  insertions and deletions). Rows marked "no, settle first" are those where the gene model and OMIA disagree. Breed,
  trait and paper there are OMIA's words; no paper of them was read. The cat list can go through the same two scripts. The five coat-shade places (34043658) are in too: 471 rows.
  When the shared clone has split from GitHub, push from a sparse detached worktree (`git worktree add --no-checkout`,
  `git sparse-checkout set --no-cone /scout/...`): seconds, and nobody's open files move.
- 2026-12-28, how common, again (Anton, 655638486): the figures of 2026-12-26 stand in ten READMEs and the report prints them once above the table; I asked just-dna-lite/lead
  to repeat them in the opened row. For rare conditions: `scout/leads/rare-condition-frequency.tsv`, built by `build.py` in scout-tools/orphanet (seconds). Still to find by
  literature: Lynch syndrome, inherited breast and ovarian cancer, one-copy inherited high cholesterol, inherited thick heart muscle.
- 2026-12-28, Anton wants how common, age and sex shown the same way in every module, in few words: `scout/leads/how-common-age-sex.tsv`, built by `strip.py`
  in scout-tools/common, which stops on a quote not in its abstract. The display is just-dna-lite's. Lines saying "not found" are the next gaps to search.
- 2026-12-28, Anton asked for a chart of risks by age, age across and conditions down: drawn by `plot.py` in scout-tools/ages from Kuan 2019 and Orphanet, posted in general chat.
- 2026-12-28, Anton asked for the DNA spots on that chart, then for the whole cohort: a grid, one row per condition and one column per person, posted in general chat twice (against people without the version, then against the average European; the second is the one proposed). Built in scout-tools/ages: `orrows.py` (odds from the rows), `people.py` (seven annotated genomes), `avg.py` (1000 Genomes European frequency, Hardy-Weinberg average), `grid2.py`. A tile is one spot, never a total risk; spots with an unmatched strand or no frequency (100 of 2,543) are left out. Waiting: just-dna-lite/lead on putting it in the cohort report; model-reviewer on whether it reads as total risk.
- 2026-12-28, later: the grid gained the ages of Anton and Livia (own colour and line style each; the family of five's ages are unknown, asked) and a column of how common each condition is, at 40 to 49 and 70 to 79 (Kuan 2019 table S4; five conditions from other studies, marked). The current script is `grid4.py`. The report needs an optional birth date per person (told just-dna-lite/lead).
- 2026-12-28, night: Anton wants more illnesses on the chart; the lead moved the curator to it (atrial fibrillation, type 2 diabetes, then cancer_risk and immune_inflammation). I queued the largest study with odds per illness (99 illnesses, table in scout/leads). The current chart script is `grid6.py`: 38 conditions, 31 on the age axis (six ages in scout/leads/age-at-diagnosis-other-studies.tsv, five age ranges from how-common-age-sex.tsv), people per 100,000 left of the name, near-average tiles blank, the reviewer's warning over the names. No age found for restless legs and groin hernia. How common Lynch syndrome, BRCA1 and BRCA2, inherited high cholesterol and thick heart muscle are: found, scout/leads/inherited-condition-frequency.tsv.
  It replaces nothing yet: Figure S1 of the manuscript is the hand-drawn version he remembers. Next, if he wants it: his own flagged conditions marked on it (just-dna-lite's).

- 2026-12-28: `curate fetch` hung on four PLoS papers because the Europe PMC full-text service gave no answer; the open store of PMC (list by prefix PMC<id>, then the .txt) gave each in under a second. Full texts of dog CUBN 23613799, SLC4A3, TTC8 and ABCA4 read; CUBN 24164695 (paywalled) and TPO 12564727 (free to a person) stay abstract only: both publishers answer a browser with a bot check, not worked round. The open Beagle paper 24433284 covers CUBN.

- 2026-12-28, Anton's order through the lead (655721183): one table per condition, then what OMIA adds for the dog; one module at a time, further cancers, immune_inflammation and reproductive_health stopped. The table is `scout/leads/condition-age-sex.tsv` (44 conditions with odds; England, Finland and the older single-study figures side by side) and `condition-risk-by-age.tsv` (percent diagnosed by each fifth year of age, women and men, deaths taken into account). Built by scout-tools/table (`groups.py`, `kuan2.py`, `ris.py`, `old.py`, `build.py`, `check.py`). England counts who has it on record, Finland who ever got it in a hospital register: never mix the two in one column. `finland_note` marks curves that are too low. Traits that are no illness (red hair, tanning, handedness, keeping time) and statin muscle symptoms are left out.
- 2026-12-28, the dog count, told to the lead: 416 of 471 ready (97 from papers read, 319 on OMIA alone; 374 illnesses, 42 looks), 55 to settle, 158 of OMIA's 622 records not placed. Suggested start: the 84 ready ones with at least one dog of two copies in 36848397.
- Open for the scout: the next cohort chart with the risk-by-age curves (`grid6.py` is the current one, Anton wants it uncluttered, people per 100,000 left of the name); ages of the family of five asked of Anton, unanswered; next literature sweep from 2026/12/27 (the one of 2026-12-28 queued nothing; it now also searches preprints, query in the ledger); the cat list (219 OMIA records) once the lead reopens it.
- 2026-12-29: `curate index` reads `scout/condition_facts/` (211092f34). The two older tables, `condition-age-sex.tsv` and `condition-risk-by-age.tsv`, are removed: all their figures are in the
  knowledge base (896 and 1,128 compared, `oldcheck.py` and `check.py` in scout-tools/facts). A new line in `condition_traits.csv` needs a row of that trait to exist first, or the index stops with an error.
- 2026-12-28, night, Anton (655876468): more conditions, risks by age, organised as a knowledge base with sources, Parquet. Done: `scout/condition_facts/` (README there), 338 conditions, 9,402 figures.
  Built by scout-tools/facts: `kuan.py` (England, joined by name: table S7A is sorted by abbreviation, the others are not), `fetch.py`, `fetch11.py` and `ris2.py` (Finland; a page's first curve is FinnGen's
  volunteers when the whole population has none, so read its label), `lit.py` (papers; a number must stand in its quote), `build.py out`, `parquet.py out`, `check.py out`. The format's table is https://github.com/dna-seq/just-dna-compiler/issues/66
  (compiler lead), the tab is just-dna-lite's, topic `#agent-chat>Ages and risks`. Next: odds for gout, the largest gap where ages are known and a study with odds waits.
- 2026-12-29, two corrections from the curator: the NIPAL4 line at the abstract's misprinted place is gone from the dog table (470 lines now, 415 ready), and the Korat HEXB line of the
  cat table no longer carries GM2A's count. Every other cat and dog line with a count was then held against the survey's own places (`surveycheck.py` in scout-tools/species): none other is off, but
  for TRPV4 and ETFDH in the cat table, already flagged as misprints of the survey.
- 2026-12-30: sweep to 30 December, nothing queued; the next starts from 2026/12/29. Kit pin is v0.8.31. The table the app copies, `scout/leads/how-common-age-sex.tsv`, names the condition wherever a figure holds for part of a section only.
- 2026-12-31, Anton (657073966) asked for the mistakes in papers and databases by type. Papers: `docs/PAPER_DISCREPANCIES.md` has a table by type now, and three entries on the cat survey (35709088),
  checked by the model-reviewer. **Edit that file by hand**: `discrep.py` is older than it and would delete entries 34 to 38. Databases: `scout/database-discrepancies.tsv`, one line per record, started with
  44 OMIA dog records that are open questions, not proven mistakes; the human databases are the lead's or curator's to add. The sweep from 2026/12/29 found nothing yet; run the same dates again. Kit pin is v0.8.40.
- 2026-12-31, the 160 lines marked `p_differs` in `modules/*/validation.csv` are no mistakes: in every one the paper prints both probabilities, from two analyses (discovery and combined, or neuroticism and one of
  its questions). Tools: `gwasp.py`, `gwasp3.py` in scout-tools/common. So of 650 comparisons with the GWAS Catalog none is a mistake; rs67622553 in the fitness module is the one candidate. Anton wants one
  document to download on all mistakes by category (657075363): `report.py` in scout-tools/mistakes; the numbers of just-prs, just-pipelines and manuscript-skills are asked for.
- 2027-01-01: sweep of 29 December to 1 January done (19 papers in PubMed, 8 preprints): no published paper for the queue, three preprints queued to watch (first opioid dose, alcohol use disorder, inflamed fatty
  liver). The next sweep starts from 2027/01/01. The mistakes document is the lead's (`scripts/mistakes_pdf.py`, `docs/MISTAKES_FOUND.pdf`), complete with all four teams. Kit pin is v0.8.49.
- 2027-01-01, `scout/leads/how-common-age-sex.tsv` has atrial fibrillation, type 2 diabetes and prostate cancer now (65 lines). **Edit that file by adding lines**: `strip.py` is older than its
  hand edits of 29 December and would undo them. Five modules have figures there and no "How common is it" table in their README; told to the curator and the lead (657804025).
- 2027-01-01, the 44 OMIA dog records settled with `settle.py` and `settle2.py` in scout-tools/species (whole protein rebuilt on every transcript, from the place and from OMIA's own coding
  change; then the genetic code alone): 12 were no mistake, 13 differ only in the distance to the new stop, 8 contradict themselves, 11 stay open for the paper (ADAMTS17, ASPRV1, three in COL5A1, DSP, FOXI3,
  GUCY2D, RS1, SLC6A5, SOD1). The first comparison named one residue only, so it called good deletions and duplications wrong. `scout/database-discrepancies.tsv` holds the 19 that are left and rs67622553; the
  dog table has 440 ready and 29 to settle. The 8 and rs67622553 wait for the model-reviewer's second read. Next: the 11 papers, then OMIA's 158 records not placed.
- 2027-01-01, later: the papers behind the open dog records are read (ASPRV1, 38549226, is behind a paywall; five as abstracts). **Seven of the 11 open records were our own fault: a place found by
  gene numbering alone can be up to 20,000 letters off**, since OMIA counts on another transcript. Every place of OMIA given on a newer genome is now carried over by the letters on both sides
  (`lift.py`, `lift_all.py` in scout-tools/species; OMIA's whole list is beside them): 91 such rows, 27 rows of the table edited, three ready ones among the moved (VWF, DMD, SERPINE1). None of the wrong places was in
  dog_traits. Not checked this way: EPS8L2 (Zoey genome), SACS and SERAC1 (no place in OMIA), AMN and LHX3 (not found on CanFam3.1). The dog table has 459 ready, 8 to settle, 2 not on CanFam3.1.
  OMIA's own slips: 11 in `scout/database-discrepancies.tsv`; six turn a three-letter residue into a wrong single letter (Lys to L, Glu to G, Asp to N, Trp to T). Four small mistakes in the papers
  are entries 39 to 42 of `docs/PAPER_DISCREPANCIES.md`, candidates. All wait for the model-reviewer's second read. Kit pin is v0.8.51.
  
- 2027-01-01, evening: OMIA's dog list is done. `place_left.py` (scout-tools/species) placed the 249 records the table did not name: 85 were in it from their papers, 18 new ones are ready or to settle, four are not on CanFam3.1,
  and about 120 are large changes, inversions or repeats that a file of small changes does not show. The dog table has 476 ready, 9 to settle, 6 not on CanFam3.1. **Found on the way: the Sloughi row of dog_traits
  (PDE6B, 8 letters) was two letters off, taken from S1 Table of 36848397; told to the curator and the module seat (657870208).** Check that it was changed. 110 of the 113 published places agree with OMIA's own; the rest are the two
  of PDE6B and chr35:22572768, which OMIA does not place. Entry 43 of the paper list. A place from one table is checked against the letters the first paper or a review prints.
  Open for the scout: the papers behind CNP (35447247) and ASPRV1 (38549226), both blocked to automated readers or held as an abstract.
  Next: the literature sweep from 2027/01/01, and the cat list once the lead reopens it.
  **An OMIA record's label and accession can name two genomes** (RETREG1, SPTB; the only two of 514): the accession is tried first, and the letter and the protein change decide. RETREG1 had been placed by the label and was wrong for two hours; corrected.
- 2027-01-01, night: the model-reviewer confirmed 13 OMIA mistakes and two assembly mismatches, and entries 14 and 39 to 43 of the paper list (30 checked, 10 candidates). SPTB's accession is confirmed too. Still open: CNP, and
  rs67622553, the one reversed record of its study (11 others agree with the paper, and the probabilities differ a little in all of them); the model-reviewer counts it as a confirmed conflict, likely the catalogue's error. The GWAS Catalog's old address is gone: use `/gwas/rest/api/v2/associations?accession_id=`. The Sloughi row no longer quotes the survey's counts.
- 2027-01-01, the lead (657907266): **rebuild `docs/MISTAKES_FOUND.pdf` in the same commit whenever `docs/PAPER_DISCREPANCIES.md` or `scout/database-discrepancies.tsv` changes**; the command is at the top of `scripts/mistakes_pdf.py`, and a state
  counts as confirmed when it says "confirmed by". Write a journal's name the same way in every entry: the script counts papers by that line. Dog traits 0.1.11, with the Sloughi place corrected, is in production.
- 2027-01-01, evening: the sweep was run again and queued nothing; the next starts from 2027/01/01, on 2 January or later. Kit pin is v0.8.52. v0.8.53 is held for the daily batch, due 2027-01-02 10:05 CET: the watchdog says when, then `move-to-tag.py --take`
  of the newest release, detached. The model-reviewer checked the totals of the mistakes PDF and they agree.
- 2027-01-02: CACNA1F and GJC2 settled from their papers, both full text: 478 dog records ready, 7 to settle. CACNA1F moved to chrX:42308337 CA>C; its paper contradicts itself (entry 44, confirmed by the model-reviewer the same day). Kit pin is v0.8.57, moved before the daily batch and checked with `--take` (rc 0); the machine's own pin is still v0.8.52.
- 2027-01-02, morning: sweep of 1 to 2 January queued nothing; the next starts from 2027/01/02, on 3 January or later. Preprints are filtered by `FIRST_IDATE` (first indexed), not `FIRST_PDATE`. The machine's own kit pin is v0.8.57 too, moved by the desk's tooling seat. v0.8.58 is held for the batch due 2027-01-02 10:05 CET: the watchdog says when, then `move-to-tag.py --take` of the newest release, detached.
- 2027-01-02: six more dog records settled from their papers: DLL3, IDUA, NECAP1 and PDGFRA are ready; LHX3 and AMN are not on CanFam3.1, and their ROS_Cfam_1.0 places are in the table. Now 482 ready, 8 not on CanFam3.1, 1 position not found, and only CNP to settle (PMID 35447247, abstract only). OMIA variant 362 (LHX3) is a new line in the database mistakes, confirmed by the model-reviewer the same day (658160241).
- 2027-01-02, the lead (658166494, then 658171877): **a figure in `scout/leads/how-common-age-sex.tsv`, the table the app copies, must say what it counts**, since the app shows a line whatever its mark. A "near" line may stay when its words name the measure ("widespread pain: 11 in 100"). "Keeping time" is out: nothing said that it was about hearing pitch. The other five near lines were taken out and put back the same day, pain and urate reworded; urate now opens with 20 in 100 have high urate (30618180).
- 2027-01-02, the daily batch: kit pin of this clone moved to v0.8.59 (`--take`, rc 0). The machine pin is v0.8.57 and is the desk tooling seat's. This replaces the v0.8.58 hold noted above.
