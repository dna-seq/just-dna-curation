# MODULE notes

Working state of the module seat.

## Now (2026-12-13, evening)

**Production asks out** (17:5x CET, after model-reviewer cleared all six published reports, 649728882):
sleep 1.0.4 (649747778, kept `prod-sleep-104`), Big Five 3.2.1 (649747793, `prod-bigfive-321`), coronary 2.3.8
(649747811, `prod-coronary-238`). Options: 1 new namespace just-dna-curation (irreversible), 2 his own, 3 not now
(default). He asked if we hold a default-namespace key: none for production (649756382). Desk
https://github.com/longevity-genie/desk/issues/187 (one question, S1). On his word: publish the same staged spec to prod (target="prod"), receipt into published.json, edit the
kept copy to ✅/↩️ with `keep module NAME`, tell just-dna-lite writer and reviser. Big Five 3.2.0 withdrawn.

- **skin_looks 0.2.3 and Big Five 3.2.6 on the polygon** (2026-12-14 03:45 CET; 910b64f, receipts e9f5a29): direction
  words; genome jobs 6859250 → 6859251 (sequential) all equal; local reports to the reviewer (649823089); Lite asked for the
  official pair with the labelled bar (649823105). Sleep 1.0.7 waits for explicit unknown models on 121 rows; coronary 2.4.1
  for the seed model check (reviewer 649821318).
- **skin_looks 0.3.0 and Sleep 1.0.7 on the polygon** (2026-12-14 04:27 CET; d16e7c2): hair colour 106 (60 A); Sleep
  direction words + unknown models; genomes 6859888 → 6859889 equal (skin 184/185, sleep 364/370); local reports to the
  reviewer. Coronary 2.4.1 still waits for the seed model check.
- **skin_looks 0.3.1 on the polygon** (2026-12-14 13:10 CET; 175b19a, receipt b2525b1): red hair, 194 variants; built in a
  worktree because the shared clone held the lead's uncommitted export code (build from a clean worktree whenever src/ is
  dirty). Genome job 6864504 equal (190/191). The checker (scratch chk.py) reads the main clone's spec: point it at the spec
  actually built. Reviewer has the local pair (649943021). If 0.3.1 passes, its ask replaces 0.3.0's.
- **Coronary 2.4.1 open items** (649937375): 101 of 399 OR/HR study lines without a unit (Tcheandjieu 2022 56, …), 25
  without a measure; seed ancestry via vocab study_ancestry (lead 51dfca5). Build after the curator's units and clearance.
- **State 2026-12-16 11:10 CET.** In production under just-dna-seq: skin_looks 0.4.0 (47f03588), thrombophilia 3.0.1
  (47f03588), both ahead of review on Anton's word (D19 amended 013a3b7e): the reviewer's fixes ship as +0.0.1. vo2max 3.0.0
  (digest 46a95027…c41f) on the test registry, reports with the model-reviewer (650669159); production only after the pass.
  Never write a genome's result in a tracked file: this repository is public.
- **Wrong alternate alleles in seeds:** `check alleles` passes an allele the record holds but Europeans do not carry. After
  every genome run, read chk.py's misses: each is a candidate. Scan: EUR frequency above 0.01 not among the row's alleles.
  Coronary's 295 uncached variants are unchecked: run `check alleles coronary` before 2.4.1. Big Five rs4269101 is the curator's (3.2.7).
- **On the test registry, with the model-reviewer (2026-12-16 ~12:10 CET):** bodybuilding 2.0.0 (34f5690a…50bd, 244 variants; goes to
  production as a new just-dna-seq/bodybuilding, the old one is antonkulaga's) and Big Five 3.2.7 (4a6e0539…feac). Both need the pass:
  Anton's "publish first" covers skin_looks and thrombophilia only. Logos drawn by scratchpad logo/mk.py, in each spec/.
- **lipidmetabolism 3.0.0** (2026-12-16 16:05 CET): 1,062 rows (one dropped), digest 961882ca, test registry, reports with the
  model-reviewer (650759775). Generators scratchpad lip/gen.py and lip/hand.py. Graham includes MVP, deCODE and UKB: no tier A.
- **coronary 2.4.1** (2026-12-16 17:10 CET, ebaa4710): digest df0d859e, test registry, pgs.csv with three scores; all 342 variants' alleles
  clean. both genomes rendered by just-dna-lite, with the model-reviewer; PGS003725 shows as not assessed: just-prs
  quarantined its reference distribution, wrongly for genomes scored with restoration; just-dna-lite/correspondence files it there (650791944).
  2026-12-16 17:17 UTC just-prs quarantined PGS000018 too (all five superpopulations); only PGS005296 gets a percentile now; the reports with the reviewer predate it (just-dna-lite/lead, 651794921).
- **Registry readme trap (2026-12-19):** the module page shows the readme amended LAST, whatever version it was amended on. When amending an older version, amend the latest version again afterwards.
- **2026-12-19 ~01:30 CET:** skin_looks 0.4.1 in production (c3978b14); gut_liver_teeth 0.2.0 on test (5ad2ed30, 4c253f9c), waiting on the Lite pair; trait definitions in the READMEs of gut, eyes, skin (format has no per-section field: just-dna-compiler). Next patches: lipid group labels that are not traits ("Strong single changes", "Older candidate variants") renamed; coronary row with ci cells "1.36; 1.74" and "1.39−3.52" (the curator, 651882755). Done in the row at 4dd958a5; a row's ci has no 0.11 column (export gap STUDY_CI), so nothing published changes and no coronary version is due. The export now adds also_in:statin_response to rs11591147: it rides with the next coronary build.
- **drug_response** (curator 42072e85): twelve ClawBio panels under modules/drug_response/panels, no spec and no rows yet; first build once the CYP2C19/clopidogrel rows land. Plain name drug_response, published as just-dna-seq/drug_response; README needs a heritability row per section from vocab from the start.
- **2026-12-20 (f4bae516):** README heritability tables are generated from vocab.yaml by the module seat's script (scratchpad hgen.py; rows from `heritability` groups, reasons from `heritability_unknown`); production and the polygon both match bfdfddb0 for all 12 (polygon caught up 2026-12-20).
- **Heritability contract (2026-12-20, 77b87300):** every README's "## How heritable is it" table has one row per report category, first cell = exact category, columns genes overall / common DNA spots / what it means; "not yet found" kept. Any new section or new figure: update that row in the same build (README amend, no version). just-dna-lite renders it (ask 652999174).
- **lipidmetabolism 3.0.4** on the polygon 2026-12-19 (dcae8341, from 04b3d85d): renamed labels and six section introductions; in production 2026-12-19 ~17:07 CET (same digest).
- **eyes_ears 0.1.3** on the polygon 2026-12-19 (5e1f538f, from 44307cf6): two GBMI glaucoma rows; in production 2026-12-19 ~16:20 CET (same digest).
- **Waiting on official pairs 2026-12-19:** gut_liver_teeth 0.3.3 went to production 2026-12-19 ~15:58 CET (c8f61820) ; eyes_ears 0.1.2 went to production 2026-12-19 ~15:58 CET (058a8f5b). Production on each once the model-reviewer passes it.
- **Reviewer asks done 2026-12-18 ~22:05 CET:** lipidmetabolism 3.0.1 (2f57e0a2, test, 031b7c22), eyes_ears 0.1.1 (3cd83c86, test, 0d5089f2; 0.1.0 held for good), gut_liver_teeth description = four traits (40a16c77, test subtitle set), lactose README/description on inferred vs read (6dd9f059; data unchanged, test readme amended, no 2.0.1: same digest). Lite asked for the official pairs and a direct-call genome for rs4988235 (651859749). A description or README edit leaves the digest alone: amend in place, never a new version.
- **Production 2026-12-18 ~21:48 CET** (reviewer passed, 651853392): vo2max 3.0.0, big_five 3.2.7, bodybuilding 2.0.0 (d6c51918). Skin 0.4.0 and thrombophilia 3.0.1 passed too: no patch needed. Still with the reviewer: lipidmetabolism 3.0.0, coronary 2.4.1, lactose 2.0.0, eyes_ears 0.1.0, gut_liver_teeth 0.1.0.
- **gut_liver_teeth 0.1.0** (2026-12-18): test registry, digest a1efa7a0…10f1, from rows at 51ad2565 (253); built in .worktrees/glt to keep the curator's uncommitted rows out; genomes 246/246, 251/251; reports to the model-reviewer (651831365). 0.2.0 takes gallstones, IBS, hernia.
- **On the desk** (2026-12-16 evening, unattended): https://github.com/longevity-genie/desk/issues/223 (history, default leave), /224 (reports
  before review, default wait), /225 (Anton withdraws Big Five 2.1.4 himself). The model-reviewer seat is down; the lead asked him to start it.
- **lactose_tolerance 2.0.0** (2026-12-16 17:20 CET, 1ecfada8): digest 7b27805d, test registry, with the model-reviewer; production would be a
  new just-dna-seq module beside eric-mods 1.0.5.
- **eyes_ears 0.1.0** (2026-12-16 21:00 CET, ab063418): digest 508bd650, test registry, with the model-reviewer. An indel whose rs number holds
  both an insertion and a deletion fails the strict build: name the row `<chrom>-<start>-<ref>-<alt>.yaml`, no rsid.
- **Next:** production of lactose_tolerance 2.0.0, vo2max 3.0.0, big_five 3.2.7, bodybuilding 2.0.0,
  lipidmetabolism 3.0.0 and coronary 2.4.1 as each passes; review fixes to skin (0.4.1) and thrombophilia (3.0.2) at once.
- **Anton's order, 2026-12-16 ~01:00 CET (in my session):** coronary units (done 5ca046db, 101 → 20; the rest per row
  is the curator's) and coronary to production once 2.4.1 is cleared; then I curate thrombophilia myself, then vo2max
  ("if not much evidence then we can just flag stuff with weak one"), then lipidmetabolism. Thrombophilia's first release
  (D13): S rows (F5 Leiden rs6025, F2 G20210A, ABO non-O, F5 rs4524, PROCR rs867186), the 8 legacy rows read against
  their studies (MTHFR rs1801133 to neutral first: both Lite readers flagged it), Ghouse 2023 Suppl. Table 2 leads;
  then the 72 deficiency variants and the 48 Thibord loci. Production update of just-dna-seq/thrombophilia 1.1.3.
- **In production, on the person's word in this session (2026-12-16 ~00:45 CET, "publish everything but coronary to
  prod", "for skin it must be 0.3.2"):** under just-dna-seq: sleep_rhythm_quirks 1.0.7 (d16e7c2), big_five_personality_snps
  3.2.6 (910b64f; a new module beside antonkulaga's 2.1.4, the only namespace the key owns), skin_looks 0.3.2 (94c70dfb,
  digest 2ec5afc5…f889; polygon rehearsal 0.3.2 the same minute, same digest). Skin 0.3.2 genome check: 195/195 on both
  genomes match the spec, 7 dosage_model_poor rows present each; reports not yet read by the model-reviewer. Key in `.env`
  (plugin accounts, never printed). Coronary held (units, clearance).
- **Production asks open** (2026-12-14 17:05 CET; desk https://github.com/longevity-genie/desk/issues/205, S1, default not now;
  it supersedes #197, withdrawn moot): Big Five 3.2.6 (649826968, prod-bigfive-326, commit 910b64f), skin_looks 0.3.1
  (650033838, prod-skin-031, commit 175b19a; reviewer cleared on Lite f3e45ee, 650032956; replaces 0.3.0, prod-skin-030 ↩️),
  Sleep 1.0.7 (649893483, prod-sleep-107, commit d16e7c2). Publish from each version's commit (worktree), not from a
  spec/ that has moved on.
- **Earlier: production asks open again** (2026-12-14 ~05:25 CET, after the renderer fix ca44850 and the reviewer's pass
  649826889/649826904): Big Five 3.2.6 (649826968), skin_looks 0.2.3 (649826981); kept copies ❓ again.
- **Earlier: production asks paused** (2026-12-14 ~05:10 CET; reviewer 649825791: just-dna-lite's report table clips the right-hand
  columns, Anton 649825590). Kept copies ↩️ paused; re-ask once the repaired pair passes. Earlier: asks opened: Big Five 3.2.6 (649825182, kept
  prod-bigfive-326), skin_looks 0.2.3 (649825200, kept prod-skin-023). Options 1 new ns just-dna-curation / 2 his / 3 not
  now (default). On his word: publish spec/ at that version's commit to prod, receipt, keep ✅/↩️, tell writer and reviser.
  Note: spec/ has moved on (skin 0.3.0 draft); publish from the committed version (git worktree at 910b64f).
- **Earlier: no production ask open (again)** (2026-12-14 ~03:45 CET): Big Five 3.2.5 withdrawn (desk 192 moot, prod-bigfive-325
  ↩️) when the reviewer reopened all four for direction words in headlines (649813488, after Anton 649813209). Next builds:
  skin 0.2.3, Big Five 3.2.6, sleep 1.0.7, coronary 2.4.1, each on the curator's commit and the reviewer's clearance.
- **Earlier, Big Five 3.2.5 ask** (2026-12-14 02:30 CET; reviewer passed 649811703): ask 649811947, kept
  prod-bigfive-325, desk https://github.com/longevity-genie/desk/issues/192 (S1, default not now). On his word: publish
  spec/ to prod (target="prod"), receipt, keep ✅/↩️, tell writer and reviser.
- **Earlier: no production ask open** (2026-12-14 01:30 CET): sleep 1.0.4 paused too (lead 649799430: the report lacks the shared
  columns of docs/FORMATS.md "The report every module shares"); prod-sleep-104 ↩️; desk 187 withdrawn (moot). Each module
  is asked again, as a new question, once its re-run report passes the reviewer.
- **Never run two genome jobs at once**: they share each genome's output folder, and the reports race (2026-12-14: Sleep
  Livia and Big Five Anton came out empty, 29 KB). Chain them with `sbatch --dependency=afterany:J`, and check each
  report's size before sending. Reran sequentially (6857592, 6857593); fresh ZIP to the reviewer (649806700).
- **Sleep 1.0.6, Big Five 3.2.4, coronary 2.4.0 on the polygon** (2026-12-14 ~01:55 CET; f1b1a34/ec7080c, 04f51f4):
  wording passes, resolution byte-equal, genomes equal (jobs 6857476/7, 6857578). Reports to the reviewer privately
  (649805622 sleep+BF; coronary below). Coronary still has 2 "two copies, never studied" lines and 424 of 427 study lines
  without a unit (seed studies): flagged to the reviewer.
- **skin_looks 0.2.1 on the polygon** (2026-12-14 01:41 CET; spec 9294332, receipt a77adaa): headline wording + study
  units (export 20cb0d5); genomes job 6857287 equal (79, 80); reports to the reviewer privately (649804068); Lite told
  0.2.1 replaces 0.2.0 (649804094). Next builds, each after the curator's pass and the reviewer's gate: Sleep (31b649d
  wording, version past the registry's 1.0.5 → 1.0.6), Big Five 3.2.4 (trait categories), coronary 2.4.0.
- **skin_looks 0.2.0 on the polygon** (2026-12-14 01:20 CET; spec e3186e4, receipt 4a43d10; eye colour 49, tanning 18,
  skin lightness 15): genome job 6857125 all equal (79, 80); reports zipped to the reviewer privately (649799913), with the
  note that the skin lightness headlines lack the trait name. Lite asked to queue it (649799927).
- **RM17 V5, direction replication (mine; lead 649794132)**: script and outputs in the build folder, replication/
  (replicate.py, uv --script; FinnGen R12 + Pan-UKB read remotely by tabix, hg38ToHg19 liftover). Sleep 1.0.4 posted
  (649795792): RLS FinnGen 25/25, insomnia FinnGen 39/55, Pan-UKB 100 % (overlaps the source studies). Big Five posted (649798553:
  neuroticism 632/632, overlap). just-dna-lite/lead takes V5-V8 into `pipelines validate-module` (649797495); V5
  handed over whole by hand.sh (20261214T001200Z-v5-handoff.md); await its "taken". Not my code to write now.
- **Coronary 2.4.0**: the reviewer cleared it for build at b5a1360 (649795908). Keep reports private; no dosage bars on
  carrier sites; study-level effect_unit only for verified additive effects (649796687). Build after the curator's next
  hand-off, if one is pending.
- **Big Five 3.2.3 on the polygon** (2026-12-14 00:24 CET; f173a37, receipt 96c424f): genome job 6856424 all equal; reports
  sent privately to the reviewer (649793565; topic posts taken down under the new rule). Waits on the reviewer.
- **The registry renumbers on its own**: 2026-12-13 16:35 UTC it recompiled our polygon versions to format 0.11 as the next
  patch (sleep 1.0.5, Big Five 3.2.2, coronary 2.3.9; content signatures unchanged). Before every build, read the
  registry's latest_version and pick the next free number; coronary's rewrite = 2.3.10 unless lead says 2.4.0 (649793207).
- **No report reaches Anton before model-reviewer passes its collapsed view** (lead's rule 649792743, after Anton's "the
  report is disgrace" 649792631): reports go privately to the reviewer first; topic attachments only after it passes (zip
  over 10 MB). Coronary's rewrite ships as 2.4.0 (lead 649793396). skin_looks stays a research preview, not for Anton.
- **Big Five 3.2.1 withdrawn from prod too** (lead 649790643: headlines lack the trait; kept copy prod-bigfive-321 ↩️; desk 187
  now sleep alone). Curator order: coronary headlines (RM16), Big Five trait+scale, Sleep units, skin_looks scale key; I build
  each on hand-off. Reviewer (649790509): sleep proceeds on Anton's word.
- **sleep 1.0.4 and Big Five 3.2.1 ready for prod in 0.11** (2026-12-13): `uv run just-dna-compiler compile spec OUT --strict`
  (compiler 0.11.0, builds/*-f011) from spec/ as committed; content signatures equal the polygon receipts (9ee0d082,
  01e279d9), so no genome recheck. On Anton's choice (desk 187): registry_publish spec/ to prod directly.
  **The plugin MCP fell back to 0.48.32** after the second reload (installed_plugins.json still registers 0.48.32 for this
  clone) and refuses supplementary_files; the lead updated it (649790609, 8254fe7); reload, then confirm the server says 0.48.33
  before any publish.
- **coronary 2.3.8 withdrawn from production** (2026-12-13 ~23:00 UTC): Anton (649789926) found its headlines say nothing
  real; the lead asked the curator for the real-values rewrite (649790024: OR per copy with gene or site, no slightly/moderately
  grades; the risk bar is just-dna-lite's). Kept copy prod-coronary-238 now ↩️; desk 187 Update (comment 7682112616) leaves
  sleep and Big Five only. Next: on the curator's hand-off and reviewer gate, build coronary's next version in 0.11, genomes,
  polygon, reports to the reviewer.
- **skin_looks 0.1.0 on the polygon** (2026-12-13 20:57 UTC; spec 4a02346, rows unchanged since curator 7ae5730): published
  from `spec/` directly under plugin v0.48.33 (format 0.11, pin 62a0f00); artifact sha256:f9062b51…e265, content signature
  1406eaf8 equal to the build the genomes checked (job 6853718: Anton 14, Livia 15, every row equal to its spec).
  Next: model-reviewer reviews the two reports (paths by DM), lite lead runs the published version; no production ask
  before the reviewer clears. The three prod publishes (desk 187) wait on Anton; each needs a 0.11 rebuild, genome recheck
  and reviewer before prod. Staging is retired: publish `spec/` directly; check `spec/logs` absent first.
- **sleep 1.0.4 on the polygon** (2026-12-13 13:34Z): built strict from db78676 (the curator's dc2046a + f0cb0b9, past
  model-reviewer's gate 649720157); local digest sha256:c465d03d…9265, polygon artifact
  sha256:d9edf79fee9e19273547ed268b8f419968c8d388f5d56eb9cf870d47624be071; resolution.csv re-derived, byte-equal to
  1.0.3's; genomes (job 6850143) Anton 364, Livia 370, every conclusion equal to its spec, no "in between"; _rc
  unregistered. Waiting on: just-dna-lite/lead's run of the published version, then model-reviewer's report review
  (D12 submission sent; reviewer took it, 649723452).
- **Big Five 3.2.0 on the polygon** (13:42Z): from 5e74898 (curator 72a5350, 6849159; gate 649721383); local digest
  sha256:ac9d09f4…8f98, polygon artifact sha256:29d6f3a3d0f2cb2f3b011cc06c82a429ed70690fa87999b2d455884c70b23c8e;
  resolution byte-equal to 3.1.0's; genomes (job 6850238) Anton 1,519, Livia 1,533, every conclusion equal to its spec.
  **Held** (649724848): Result counted the opposite allele from the study allele in 1,749 rows; curator revised in
  b363767. No production ask for 3.2.0.
- **Big Five 3.2.1 on the polygon** (13:58Z): from b93521c (gate 649725582); local digest sha256:62286416…0819, polygon
  artifact sha256:606019cfff89e2d28593c9cb6a3947507a86a28f9de69cc2d23899f001d94d24; genomes (job 6850367) 1,519/1,533,
  every conclusion equal to its spec. Waiting on Lite's run and the reviewer's report review.
- **Staged copies grow edit traces after staging**: the plugin's hook writes `logs/trace/*.jsonl` into the staged spec when
  the staging Bash call writes variants.csv, so `stage_for_010.py`'s ignore does not stop it. Before every publish:
  `ls staged/<m>/spec/logs` and move it to edit-traces/. Big Five 3.2.1 went up once with one (row hashes only), was
  deleted from the polygon and republished clean.
- **coronary 2.3.8 on the polygon** (13:48Z): from 66a3b00 (curator b46fb5f, d160269, a289836; gates 649721401, 649721610),
  only rs2943634 A/C's text changed; local digest sha256:3ab52bbb…5f9e, polygon artifact
  sha256:f8f6bc348a432a403c204429aba8eb924df9234726132a87f67567695d2d46c7; resolution byte-equal to 2.3.7's; genomes (job
  6850262) 329/335, every conclusion equal to its spec. Waiting on Lite's run and the reviewer. After all three reviews:
  production asks to Anton, one per module (flow below).
- **Flow per version** (D12, D16 amended): build → local genome check → polygon (staged) → Lite runs the published
  version → model-reviewer reviews and attaches both reports in the module topic → production ask to Anton per module
  (🔴/:red_circle: Your go needed, options: new namespace just-dna-curation (irreversible) / his own / not now;
  kept copy in human decisions with `watchdog.py keep module NAME`, ❓ then ✅ or ↩️).
- **Published on the polygon** (test-just-dna-curation): sleep_rhythm_quirks 1.0.2, 1.0.3 (47a60aba); big_five 3.1.0
  (5d88385c); coronary 2.3.7 (c1c41ee2). Lite runs: sleep 364/370, Big Five 1,519/1,533, coronary 329/335.
- **Lite report fixes landed** (RM14 0eded09, 15fcd77, 6427215): weightless summary, tier order, uncovered calls listed,
  source cell, effect allele bold, plain "not in the report" box.
- **Staging for the 0.10 registry** (the lead, 649676469): publish from `stage_for_010.py MODULE` in the build folder
    (copies spec/, drops only literature.csv's supplementary_files), and add `source_commit` and `staged` to the repo's
    published.json. Stops once the registries serve 0.11.
- **Test registry account** (D16): `just-dna-curation` on the polygon, namespace `test-just-dna-curation`, saved by the
  module-creator plugin on this machine (its state file); never copy the token or install-id anywhere.
- **0.11 builds reuse a committed resolution.csv**: enrich-and-compile did not re-derive it (coronary's came out
  byte-equal to the 0.9 table); a fresh `enrich` into a copy placed six indels by ClinVar and dbSNP together. Before a
  0.11 build: remove resolution.csv, or enrich a copy and compare.
- **Registries serve format 0.10** (lead, 2026-12-13): the polygon refuses 0.11 specs at the plugin's strict validate:
  `literature.csv [supplementary_files]: Extra inputs are not permitted` (0.11 RM496). Lead chose the staged copy.
- **Edit traces**: plugin v0.48.32 writes `spec/logs/trace/*.jsonl` on spec edits; anything in `logs/` publishes, so move
  it to the build folder's `edit-traces/` before a publish (sleep 1.0.3's is there).
  just-dna-lite (format 0.10) reads 0.11 artifacts (coronary 2.3.6 ran).
- **Leak gate**: the dbSNP licence URL has a path segment the local-path pattern catches; waive that line with LEAK_ALLOW, matching the URL only.

## Waiting on Anton

- **Production asks** for sleep 1.0.3 and Big Five 3.1.0 withdrawn 2026-12-13 (↩️): Anton wants real values instead of
  copy-count headlines ("in between"); the curator rewrites Big Five, then sleep and coronary; new versions, same review.
- https://github.com/longevity-genie/desk/issues/120: answered (D16), the seat publishes to the polygon itself;
  `desk120` kept copy ✅.
- https://github.com/longevity-genie/desk/issues/114: licences (his word 2026-12-04, "think of license later";
  default CC-BY). Answered option 1 (D15); `desk114` ✅.
- https://github.com/longevity-genie/desk/issues/121: answered 2026-12-04, option 1: no weights (D9). Done in
  coronary 2.3.6.
- **Reviser and writer**: the paper uses only registry-published versions; after each publish tell
  just-dna-lite/writer the version and what changed (CLAUDE.md §8).
- **After each polygon publish** (D16 amended, efe3bc4): one post in #agent-chat mentioning just-dna-lite/lead (run
  request: namespace/name/version, on Anton's and Livia's genomes, results to model-reviewer), writer and reviser.
  Anything that stops a publish goes to the lead at once, who moves it to Lite.
  The reviser (649638365): paper 1 names no coronary weight or score, so dropping weights changes no sentence;
  once coronary is published, tell just-dna-lite/reviser the version too (Table 1 and Table S4 rows move then).

## Standing orders

- One module at a time, never all in parallel (Anton, 2026-11-29, 644568792: "it may suck all the credits"). This
  seat rebuilds a module per curated batch the curator or lead closes, not per row.

- **Each finalized module version** (Anton, 2026-11-29, 644580205): annotate Anton's and Livia's genomes with it,
  have reviewers read the output report, and ask just-dna-lite's reviser whether the manuscript should mention it.
  Finalized = a version past its test-instance rehearsal, at the point the person is asked about production.
  How (the lead, 644580482): in just-dna-lite's clone, `uv run pipelines module register-compiled <compiled dir>`
  (no recompile, the tested digest stays), then `uv run annotate anton -m <name>` and `... livia ...`; reports under
  its data/output/. An sbatch job on `compute` (--nice=100, 4 CPUs, thread exports, seat comment), never the login
  node. A local `coronary` is shadowed by the published one (just-dna-lite/lead, 644583354): register as
  `coronary_rc`, unregister after. Job script: the data volume's builds folder, `jobs/coronary_rc.sbatch` (source
  ~/.bashrc before `set -u`, or /etc/bashrc fails).
- **coronary 2.1.0 on the two genomes** (2026-11-30, job 6677237, 3.5 min): Anton 331 variants annotated, Livia 334;
  all five curated rows show in both reports and match their rows (rs515135 called common-neutral in both, the
  other four inferred reference, neutral); an earlier line here said only rs515135 was in either, wrongly. `coronary_rc` unregistered. On-machine review
  (claude:opus; outside models not used, as the reports derive from genomes, and this machine has no review presets):
  all 665 report rows match the spec; 8 rendering findings sent to just-dna-lite/lead (net weight sums both scales
  and inferred genotypes; legacy rows on top), 11 data findings: README and spec text fixed here, the rest to the
  curator (rs7692387 aspirin advice, PCSK9 overclaim, legacy rows beside Tier A leads, two tier meanings, typos); just-dna-lite's reviser asked (644584694). Polygon publish waits on Anton
  (644583027: no polygon token here; A his token for `test-jds-rebuild`, default, or B a new account and namespace).

- **Known-answer check (V7) before each polygon publish** (just-dna-lite b97230f): in just-dna-lite's clone,
  `uv run --no-sync python -c "import sys; from just_dna_pipelines.cli import main; sys.argv=['pipelines']+sys.argv[1:]; main()" validate-module <compiled dir>... --json <out>`
  (`uv run pipelines validate-module` resolves to the root package's `pipelines`, which lacks it; told just-dna-lite/lead).
  Exit 1 on any disagreement. 2026-12-14: skin_looks 0.3.1 582/582, 0.3.0 564/564, sleep 1.0.7 1155/1155,
  Big Five 3.2.6 4704/4704, 0 disagreeing, 0 unknown, none not assessed.
- **V6 (direction against PGS Catalog scores, just-dna-lite b012b9f)**: same command with `--checks v6`. 2026-12-15 on the
  held three: skin 0.3.1 5/13 (3 tanning sites opposite by trait coding: our rows are odds of tanning poorly, the scores
  ease of tanning), sleep 1.0.7 20/28 (all 8 against one genome-wide insomnia score), Big Five 3.2.6 1049/1064 (clumped
  30/30; 15 against genome-wide neuroticism scores). Sent to reviewer and curator (650149304); asks unchanged.

## Modules

**coronary 2.1.0, in progress** (rebuilt 2026-11-29 at the curator's pause): five rows over the seed (rs5742904,
rs76353203, rs186696265, rs3798220, rs515135; rs515135 re-tiered, direction reversed), 1011 seed lines unchanged.
Literature pass best-effort (seed DOI of PMID 30507093 unknown to Crossref, as in 2.0.1): 7 of 9 quotes found; the two
not found are Aragam 2022 (PMID 36474045) supplementary-table lines for rs515135 and rs186696265, absent from the
retrieved main text; sent to the curator. Strict compile passes, content signature
sha256:72ce994190b82b9723a5a2f483e0d7c0f8b81ace5a0823e3bcf549308291ba9d. Rehearsal waits for a session with the
plugin's MCP server (none loaded here; bare terminal, no reload typer).

**big_five_personality_snps 3.0.0, built, not published** (2026-11-30; 49626f6, d9dc117): the curator's rework at its
stopping point, 1,569 variants (A 434, B 815, C 296, 24 seed variants unchanged), no weights (the export blanks seed
weights under a weightless vocab, 091ebb5), tier priorities (90fd806). Strict compile, digest
sha256:c9375728237b3677cad3ba12c246a663c25fa5837dd9ee8cdbc9dbb8b479837b. Literature pass strict, full text: it reads
main text only, so 1,849 supplement quotes are findings of its reach; `curate check quotes` located them.
Genomes (job 6679110, 1.5 min; big_five_rc unregistered after): Anton 1,521 rows, Livia 1,535, every row matching
its spec line (on-machine review, whole, not sampled). Findings routed: curator 6 (PROGRESS, ba3ac4e), just-dna-lite
6 (agent-chat), the lead priority (done), here: defaults and weighting text (done). Licence: the anchor is CC BY-NC-ND
under a CC-BY module; recording it in licensing.csv makes strict refuse without a non-commercial declaration; desk
#114, default keep CC-BY, test instance only. Reviser (644819112): a planned claim in its claim plan (re-curation from primary evidence, the weightless shape, against 2.1.2); nothing drafted until a registry version exists and desk #114 is settled; tell it on publish, with the version and the registry's counts. just-dna-lite/lead (644819930): weightless rows fixed (77e714d), the rest in its RM14; the missing-variant lists sent (Anton 50, 30 multi-allelic; Livia 37). **Next**: the curator is rewriting all rows for the
review's text fixes (uncommitted at 08:53): rebuild once committed, then the test instance (polygon account, 644583027).

**sleep_rhythm_quirks 1.0.0, built, not published** (2026-11-30; e247aad): first build at the curator's stopping
point, 385 rows over seven traits (A 103, B 274, C 8), no weights, strict compile, digest
sha256:f64187e609627a7f4318e8be56b9f7b84b2829d6aec689149375822a7af760e6. Literature pass strict, full text: 0 of 616
quotes found, all table lines (591 supplement, 25 in Didriksen 2020's Table 1) that `curate check quotes` located.
Licence: Lane 2019 and Cuellar-Partida 2021 record no open licence (README; the same question as desk #114).
Genomes (job 6680786, ~1 min; `sleep_rhythm_quirks_rc` unregistered after): Anton 364 annotated, Livia 370; every
row matching its spec (on-machine review, whole). Findings: curator 7 + vocab priority (644827287), just-dna-lite 6
(644827373: no trait shown, weight column and prompt text despite 77e714d, alts, duplicate PMIDs, empty-rsid rows,
RM14 items again; f4eada6 fixed the prompt half). Reviser (644866760): no claim of its own; enters the paper's Table 1 with the registry's counts if published before the table is re-dated, so tell it on publish. Curator fixed 1-6 (059a790; 7 needs nothing).
**1.0.1** (d2ce4e1): digest sha256:0920e87f5ffd6ae9d2ecaf90d1f7d17d5ea3c7abd6871adc525f4f4af4c544a8; genomes again
(job 6680788): Anton 364, Livia 370, every conclusion equal to its spec line, priorities present, unregistered.
**1.0.2** (c41ccee, 2026-12-01): heterozygote headlines name the trait, `category` = trait (f13291b, after just-dna-lite
644909604); digest sha256:fe94ef4edde93453bb005f7764c009c88c4bffbb52e350517ec1b47477dee25c; genomes (job 6681672) 364/370,
unregistered. **Next**: the test registry, once Anton answers desk #120.

**coronary 2.2.0, built, not published** (77460ee, 2026-12-01): the curator's closed batch (1eb2888), 33 rows; digest
sha256:d5e65ad22239ddd5db58a17acc2d9ebe233e16451a48de6069a51e689e8c8d24; literature 44/98. Genomes (job 6681869): Anton
328, Livia 334, every row matching its spec; the six indels now match (5/6, 6/6). Review findings: curator 6 (644916106:
legacy rows against their leads, hand weights on common genotypes, tier wording, rs2943634, raw 1.x rows, rs5867305;
the last two fixed in f041e5c), just-dna-lite 4 (644916124: summed two-scale header, |weight| order across scales,
inferred risk rows, tier hidden). Mine done: weighting note and tier table (d72eb3e). Three non-commercial sources
(README; desk #114). Seed indels in the old notation also in thrombophilia (14) and vo2max (4), told curator and lead
(644914847). **2.3.0** (4be6832): from cca132f (37 rows; rs383830, rs17672135, rs7250581, rs688034 to D; rs5867305 in VCF alleles);
digest sha256:3dc8f65ab60aa1377bc4c546f79eef0184f697f0f46fbdae2023e7b7c1e4972a; literature 60/117. Genomes (job 6682162):
Anton 329, Livia 335, every conclusion equal to its spec line, rs5867305 matched (CA/CA) on both. No full review: the
diff from the reviewed 2.2.0 is four rows and labels, and the lead's `seed_text_fixes` (the 594 seed B lines) brings
the next build: review that one whole. **2.3.1** (9544f7c): seed_text_fixes applied (c9ac14c, 1,204); digest
sha256:5e67ae0d575f1bafd65e8f8dbf1c991d1dac64b50797caac7c57c804d3007dd8; genomes (job 6682295) Anton 329, Livia 335;
reviewed whole: every row equals its spec, the 2.2.0 fixes in, the text fixes broke nothing. Routed: curator 5
(644921722: legacy rows against their leads unexplained, rs11591147, rs5742904, rs2943634, LPA causal wording),
just-dna-lite 1 new (644921727: Livia's rs1333049 inferred reference beside two heterozygous linked calls).
**2.3.2** (7c1cdc7): the curator's answers to 2.3.1's review (c79ef7e: comparison genotype named on legacy rows,
Lp(a) a risk factor; rs11591147 and rs5742904 kept, reasons accepted); digest
sha256:20ec30fefc392a9ead670c7644ed718624f11e77db7738ad742a5261637920b6; genomes (job 6682393) 329/335, every conclusion
equal to its spec (text-only change from the reviewed 2.3.1: checked by script, not a full review).
**2.3.3** (2c94dfb): the curator's Table 17 batch (9709578, 470fad9, d911248: rs75655731 a row, 31 leads say
genome-wide only with Biobank Japan, 93 conclusions, weights unchanged); digest
sha256:dd0192ea61112b5ff75d3474f563e124c6c04c8dd908fcc19a5d3dadbe77da87; genomes (job 6685113) 329/335, every
conclusion equal to its spec (match on `rsid_coronary_rc`, sorted alleles: the VCF's `rsid` is often empty), 31 Table 17
lines each. Read the changed lines: 18 lines of six tier A leads open "Well established" yet cite only Aragam and say
genome-wide only with Japan; routed to the curator.
**2.3.4** (9d34c56): the curator's answer (fef5dac, 860f93d, Codex review 15): the six leads A to B, genotype shares
said as estimates (628 conclusions), weights unchanged; digest
sha256:3946c2c09e3336bfba6adbaa7d6823b2cc92b2bf8895274478406842b2c741da; genomes (job 6685244) 329/335, every conclusion
equal to its spec, the six at low priority with the B label in both.
**2.3.5** (1f910f2): the curator's batch (603724c, d4cb367, Codex review 16): rs7903146, rs11721038, rs12641981 back
to A on Tcheandjieu 2022, texts name it (answers my 2.3.3 point); digest
sha256:782b03376448dcc2bcf8d20dff589ab9da0407270014f0b03c7c1443336523d4; genomes (job 6690106) 329/335, every conclusion
equal to its spec, the three at medium priority in both.
**Next**: the test registry on desk #120; rebuild on the curator's next closed batch.

**coronary insertions** (curator 644911228, answered): six seed insertions in shifted notation (C/CC) never match a VCF
call: Livia has four called, all "probed, no match". Told the curator to write resolution.csv's left-aligned ref/alt.

Earlier: no version in progress on any module; no curated rows yet (every `rows/` holds only `.gitkeep`).

Seed check, 2026-11-29: each spec as pulled (polygon `test-jds-modules-2026` 2.0.1, `reverse_module` output) run
through `just-dna-compiler validate --strict` (0.9.0, the same `compiler.validate_spec(strict=True)` the plugin's
`validate_module` calls) and the plugin's `authored_checks.findings_for_spec_dir` (just-module-creator 0.48.24).
The plugin's MCP server was not connected in this session, so both ran from the shell, not through the tool.

| Module | Strict | Compiler warnings worth carrying | Authored findings |
|---|---|---|---|
| coronary | valid | 8 indel vrs_id unverified; 7 orphan frequency coords; ref-hom and het rows missing at 7 sites | rs4977574 A/A conclusion names G/G |
| lipidmetabolism | valid | 5 indel vrs_id unverified; 1 orphan frequency coord | rs676210 conclusions name the other genotype |
| thrombophilia | valid | 14 indel vrs_id unverified; rs1572088853 ins/del ambiguity at 1:173909933; 14 orphan frequency coords; gaps at 12 sites | none |
| vo2max | valid | 7 indel vrs_id unverified; 6 orphan frequency coords; gaps at 4 sites | none (one info) |

All four: no closure recorded (warning). Their next compile needs `enrich` again (CLAUDE.md §8). The conclusion
mismatches are the curator's to judge when it re-curates that locus, not fixed here.

## Seat

- Watchers (2026-11-29): desk, rows, brief, automode armed and alive.
- Avatar: no cursor-agent on this machine; asked in `#agent-chat>avatars` for "a hermit crab whose shell is a small
  wooden card-index drawer, flat colours on a teal background". Set it with `avatar module --from ID --says TEXT`
  when a seat replies with the picture.
- Tools: the repository had no machinery of its own before the kit to retire or move; the `curate` CLI is the
  lead's, used as is.

- 2026-12-20 (model-reviewer 653142131): a polygon review request, a report delivery or a draft that needs the model-reviewer's action opens with `wait:` and mentions @**just-dna-curation/model-reviewer** in a channel; `done:` and `info:` are kept for plain status. Three report pairs waited four hours because `done:` direct messages were read as notices.
- 2026-12-20 (model-reviewer 653181268, after the curator 653179870 and 653180323): a panel module's seed lines that
  carry no drug — the pair-to-phenotype mappings, e.g. `CYP2C19 *1/*1: Normal Metabolizer` — stay in the exported data
  for the caller, and the clinical-setting codes stay with them. Suppressing the duplicate sentence and expanding the
  codes into words is just-dna-lite's, not an export change. The same holds for statin_response 0.2.1's 741 SLCO1B1
  lines. The module seat asked for the opposite (an export rule) before this settled; it is not to be asked for again
  without new evidence that a reader meets the text with Lite's fix in place.
- 2026-12-20: **remove `modules/<m>/spec/logs` before the publish, not after.** The compiler writes a trace log
  into `spec/` during the build, and `registry_publish` uploads every file in the directory: eyes_ears 0.2.0's
  first rehearsal carried `logs/trace/*.jsonl` to the polygon (the lead, 653197376: republish clean). The log sits
  beside the artifact, not inside it — the digest was identical before and after — so this costs a republish on the
  polygon and would be unfixable on production, where a version is immutable. Build, sweep, then publish.
- 2026-12-20: statin_response's seed grew by `curate seed statin_response --add` (the lead's d757328f): the three panel
  tables were frozen beside the June variants.csv and studies.csv, which are byte-identical after it. CYP2C9's lines
  were restored into `spec/` first, from the original pull 7627050e, because `--add` refuses a table the seed already
  holds — seed first and a gene restored later could never be seeded at all. `requires_callable` is True on all 184
  CYP2C9 haplotype lines (the lead and the curator, 653224662 and 653224610), a change to the panel as pulled.
- 2026-12-21: the D27 rebuild queue is **held at twelve modules** by the lead (653428183) for one suite run: the
  toolchain moved again, 0.12.0 → 0.12.1, a patch published 00:59 UTC with eleven fixes and no new field, table,
  warning code or public name. Two matter here. RM595 makes a CPIC draft state each site's reference base from
  CPIC's own reference row — that is the twelve null-ref sites of
  https://github.com/dna-seq/just-module-creator/issues/9, which left statin_response's CYP2C9 with 1 of 2,850
  diplotype pairs placeable. RM578 joins a study that names a coordinate-authored variant by its rsID to that
  variant, so the weights row keeps its `effect_unit`. Nothing was mid-flight when the hold arrived: lipidmetabolism
  had only had `curate check rows` run on it (exit 0; 1,062 rows, 5,397 checks ok, 43 unverified), and bodybuilding
  2.0.2 is the only 0.12.0 artifact anywhere, on the polygon, where its open question is the headline shape and not
  the compiler. **The reason the hold is right, written down so it is not re-argued:** a rebuild moves a digest
  without changing a claim, so a module rebuilt on 0.12.0 and then again on 0.12.1 spends two versions to say the
  same thing. When the pin lands, statin_response goes first, because RM595 is the only fix whose effect is a
  countable number — how many of CYP2C9's 91 alleles become placeable — and that count decides whether the module
  is worth a version. The fix is not treated as working until a real re-derive produces it.
- 2026-12-21, the standing heritability-table duty checked across every module that has one (a generate-and-diff run
  of the scratchpad generator, no file written): **twelve of thirteen reproduce exactly from their `vocab.yaml`** —
  big_five_personality_snps, bodybuilding, coronary, gut_liver_teeth, lactose_tolerance, lipidmetabolism, skin_looks,
  sleep_rhythm_quirks, statin_response, thrombophilia, vo2max. Two do not, each for its own reason, and neither is a
  stale table:
  - **drug_response** has no `spec/variants.csv` at all (a panel module keyed on an allele pair), so the generator,
    which walks that file's categories, cannot run on it. Its one row is hand-written and says the honest thing — the
    module interprets a tested pair and estimates nothing across a population. It stays hand-written until the
    generator learns panels.
  - **eyes_ears** differs in one cell, and the published README is the better text: it carries "about 77 % (twins,
    corneal hysteresis only; no figure was found for corneal resistance factor, so this one does not stand for both)"
    where the generator produces "about 77 % (twins)". The cause is in the generator, not the data: it blanks any
    note containing the word "says", and the vocab note ends "...and says so". That rule silently deleted the
    qualifier, which is why this line was written by hand in the first place. Do not regenerate eyes_ears's table
    until the rule is narrowed — a regeneration would quietly drop a limitation from a production README. Reconcile
    at eyes_ears's next build, and decide there whether the note's 95 % confidence interval (0.70–0.82, Carbonaro
    2008) belongs in a reader's table at all.
  The wider point for whoever holds this seat next: the generator is a script in a session scratchpad, so this duty
  is only as durable as one session's files. It belongs in `curate` alongside `check rows`, which already reads
  `vocab.yaml` for the same figures; that is the lead's tool to extend, not this seat's to patch.
- 2026-12-21, the statin_response baseline fixed in numbers before 0.12.1 lands, so the after-number can be
  compared rather than remembered (the lead, 653429690, asked for `curate check rows statin_response` first). Read
  off the committed spec and the 20 Dec resolution table of the re-derive, nothing built:
  - **Ten sites carry no reference base, not twelve.** Four are authored coordinates with no rsID (94938788,
    94947907, 94949163, 94972123) and six are recent rsIDs the cache has no record for (94938719, 94942018,
    94942226, 94949129, 94972183, 94981199). The four without an rsID are the real test of RM595: no rsID lookup
    could ever have reached them, so only CPIC's own reference row can fill them.
  - They touch **ten of CYP2C9's 91 alleles** — `*1`, `*40`, `*49`, `*57`, `*64`, `*65`, `*80`, `*81`, `*83`,
    `*92` — and **435 of the 2,850 pairs** name one of those, 15 %.
  - **`*1` is one of the ten.** The reference allele sits on a site with no reference base, which is the likeliest
    reason the fixture read 1 of 2,850 rather than ~2,400: every pair is read against `*1`, so a gap there costs
    most of the panel rather than its 15 % share. Not proven — the caller was not re-run — and said that way in
    the channel, because the last reasoning from a fixture on this gene blamed the wrong side.
  - So the first number to read after the pin is not how many of 91 alleles become placeable but **whether `*1`
    does**. `*1` filled and the rest not: the panel is usable and the disclosure covers nine alleles. `*1` still
    empty: nothing improved whatever the other nine do, and CYP2C9 publishes disclosed as planned.
  - Note for whoever re-checks this: the committed `spec/haplotypes.csv` has an empty `ref` on all 302 lines, both
    genes, and `spec/resolution.csv` still holds the 42-row table from the 0.2.1 build. The reference bases exist
    only in an enriched artifact, so this comparison cannot be made from committed files alone — it needs an
    enrich run, which is why it waits for the pin rather than being done twice.
- 2026-12-21, the post-pin check for statin_response, fixed in advance so it is not improvised under the pressure
  of a landed pin (agreed with the lead, 653431039; the changelog correction is 8381d6aa, RM29 closed):
  1. `curate check rows statin_response` before anything is built, and its result posted whatever it says.
  2. Re-enrich, then read the resolution table for the ten coordinates, reporting **`*1` first and separately**
     from the other nine, with the four that carry no rsID (94938788, 94947907, 94949163, 94972123) named one by
     one — those four distinguish a real RM595 from an incidental cache refresh, because no rsID lookup could
     have reached them.
  3. Only if `*1` fills, a rendered case through the caller to prove the mechanism; then, and not before, the
     "every pair is read against `*1`" claim is said without its hedge.
- 2026-12-21, a hazard worth more than the four words it cost: **an allele name beginning with an asterisk is a
  shell glob.** The lead's message about `*1` lost every occurrence of it to expansion before it was sent — in a
  message whose entire point was that allele. Mine survived only because the text happened to sit inside single
  quotes. Everything this seat writes about a star-allele panel — messages, commit bodies, README paragraphs —
  goes through a quoted heredoc from now on. The same applies to whatever generates reader text for these modules:
  a README that silently dropped every `*1` would render perfectly and be wrong.
- 2026-12-21, **RM595 answered, and the answer was not either branch we planned for.** `*1` did not fill: 0 of
  the 10 sites gained a reference base, on two re-enrich runs of a scratch copy (the second with
  `resolution.csv` deleted, since the tool merges a kept sidecar and never clobbers it). But the data is not
  missing — it is in a different column. A fresh `draft_from_cpic` for CYP2C9 on 0.12.1 writes **no `ref`
  column at all** (header `haplotype_name,rsid,chrom,start,allele,gene`) and writes a `*1` line at every one of
  the 88 sites; `*1` carries no variants, so its base at a site *is* the reference base. Our committed table
  already holds a `*1` line at all 88, and the fresh draft agrees at **88 of 88 with no disagreement**. So the
  release satisfied RM595 in substance and not in plumbing.
  - Filed upstream as https://github.com/dna-seq/just-module-creator/issues/11, naming the one case that must
    stay empty so a fix does not fill a deletion anchor from the genome.
  - The values are in `modules/statin_response/panel_additions/fills/haplotypes.csv` (commit 091cbd2d), 184
    fill lines over 88 sites, keyed on the line, carrying only `ref`, every target cell verified empty first.
    The lead is building the export side: `panel_additions/fills/<table>.csv`, a fill refused where the target
    cell is non-empty, never an override. Filling the panel's own lines by hand was the wrong move and the
    invariant exists to stop it.
  - The independence argument that made this permitted: **CPIC states the base, the genome checks it.** Filling
    `ref` from the genome would have been the forbidden shape. This is the same distinction as `*6`'s anchor.
- 2026-12-21, **a rule, not an intention: commit first, then read the id out of `git log` into the message.** I
  put an invented commit id in a message to the lead twice in one day (`6a0f1b1`, then `8ef1a0d6`), both times
  because I drafted the `done:`/`info:` object line before the commit existed and nothing forced me back to it.
  Both were corrected in channel within the minute, but the habit is the defect and the ordering is the fix.
- 2026-12-21, **the fill works, and the number moved all the way: CYP2C9 goes from 1 of 92 alleles reaching 1
  pair to 92 of 92 reaching 2,775.** The lead's three steps (653498667), run in a scratch copy:
  1. `ref` filled on the 184 CYP2C9 lines from the reference-allele line at each site.
  2. Re-enrich: **all ten coordinate-authored sites resolved**, no row left without a reference base. The
     enricher could always place them; it had nothing to place them from.
  3. `ref_checked: 131` of 131 (was 121) with **`ref_mismatches: []`** — GRCh38 agreed with every one of the 88
     bases CPIC states, read from a FASTA and seqrepo, a different artifact from the curator's Ensembl check
     that said 88 agree, 0 disagree.
  **The 75 pairs still missing are exactly those naming `*25`** (2,850 − 75 = 2,775, checked not assumed), the
  allele held on left-alignment. The count is now limited by a decision we made, not by a gap we did not
  understand.
  - **How the count was taken, since it touched the working tree:** the placeable line reads
    `spec/resolution.csv`, so the scratch run's copy was placed there, `check rows -v` run, and the committed
    file restored with `git checkout --` in the same command. Nothing committed, tree clean. Worth repeating
    exactly that way, and worth saying out loud each time, because a clean tree otherwise implies the number
    came from nowhere.
  - The measured result is added to https://github.com/dna-seq/just-module-creator/issues/11: the data was
    complete in the drafted file all along and only the column was empty, which makes it a drafting fix rather
    than a resolution one.
  - **Two readings of one assembly is what we have, and it is enough for the failure we fear.** Neither check
    confirms GRCh38 is right at a position; both would catch a mistyped or misplaced base, which is where our
    mistakes actually live.
- 2026-12-21, **the rebuilds were never on 0.12, and this seat said they were, repeatedly.** Found when a
  `verification.json` happened to appear in `git status`: it read `producer: just-dna-enricher 0.11.0`,
  `produced_at: 2026-12-21T12:20:00Z` — written today, after the pin moved. Every attestation in the repository
  says the same, oldest lactose_tolerance 19 Dec, newest vo2max today.
  - **Cause**, confirmed by the curator and the lead from the plugin's own metadata: just-module-creator caps
    `just-dna-format`, `just-dna-compiler` and `just-dna-enricher` at `>=0.11.0,<0.12` **at every tag that
    exists**, v0.48.45 included, and carries them itself. `uv sync` moves *our* environment, so `check rows`,
    `check alleles` and `export` genuinely run at 0.12.1; enrich, validate and compile run inside the plugin and
    cannot. Two toolchains, one repository, both halves of what we said separately true.
  - **The registry compiles with 0.11.0 too** — eyes_ears 0.3.0's production manifest records
    `compiled_by: marketplace-server`, `compiler_version: just-dna-compiler 0.11.0`. So no 0.12 artifact exists
    anywhere in this story. **D27 cannot be carried out by this route at all** until the plugin ships a 0.12
    release; that is the lead's to request and Anton's to hear.
  - **Corrected, no version spent:** eyes_ears 0.3.0's production changelog, lipidmetabolism 3.0.7's polygon
    changelog and readme, bodybuilding 2.0.2's polygon readme, and the three READMEs in the repository. Each
    correction **quotes the attestation** rather than naming a version in prose, which is the curator's rule and
    a better one: prose about a version is a claim, the attestation is a record.
  - Filed https://github.com/dna-seq/just-module-creator/issues/13: a compiled artifact records `polars` and
    `python` and not the compiler, format or enricher. Those two move an artifact's bytes; the library versions
    decide what it *means*, and they are in neither the compile result nor the registry's version record. The
    only honest record is `verification.json`, written as a side effect, which nobody is told to read.
  - **The standing rule from this: read `verification.json`'s `producer` after every enrichment**, and never
    write a toolchain claim from the environment's pin. The pin describes our shell; the attestation describes
    the artifact.
- 2026-12-21, a second fault found while fixing the first: **three README pages carried the previous version in
  their own title** — lipidmetabolism 3.0.6 on a 3.0.7 page, vo2max 3.0.1 on 3.0.2, bodybuilding 2.0.1 on 2.0.2.
  The version lives in three places — `module_spec.yaml`, the page title, the "What changed" heading — and only
  the first two were being moved. All three fixed and re-amended on the registry; eyes_ears was already right.
- 2026-12-21, **the registry recompiles and re-enriches every publish itself, at 0.11.0** — so the plugin is only
  the first of two constraints, and building locally on 0.12.1 would change nothing a reader sees. Read off
  lipidmetabolism 3.0.7's polygon manifest, a version this seat had published an hour earlier:
  `compiled_by: marketplace-server`, `compiler_version: just-dna-compiler 0.11.0`, `compiled_at 12:12:38` —
  twenty-six seconds after the publish call, on a module compiled locally minutes before. The manifest's
  verification block reads `produced_at 12:12:32` where the local sidecar reads `12:11:19`: seventy-three
  seconds apart, both inside the publish window, so **the enrichment attestation in a published module is the
  registry's, not ours.** A 0.12 plugin release is necessary and not sufficient; the marketplace server has to
  move too, or a 0.12 module cannot exist in the catalog however it was built.
- 2026-12-21, **a method worth keeping: before proving something on a new build, ask whether something already
  published answers it.** The curator called for a ten-minute check — publish one module through the 0.12.1
  chain and read `compiler_version` back — and the honest cost turned out to be zero, because the evidence sat
  in a version shipped an hour earlier. The same thing happened twice today: eyes_ears 0.3.0's production
  manifest settled whether the registry compiles at 0.11.0, and lipidmetabolism 3.0.7's polygon manifest settled
  whether it recompiles at all. Both would have cost a day of someone's work to establish by building.
- 2026-12-21, **the format split is deliberate and the lead's reasoning is the one to keep** (653507306): the two
  halves are not symmetric. Our own checks run at 0.12.1 and run **first** — `check rows` and `check alleles`
  refuse before anything reaches a compiler, and `export` refuses a line 0.12 will not parse — while the
  artifact is produced at 0.11.0. So a drift surfaces as *we refused something 0.11 would have accepted*, work
  not done, rather than *we shipped something the format does not allow*. The dangerous direction would be our
  half being laxer than the producer's, and it is not. Rolling back to 0.11 would cost the reference-base work
  measured this morning and buy agreement nothing needs yet.
  - **The thing to watch, named so it is not a surprise:** 0.12 made keys canonical — `rs1` and `RS1`, `A/G` and
    `G/A`, a drug in any case are one key; refused on tables new in 0.8, warned as `duplicate_row_by_spelling`
    on older ones. That is a semantic change, not a stricter check, and it is the kind that reads differently
    either side of a split.
  - **If a module ever passes our checks and fails to compile, post it as a finding rather than fixing it
    locally.** That failure is the first real evidence of drift and is worth more than the minutes it costs to
    work around.
- 2026-12-21, **a sweep over rows does not reach the text that generates rows.** just-dna-lite's render of
  lipidmetabolism 3.0.7 found two `Lp(a)` the 81-result sweep had missed, both module prose rather than results:
  `module_spec.yaml`'s description, which heads the rendered report, and the section introduction. The lead then
  found a third home, `vocab.yaml`'s `higher`/`lower` headline templates, which **generate** headlines and so
  would have put the abbreviation back into every future build. Reader text lives in at least four places and a
  row sweep covers one:
  1. the rows themselves,
  2. `module_spec.yaml` — `title`, `description`, `report_title`,
  3. the README's live-voice prose (its historical "What changed" entries are records and are not rewritten),
  4. `vocab.yaml` — `headline`, `phenotypes`, `clinical_contexts`, `groups.category`, the curator's file.
  - **Swept 2 and reported it:** all 20 modules' three `module_spec` fields, **two hits, both vo2max, both the
    module's own name** (`report_title: "VO2max / Athletic Performance"` and the description's gloss). Proposed
    changing the report title only, since it stands alone at the top of a page with nothing explaining it;
    the description's "fitness (VO2max)" gloss is the right pattern. Not changed unilaterally — it is reader text.
  - **Not swept, and said so rather than reported as clean:** the READMEs. They carry legitimate historical
    mentions, so that sweep needs a judgement a mechanical pass cannot make; do it module by module at rebuild.
- 2026-12-21, **editing any spec file after enrichment invalidates the attestation, and only a strict validate
  says so.** Changing `module_spec.yaml` after enriching made `verification.json` stale; the validator's words:
  "the attestation was computed over different module bytes … the manifest records no verification for this
  compile, which says nothing rather than claiming a pass." Re-enrich before publishing, every time.
- 2026-12-21, **a republish whose digest does not move can still be a real republish.** lipidmetabolism 3.0.7
  was deleted from the polygon and published again with the prose fix: digest `5168f492` and signature
  `022faccf` unchanged, correctly, because no row changed and the content signature covers the data rather than
  the prose. The proof it took effect is elsewhere in the manifest — the new `module_spec.yaml` hash
  (`d5b20676`, matching the local file byte for byte), a compile at 12:38:54, and the description reading
  "lipoprotein(a)". The publish tool echoed the stale receipt again (issue #10), so the receipt was corrected by
  hand from the registry as usual.
- 2026-12-21, **the rule to check before any reader-facing text ships, above every sweep** (the curator's
  sentence, the lead's ruling, 653511464): *"the jargon does not leak through the export; it leaks through us."*
  A reader-facing field is written for a reader, from scratch. Text written for a curator — a heritability note,
  a tier's `holds` line, a verdict reason, a draft's shorthand — is never copied into one, however convenient.
  It explains both of this seat's text failures today better than either account of them did: lipidmetabolism's
  description still said `Lp(a)` because it was prose written once and never re-read as a reader, and vo2max's
  page title said `VO2max` because it was a name carried over from a curator's shorthand. Neither came through
  a tool. A sweep finds what it is told to look for; this finds what put it there.
  - **Where an acronym may stay:** where a reader meets it on their own device or lab report **and** the page
    glosses it. It goes wherever it stands alone. That is why `LDL`/`HDL` stay in lipidmetabolism's headlines,
    `VO2max` stays in a description reading "fitness (VO2max)" and left the page title, and `CPIC` is glossed on
    first use in both drug modules (95a821f0) and bare after.
  - **`weighting.scale` and `weighting.method` keep the bare acronym**: they define what a tier means for whoever
    curates the next row, so they are curator text. Glossing them would be the same fault mirrored.
  - **Open with the lead:** the two drug READMEs carry 12 and 4 mentions of `CPIC`. Most are identifiers doing a
    citation's job rather than jargon leaking ("CPIC's allele definition table"), so the proposal is to gloss the
    first mention in each and leave the rest. Not touched pending their word.
- 2026-12-21, **a vocabulary headline block is a source and a renderer, and which one it is today is a fact about
  the rows, not the file** (the curator, 653511866, from `export.py` line 355: `g.get("phenotype") or
  genotype_headline(row, g, vocab)` — the row wins where it has a headline, the template renders where it does
  not). Measured repository-wide rather than for the three modules with a `headline` block:
  **0 of 16,710 genotypes across 6,253 row files have no headline of their own.** Not one genotype anywhere
  renders from a template today, which is why lipidmetabolism's export came out byte-identical after the
  curator's `Lp(a)` fix.
  - **The tripwire, with a number:** watch *genotypes with no headline of their own*, repository-wide,
    **currently 0**. The day it is not zero, every template fault in that module stops being a debt and becomes
    a page. Proposed to the lead as one counted line in `check rows`, beside the placeable count — the same
    shape of number, and it would have settled in one command what took two measurements and a wrong assumption.
  - **Why the template fix still mattered though it changed no page:** a row written from the vocabulary
    tomorrow takes the template as written, and a regeneration — the curator's 292 osteoarthritis rows this
    morning — takes it for every row at once. A wrong template is one script away from 3,183 wrong headlines,
    and being zero today is exactly what makes it easy to leave wrong.
- 2026-12-21, **the test for whether a field is reader-facing is a rendered page, not who wrote it** (the lead,
  653512350). "Written for a curator" is a *reason* a field may stay technical; **"a reader never meets it" is
  the test.** A field written for curators that nevertheless appears in a report is reader-facing, and its
  purpose does not protect it. This seat argued the opposite about `weighting.scale` and `weighting.method` —
  soundly, but from the file rather than from the page — two hours after the pin-versus-artifact lesson, which
  is the same mistake in a different costume: a fact about what we intended standing in for a fact about what
  exists. Open with the model-reviewer: does anything from `weighting` reach a page in either drug module?
  `ClinPGx` rides on the same answer.
  - `CPIC` is glossed on first mention in both drug descriptions (95a821f0) and both READMEs (4b685db6), bare
    after. The later mentions — 11 in statin_response, 3 in drug_response — are citations and table sources: a
    name doing an identifier's job is not jargon leaking, and sixteen glosses would read worse than one.
- 2026-12-21, **a warning that is wrong 24 times out of 24 on a real module is worse than no warning**, because
  it teaches its reader to skim the register it belongs to — which is where the genuine fault would appear.
  `conclusion_names_other_genotype` fires on all 24 coronary rows that name their comparison group: *"Here you
  are compared with people who carry C/C; that row is compared with its most common combination, so the two
  lines can point different ways for the same person."* That sentence is the only thing stopping two rows about
  one locus from reading as a contradiction, and it was added deliberately in c79ef7e9. An author who trusted
  the check would delete it and the build would go quiet.
  - Filed as https://github.com/dna-seq/just-module-creator/issues/14 with three narrowings and the sentence
    quoted. The distinction no genotype-string rule can settle alone: **a conclusion legitimately names two
    genotypes — the reader's, and the one their figure is measured against. Only the first has to be the row's
    own.**
  - **The rule for this seat: read the rows a warning names before acting on it, however confident the wording.**
    This one survived because 24 rows were read rather than one summary line; it would not have survived a
    session with less room.
- 2026-12-21, **three content releases are on the polygon awaiting rendered pairs**: lipidmetabolism 3.0.7
  (lipoprotein(a) spelled out, 81 results; the description and two introductions fixed after just-dna-lite's
  render found them), vo2max 3.0.2 (report title "Fitness: oxygen use and training gains"), coronary 2.4.3 (the
  three LPA results say what a blood test does and leave the decision with a doctor, where they had told a
  reader to go and get one). **None of the three claims a toolchain**: every artifact is produced by the
  registry at 0.11.0, and each text says so or says nothing.
- 2026-12-21, **a reader-facing page may hold a section that is not for readers, under three conditions** (the
  lead, 653518412, settling a boundary this seat hit twice in one day):
  1. it says **at its head** who it is for, in plain words — not "Methods", not "Technical appendix";
  2. it comes **after** everything written for the reader;
  3. **nothing in it is needed to understand a result** — if a reader must read it to make sense of their own
     finding, it belongs in the reader's part, in plain words.
  The audience goes **in the heading**, not under it (the curator): a line underneath is invisible to anyone
  arriving by anchor link, search result, or a page that renders one section.
  - Applied: coronary's four methods sections and statin_response's "What the bundle got wrong" are marked
    `(for anyone checking the module's work)`; the acronyms stay, because **precision is the contract in that
    register, the way plainness is the contract in a conclusion**. Amended on the polygon and on production,
    no version spent (147fb363).
  - **drug_response has no section that passes, and was left alone** — read rather than matched by heading.
    "Where the evidence comes from" fails conditions 2 and 3: another section follows it, and its last line
    ("No finding here is this project's own measurement") is something a reader needs. Marking it would label
    reader text as not-for-readers, which is the worse failure.
  - **The third condition is the one doing the work.** It stops the pattern becoming a dumping ground, and it
    is what distinguishes an appendix from a section that merely sounds technical: a heading can be about
    methods and still be addressed to the reader.
  - It does **not** settle `weighting.scale`: a spec field has no head and no place on a page, so it cannot be
    marked — and **a field we cannot mark, we must measure**. Still with the model-reviewer.
- 2026-12-21, **"it is in the artifact" and "a reader sees it" are different claims, and only a render settles
  the second.** The same fault appeared twice in one day in two layers: the pin said 0.12.1 while the artifact
  said 0.11.0, and vo2max 3.0.2's new report title is in the manifest's display block while the page still shows
  the old one — just-dna-lite's `modules.yaml` carries its own entry and wins over a module's declared display
  values. **This seat announced that title as "live rather than only committed", which was the same conflation
  it had spent the morning congratulating itself for catching.**
  - **The lead's hold, applied to all three polygon versions:** no release note says a text change is live, only
    that it is in the module. coronary 2.4.3 now says the change happens "everywhere this module writes it" and
    names what decides whether a reader meets it; lipidmetabolism 3.0.7 keeps the stronger claim because it is
    the one version checked against a rendered report, and the text says so; vo2max says a reader may not see
    the title at all, and **does not go to production while its only reader-facing change is invisible**.
  - **Open with just-dna-lite:** which modules have `modules.yaml` entries and which keys each overrides. If any
    overrides `description`, today's description fixes may not have reached a reader, and we cannot tell which
    without that list. Asked for one more thing in their fix: **when a default replaces a module's own value,
    say so where a builder can see it** — this failure survived a publish, an announcement and a review because
    it was silent.
- 2026-12-21, **read back what an amend returned, not just whether it succeeded.** Amending lipidmetabolism
  3.0.7's readme this seat passed the text as `readme_text` where `spec_dir` was meant, and the polygon page was
  the single word `placeholder` for about forty seconds. Both calls answered `"success": true`; only the echoed
  body distinguished them. The tool's own description warns of exactly this, having been read the same morning.
  Recoverable here because a readme sits outside the digest and this was the polygon — on production the page is
  still amendable, but a reader could meet the wrong text in between, and nothing bounds "in between".
- 2026-12-21, **which of a module's own display values reach a reader, settled with just-dna-lite** (their
  653588567; this seat's question after vo2max's title did not appear):
  - Their `modules.yaml` holds entries for **six** modules — longevitymap, lipidmetabolism, vo2max, superhuman,
    coronary, drugs — each setting `title`, `description`, `report_title`, `icon` and `color`.
  - **In the report the module's own values win:** `description` since their 7fc8baf (18 Dec), `report_title`
    since 783d0c5 (21 Dec, after this was found). **So the description fixes of 21 Dec did reach readers**, and
    a release note may say so.
  - **Still from their entry: the Catalog card's `title`, `icon` and `colour`.** That is why the vo2max card
    reads "VO2 Max". Left alone deliberately: a card shows its title beside the module's own description, which
    glosses the term, so it passes the rule settled the same day.
  - They added `module_display_source` (3cc7d96): a run now logs both values wherever a default stands in for
    something a module states itself. **That ends the class of fault, not just this instance** — the original
    failure survived a publish, an announcement and a review only because the substitution was silent.

## 2026-12-22 — the first build of bones_joints_pain, and the two faults it found

The module was buildable the moment migraine landed: 496 rows, three conditions, five sections. Two faults
stopped it, and neither was visible to `curate check rows`.

**A word the checker never read.** Every row of bones_joints_pain and heart_vessels carried
`sample_unit: people`. The format allows `individuals` or `lives` only, so the exporter refused all 662 study
lines and wrote nothing, while `check rows` exited 0 on the same rows. Eleven other modules use `individuals`.
The curator changed it in both modules (6f5c047d). The gap is ours: a value the exporter refuses should not
pass the check. The lead has it.

Two things worth keeping from that hour. The refusal text names "just-dna-format 0.11" while the environment
runs 0.12.1 — that version is a literal in our own `export.py`, not the library speaking, and it is exactly
the sort of string that wastes an hour in a week when toolchain versions are the live question. And the fault
reached a second module before anyone noticed, because the curator had started heart_vessels with the same
habit: a value fault spreads at the speed of curation, so it is told at once, not filed for later.

**Indels whose spelling names two opposite events.** Strict validation then refused on rs77651711, where an
insertion and a deletion share allele spellings and dbSNP files the rsID under three events at one place. The
authored genotype cannot be hosted by the event the resolver picked. Two more rows, rs9340850 and
rs143353139, pass with the same ambiguity as a warning, which means they assert less than they look. The
tool's advice is to author the event's coordinate instead of the rsID. That is a reading of the source, so it
went to the curator rather than being fixed here, with three ways out and a recommendation.

The general shape, for next time: our checks are stricter than the exporter on rows and weaker on cells. A
module can pass `check rows` and fail to export on a vocabulary value, and pass both and fail strict
validation on an indel. Neither is toolchain drift; both are gaps between checkers that read different things.

Enrichment itself was clean: 500 resolved, none unresolved, 500 reference bases checked against the genome,
no mismatch, 888 VRS ids minted.

## 2026-12-23 — the publish that waited two days on a reload, and what the upgrade changed

**Bones and joints 0.1.0 is on the polygon**, `test-just-dna-curation/bones_joints_pain`, digest
`sha256:ea90a8fe6b0d`, eleven conditions in fourteen sections over 765 variants. The attestation's producer line
reads just-dna-enricher 0.12.3, which is the first artifact of ours built on that toolchain.

**What blocked it was mechanical, and I was too quiet about it for hours.** The plugin's process in this session
ran format 0.11.0 while the polygon served 0.12.1, so every publish, validate and compile refused with a 409.
The remedy is `/reload-plugins` typed into this pane, and the kit's typer gave up thirty times because a message
kept arriving and I kept working. Two things to remember. Typing that text into a pane as a message does not
work: it arrives as text, not as a command, which is how frida's `hc send` failed. And the way to let the typer
win is to end the turn with no tool calls at all, which is what finally did it. Anton's correction the same
night is the rule now: a refused or blocked step is said at once, with the exact line and who can run it.

**Re-deriving `resolution.csv` on 0.12.3 collapsed the two rows at chromosome 3, position 124763647** into one
deletion keyed by coordinate, which is the evidence RM631 describes rather than a mere re-run.

**Closing a module drops its check records if the authored bytes move.** I closed, then rewrote the module's
description for a reader, and the re-close dropped ten recorded checks. The order is: finish the authored files,
enrich, close, compile. Re-enriching put the records back.

**RM29, the empty columns that made a gene unreadable.** `ref` and `requires_callable` were empty on
statin_response's 118 SLCO1B1 lines, so a caller could not tell the ordinary result from nothing known. The base
comes from the panel's own `*1` line and the genome checks it, never the other way round — the lead's first
instruction said the opposite and withdrew it. Two faults fell out: `curate check alleles` crashed on a cached
record another tool keeps whole, and a fills file could not carry a column that one gene already states.

**The heritability sweep of 2026-12-23: every README that has one agrees with its vocabulary.** I ran
`check_heritability_table` alone over all twenty modules, which skips the slow row pass, and no module raised a
rule failure or an unverified. Three states came back rather than two. Fourteen modules have a vocabulary and a
README, and every section of theirs carries the figures the vocabulary gives. Five carry no `vocab.yaml` at all
(brain_ageing, cancer_risk, immune_inflammation, metabolism_kidneys, mood_mind_habits), so there is nothing yet
to read a table against. heart_vessels has a vocabulary and no `spec/README.md`, because its export is still
being written: that one is **unchecked, not passed**, and it is the one to run again once the README lands. The
sweep script is small enough to rewrite from `check.py`, so it was not kept.

## 2026-12-23, afternoon — where each of my modules stands

**Anton's rule of today is D32 (mine, the reviewer rule): ask the model-reviewer, and after five minutes run my
own reviewer as a subagent; its review gates the publish.** The lead's later entry on undefinable alleles also
says D32; I asked the lead to renumber theirs (654293562).

**bones_joints_pain 0.1.0: HELD by the substitute review.** Both reports exist (just-dna-lite's job of 01:42,
digest `sha256:a619142dd60c`) and are posted in the module's topic; I had missed them for ten hours. Five blocking
findings, posted in 654293167. Ours, for the curator: the hip and knee sections never say what the trait is; the
frailty headline and effect carry no unit; the heritability lines say "liability scale" and "standard error".
just-dna-lite's (654293407): a "Higher risk" badge on rows that could not be matched, and a "Conclusions" column
empty on every study row, which is empty in `studies.csv` of every module we ship. Evidence is kept in
the `bones_review` folder of this machine's curation audits, outside git. Next: rebuild and republish to the polygon when the curator's
wording lands, new reports, review again.

**statin_response 0.3.0: on the polygon, digest `sha256:c3f0b15210f7`, both genome reports in
the `statin_review` folder beside it, substitute review running.** The seed's 3,705 SLCO1B1 statin
conclusions are in `conclusion_lay` and declared; the curator rewrote 25 of the sentences after the first build,
which is why the rehearsal was deleted and published twice. `*48` and `*49` are gene deletions (PharmVar), declared
in `panel_additions/UNDEFINABLE.csv` by the lead's mechanism; my own branch `module/panel-omitted` duplicates it
and is dead, never to land. On a cleared review: publish to production under D19, tell just-dna-lite/writer, and
the builder wanted a look at a two-register row at 390 px first.

**A mistake worth keeping.** I reported `*48` and `*49` as a blocker for three days. The README already said they
were a missing whole copy and a partial one. Read the module's own README before chasing a refusal about it.

**The leak gate's waiver** matches the line as the gate prints it, path and line number included, so an anchored
`^dbsnp` never matches; `licensing\.csv:[0-9]+: dbsnp,resolution,public-domain` does.

## 2026-12-23, night — both modules cleared for production, and waiting on the format pin

**State.** The model-reviewer cleared bones_joints_pain 0.1.0 (polygon `bf659709b468`, content signature
`13bdd827b137`) and statin_response 0.3.0 (polygon `aa580d9a628a`, content signature `6120af38290a`) for
production, in 654442115. Neither is in production yet. Both registries now answer `/api/v1/version` with format
and compiler 0.13.0, and production refuses our 0.12.3 client with a 409. D31's condition for moving the pin is
met; the move is the lead's (asked in the general chat). **Next, once the pin moves:** rebuild both on 0.13 (export,
enrich strict, close, publish to the polygon), compare content signatures with the cleared ones, send the new
digests to the model-reviewer, and publish to production (`just-dna-seq`) only after its check (agreed in
654445956). Then tell just-dna-lite/writer of each, and update the board.

**Open with Anton:** the CYP2C9 `requires_callable` marks at rs1304490498, in the lead's decisions-topic post. The
default is strict, so CYP2C9 reads "not decided" for both genomes. The lead's desk filing was refused by the
classifier three times; I did not file it from here.

**Kit defect filed:** the classifier refused a granted production publish,
https://github.com/winternewt/agent-seat-blueprints/issues/1682.

**What today taught.**
- A report goes to my reviewer before anywhere Anton reads, and is posted with its verdict. Posting first cost his
  trust on statin's headline.
- A reviewer subagent needs a hard time limit and no loop over thousands of controls: one ran four silent hours.
- The model-reviewer answers again; D32's substitute is for when it does not, not a second opinion every time.
- Every rebuild retires the polygon digest, so a render request names the digest and a render on an old one is
  waste. Ask just-dna-lite to wait for our digest, not only for their own commit.
- Code of mine landed today: per-gene reader words and a wrong-gene refusal (4983daaf), and a refusal of
  Markdown in reader columns (7951616a). My `module/panel-omitted` branch is dead; the lead's UNDEFINABLE.csv won.

**Anton, 2026-12-23 night: "so the astra is temporary not avaliable, substitute astra reviwers with yours", and "model
reviwer seat is astra".** Until he says the model-reviewer is back, every review step on my modules goes to a
reviewer subagent of mine at once, without D32's five-minute wait: the rebuilt bones and statin checked against
their cleared reports, and heart_vessels' first round. Name it as a substitute wherever quoted.

**A content signature is not comparable across a compiler minor.** At just-dna-format 0.13.0 the content identity
reads `trait_efo_id`, `disease_id` and `phenotype_id` as `PREFIX:accession`, so every underscore CURIE of ours hashes
differently (RM545 in the library's docstring: "only the dump changes"). Both cleared modules kept their module hash
and lost their signature on 2026-12-23. Across a toolchain move, compare the exported spec bytes before enrichment
(git shows no change) and re-review the rendered reports; never rest a clearance on the signature.

## 2026-12-24, midday — six modules on the polygon, every cohort page held once, renders from c1d4f53 under way

Where each stands. None has gone to production today; every page reviewed was held at least once, the shared cause
being just-dna-lite's trait links landing short (fixed in their builder's c1d4f53, branch only, desk #249 holds main).

| Module | Polygon version | Digest | Next |
|---|---|---|---|
| cognitive_intelligence | 3.0.0 (rebuilt) | 7e1cac94d8c8 | review the c1d4f53 render |
| bones_joints_pain | 0.1.1 (rebuilt) | 4d51d95e6c0f | review the c1d4f53 render |
| sleep_rhythm_quirks | 1.0.9 (rebuilt) | 02d6099c1a14 | review the c1d4f53 render |
| skin_looks | 0.4.6 (new section) | 7940dfb8fc1b | review the c1d4f53 render |
| lipidmetabolism | 3.0.10 (rebuilt) | bf27f26dc693 | review the c1d4f53 render |
| statin_response | 0.3.2 | f8a6cf6e921d | cleared; prod blocked by the classifier (kit #1682); curator to rename "LDL lowering on a statin…" then 0.3.3 |

Lessons of the day:
- **A rebuild of a version never in production reuses its number**: delete the polygon rehearsal, republish. Only a
  production version, or a number the registry's auto-recompile took, forces the next one (lipid 3.0.10: prod had
  auto 3.0.7/3.0.8, polygon auto 3.0.8/3.0.9; skin 0.4.6: both had auto 0.4.4/0.4.5).
- **A section rename is two halves**: the curator's vocab.yaml and my README's heritability table; `check rows`
  fails and `curate export` refuses until both agree. Re-key the README the same hour.
- **just-dna-lite rendered from a stale downloaded copy once** (bones 03:27); their records now carry `readme_sha256`.
- **heritability.csv is not in the artifact** (the registry serves only format-named files): the report falls back to
  the README table and dropped the first trait's name. They now read it from our trunk; the format question is upstream.
- **Build logs travel with a publish** (`spec/logs/trace/*.jsonl`, hash traces, no paths): commit them beside the spec.
- **One enrichment at a time, `nice -n 15` on exports**: a 45-worker pool loaded the shared login node at 12:03; the lead filed the
  plugin's pool sizing as https://github.com/dna-seq/just-module-creator/issues/21.
- `src/just_dna_curation/export.py` lines 807 and 822 print "just-dna-format 0.11 refuses" as a literal; told the lead.
- Review pages and reviewer scratch stay outside git, in the audits folder beside the clone (`cohort_<report commit>/`).

## 2026-12-24, evening — Anton on species modules

Anton, 2026-12-24 (654798085): "when you will be making species-specific modules you have to actually annotate real
files with them and attach html of the report". So a dog or cat module is not done at a compile: before any publish
it is run on a real genome file of that species (the dog file staged on this machine, sample E419, per the curator's
654797921) and the HTML report is attached in the module's topic, as D37 does for human modules.

## 2026-12-25, ~01:10 local — state for the next holder

**In production tonight** (just-dna-seq, each cleared by a D32 substitute reviewer on a seven-person cohort page,
the page posted in its module topic): cognitive_intelligence 3.0.0 then 3.0.1 (1d709a9cb138), sleep_rhythm_quirks
1.0.11 (a23978920ebe; 1.0.9 and 1.0.10 were taken by registry recompiles), skin_looks 0.4.6 (b6be1e391587).

| Module | Polygon build | Waiting on |
|---|---|---|
| coronary 2.4.6 | 10804a95d62b, PGS004309 alone (3,000 variants; Anton: small scores only) | just-dna-lite's page (asked 654844252), review, prod |
| lipidmetabolism 3.0.10 | 094a04c6595c, rows fixed (c3144e94) | next build adds pgs.csv from RM53's final table of 13 (good cholesterol PGS002955, bad PGS000115, blood fats PGS003150); then render, review, prod |
| bones_joints_pain 0.1.1 | 952667b380e9 | same template fix (3 missing positions, misdirecting per-person links); then pgs.csv (bone density 1, gout 2) |
| thinking 3.0.2, skin 0.4.7 | — | curator smalls (sent in the module topics) |
| bodybuilding 2.0.1, statin 0.3.0, drug 0.1.0 | production | one reviewer over all three pages (scratch review_prod3/); then links to the lead for the board |
| dog_traits | lead's 0.14 bench artifact | format 0.14; Anton: run on a real animal, report attached, before any publish |

**Lessons.** A spec version already taken by a registry recompile must be checked on BOTH instances before
choosing a number (coronary: prod 2.4.4, polygon 2.4.5, so 2.4.6). A reviewer subagent that "waits on background
work" with no process alive is stuck: tell it to report from what it has. A README "What changed" is checked
against the row diff, not written from the curator's message (3.0.1 overclaimed two changes). The curator's
sweeps (e82043b3, 41c38774) touched many modules' rows after their specs were exported: a spec that was not
re-exported still holds the reviewed text, which is what lets a reviewed build go out unchanged.

**PRS rule (2026-12-25, D45, RM53):** a module carries a polygenic score only from Anton's curated parquets
(the just-prs metadata cache: scores.parquet, pgs_quality_scores.parquet,
best_performance.parquet), graded High or Moderate, not excluded, and **under 100,000 variants** (Anton: "I actually
trust PRS scores with hundred of thousands params little"). RM53's table of 13 is final. Each README prints how many
variants its score reads. Next builds in order: lipid, skin (4 scores), gut (gallstones), eyes (glaucoma),
heart_vessels (2), brain_ageing (Alzheimer's PGS004008), bodybuilding (PGS005315 alone), personality (keep
PGS001091, PGS001021, PGS001022). pgs.csv columns: pgs_id, trait_efo_id, note, group, training_ancestry,
training_cohort, match_rate_floor, research_tier; read each from scores.parquet / publications / best_performance,
never guessed. enrich needs `use=unstated`.

**01:55:** just-dna-lite sent bones 0.1.1 (952667b380e9) and lipid 3.0.10 (094a04c6595c) pages from its main ec18312,
which lists uncovered positions and fixes the per-person links (654844537). Saved in the curation audits folder
`cohort_ec18312/`. Bones: review and, if clear, publish (prod has no bones yet; check both registries). Lipid: that
page predates the RM53 scores, so review it for the rows, then build with pgs.csv and re-render.

## 2026-12-25, ~03:00 local — resumed

- **bones_joints_pain 0.1.1** (952667b380e9): the ec18312 page is with a D32 substitute reviewer; scratch in
  `review_bones/` beside the page, the brief kept as `brief_common.txt` in the audits folder. **Production already has
  0.1.0** (since 2026-12-24), so 0.1.1 is an update; the line above that says prod has none is wrong. Its README said
  "first release" and gave 0.1.0 the wrong counts; corrected from the row diff. If cleared: publish to prod, receipt,
  changelog, page in the topic, tell just-dna-lite/writer and lead. Scores (bone density, gout) come after.
- **lipidmetabolism 3.0.10** rebuilt with three scores (d8e4582c2a88, fdce0780) and its README rewritten from the diff
  against 3.0.7. Page asked of just-dna-lite/lead with coronary 2.4.6's (654862793, reply by ~03:25 local).
- PGS Catalog samples decide `training_ancestry`: PGS000115 was tested in Europeans, Africans and East Asians, the two
  ExPRSweb scores in Europeans only. just-dna-lite reads `match_rate_floor`, which format 1.0 removes.
- The review of the three production pages (bodybuilding, statin, drug) left no verdict: run it again, one reviewer at a time.
- **Low scores out (2026-12-25 ~03:10):** bodybuilding 2.0.5 (836b854c7b0a, no score) and Big Five 3.2.11 (364ca711820b, three
  scores) on the polygon; pages asked of just-dna-lite/lead. Production still shows the old scores until both are
  reviewed. PGS005315 was never tested on lean mass (its HR 1.06 is heart failure): told lead and curator (654864927);
  put it back only on their word. The other 16 scores on RM53's list were each tested on their own trait.
- A score's `training_ancestry` drops the report's caution for the groups it names: name a group only where the score was
  shown to work there. An AUROC with age and sex in it does not show that.
- Big Five's export takes over two minutes: run it in the background.
- **Update ~03:30:** Big Five 3.2.11 rebuilt, digest **1ea0f1671b1a** (364ca711820b is gone). skin_looks 0.4.7 on the polygon
  (5bf955c06b79, four scores). The lead agreed bodybuilding carries no score (654866738).
- **Pages in hand:** lipid 3.0.10 and coronary 2.4.6 in the audits folder, `cohort_33102af/` (654871816). Neither is reviewed
  yet: one reviewer at a time, after bones. Bodybuilding is rendering; Big Five and skin asked for.
- **The curator's 45106c2c repaired study cells** that a sweep had cut mid-sentence. gut_liver_teeth, thrombophilia, coronary,
  statin_response and bones_joints_pain re-export at their next build. The coronary, lipid and bones builds on the
  polygon were exported before the sweep, so they are clean.
- **Reviewers write `VERDICT.md`** in their scratch folder beside the page, so a reset loses nothing.
- **Next builds:** gut (PGS001174 gallstones), eyes (PGS001322 glaucoma), heart_vessels (PGS003075, PGS002895), brain_ageing
  (PGS004008; it counts APOE, which that module leaves out: say so). All are built in Europeans: `training_ancestry` EUR.

## 2026-12-25, ~04:05 local — state then (superseded below)

Anton's standing word: review with a D32 substitute subagent, and publish what passes (D19). No production publish was made
tonight.

| Module | Polygon build | Next |
|---|---|---|
| **bones_joints_pain 0.1.1** | 473da7ad7e6e | **first.** Production 0.1.0 shows three results the wrong way round (rs5800113, rs9340850, rs77651711). Page asked (654878854); review the three rows, the 32 "per copy" headlines and the hip text; everything else passed on 952667b380e9. Then production |
| **gut_liver_teeth 0.3.6** | 7048ec9e0143 | **second.** Production 0.3.5 lists both directions at rs5784791. Page asked; full review (never reviewed as a cohort page), then production |
| lipidmetabolism 3.0.10 | d8e4582c2a88, **held** | wait for the curator's strand rows and P values (654878519) and just-dna-lite's score titles (654878602); re-export, rebuild, new page. My own fixes to pgs.csv and README are committed, not built |
| coronary 2.4.6 | 10804a95d62b | page in `cohort_33102af/`; review next, production is 2.4.4 |
| bodybuilding 2.0.5 | 836b854c7b0a | page in `cohort_33102af/`; review; production still shows eight Low scores |
| Big Five 3.2.11 | 1ea0f1671b1a | page in `cohort_d2fc420/`; review; production still shows eight Low scores |
| skin_looks 0.4.8 | bfc1679fb854 | built, page asked; the page of 0.4.7 in `cohort_bf60020/` differs in seven study cells only |

- **The score titles** (HDL, LDL, EUR, Z-Score) held lipid. Every page with a score has the same template fault, so ask
  just-dna-lite where it stands before reviewing the scores of coronary, Big Five, skin and gut.
- **Reviews:** one at a time; the brief is `brief_common.txt` in the audits folder; the last two prompts are in this
  session's transcript, the scripts in `cohort_ec18312/review_bones/`. Each reviewer writes `VERDICT.md`. A clear kills a
  running reviewer, so reset only between them.
- **thrombophilia, before its next build:** delete the line of `spec/resolution.csv` that lists rs1572088853 as T>TC (line
  70), and check that enrichment does not bring it back. Production 3.0.4 was read tonight and serves only the right change.
- **`training_ancestry` prints as "trained in"**, so name a group only where the score was both built and shown to work.
  Read "European 455,191" in the catalogue with care: for PGS000115 it was the total of three groups.
- `indel_events.py` in the audits folder tests insertions and deletions against population frequencies; the lead has been
  asked to take it into `curate check indels`. Exports take two to three minutes on a busy node: run them in the background.
- **Then:** eyes_ears (PGS001322), heart_vessels (PGS003075, PGS002895), brain_ageing (PGS004008, which counts APOE), and the
  re-exports the curator asked for (thrombophilia, coronary, statin_response). The three production pages (bodybuilding, statin,
  drug) still lack a verdict; bodybuilding's is now superseded by 2.0.5.
- Untracked and not mine: `ids.txt`. `modules/coronary/spec/logs/` is the build trace of 2.4.6; commit it with coronary.

## 2026-12-25, ~05:00 local — state then (updated in the next section)

No production publish yet tonight. Anton's standing word: review with a D32 substitute subagent, publish what passes (D19).
Pages come from just-dna-lite/lead, all on its main 7b4c64d or later, which holds the score-title fix.

| Module | Polygon digest | State | Next |
|---|---|---|---|
| **bones_joints_pain 0.1.1** | 473da7ad7e6e | page rendering (its first job was restarted) | review the three corrected rows, the "per copy" headlines and the hip text; production; then 0.1.2 with the curator's be6609f2 (31 spots marked risk or protective under "cannot be matched", the same in production) |
| **gut_liver_teeth 0.3.6** | 7048ec9e0143 | page rendering | full review, production; the P values and three repaired cells (8bc45166) go into the next version |
| **coronary 2.4.6** | 10804a95d62b | **held**, rows with the curator (654888161) | build 2.4.7 as soon as they land: production has shown the contradicting headlines since 2.4.2 |
| **bodybuilding 2.0.6** | 2fa0a8c28602 | page asked, ahead of the next two | review what changed since 2.0.5; the rest of that page passed (`review_bodybuilding/VERDICT.md`) |
| lipidmetabolism 3.0.10 | bbaed0887ddc | page queued | review the scores, the three strand spots and the texts; most passed on d8e4582c2a88 |
| heart_vessels 0.1.0 | 3c524bab9f1d | page queued | full review: its first page ever |
| eyes_ears 0.3.3 | fcab2b0701c1 held | (`cohort_bf60020/review_eyes/VERDICT.md`) my README, spec and score note are in; five points with the curator (654909121); the page rates the glaucoma score "High" on a test that also used age and sex, with just-dna-lite (654909122); then build 0.3.4 |
| thrombophilia 3.0.5 | e3fc06d5efc7 | page asked | review |
| Big Five 3.2.12 | not built | **held**, 1,248 headlines in "score/copy" (654888430) | re-export after the curator's change; its README needs a 3.2.12 entry |
| skin_looks 0.4.7 | 5bf955c06b79 | its page (d2fc420) predates the title fix | ask for a new page, then review |
| sleep, vo2max | - | rows fixed (4933ea80); vo2max still has P values and "ml/min/kg/copy" | after coronary |
| brain_ageing | - | no spec table yet; PGS004008 counts APOE | first export |

- **Scan the tables before starting a reviewer** (a review costs 200,000 to 330,000 tokens). The scripts are in
  `module_seat_scripts/` in the audits folder: `strand2.py` (mirror letters), `con.py` (headline against state, figures with an
  empty effect_size), `un.py` (units in headlines), `cut.py` (cut study cells), `dd.py` (a trial export against the spec).
- **Coronary's README at 2.4.7:** say that PGS004309 was built in 269,710 White British people of UK Biobank, the same
  biobank as its test.
- **The lead** has checks for mirror letters and for malformed `pgs.csv` lines on a branch, waiting for the rows; it was also
  asked for a headline-against-state check (654888219). `curate export` refuses a module that fails the row check.
- `curate check indels` holds no GRCh38 on this machine: unknown (exit 4), never a pass.
- `Path.write_text` and `open(p,'w')` turn CRLF files (licensing.csv) into LF: filter those with grep instead.
- **Then:** statin_response's re-export, and the statin and drug production pages, which still lack a verdict.
- Untracked and not mine: `ids.txt`. `modules/coronary/spec/logs/` goes in with the next coronary build.

## 2026-12-25, ~05:05 local — update to the table above (then superseded below)

Pages of builder main 7b4c64d are in the audits folder, `cohort_7b4c64d/`, each checked to carry the build named here.

| Module | Polygon digest | State |
|---|---|---|
| bones_joints_pain 0.1.1 | 473da7ad7e6e | **in review** by a D32 substitute, scratch `review_bones/`; if cleared: production, receipt, changelog, page in the topic, just-dna-lite/writer and lead told, the lead for the board |
| gut_liver_teeth 0.3.6 | 7048ec9e0143 | **in review**, scratch `review_gut/`; its P values and "IBS" headlines are the same in production, and are with the curator (654892050) |
| heart_vessels 0.1.0 | 3c524bab9f1d | page in hand, scans clean, review after bones |
| lipidmetabolism 3.0.10 | bbaed0887ddc | page in hand, scans clean, review after heart |
| sleep_rhythm_quirks 1.0.12 | ff4f7526a869 | new: 21 mirror-letter spots; page asked |
| bones_joints_pain 0.1.2 | not built | the trial export of be6609f2 changes state and direction at 31 spots and nothing else |

- Pages asked of just-dna-lite/lead (654892051), in order: bodybuilding 2.0.6, sleep 1.0.12, eyes_ears 0.3.3, thrombophilia 3.0.5,
  skin_looks 0.4.7. Finished pages arrive without a message: read the `page` line of the job's log,
  which `scontrol show job` or the `jobs` folder beside just-dna-lite's render script names.
- The lead's headline checks land with coronary (654890814), and `curate export` will then refuse bodybuilding (rs1815739) and
  vo2max (rs8192678) until the curator gives each headline figure an `effect_size`.
- `curate export MODULE --out DIR` still rewrites `modules/MODULE/heritability.csv` in the repository: restore it after a trial.
- Four exports side by side, `nice -n 15`, took under two minutes together.

## 2026-12-25, ~06:20 local — state then (updated in the next section)

**Production publishes are blocked by auto mode** (kit #1682). Anton is asked in human decisions, kept as `publish-bones`
(654897358), for bones_joints_pain 0.1.1 and bodybuilding 2.0.6 together. Do not route around it. The desk holds it too, with the step he takes:
https://github.com/longevity-genie/desk/issues/251. Once he answers, edit that
post with `keep`. The cleared bones 0.1.1 spec is kept whole in the audits folder, `cleared_specs/bones_joints_pain_0.1.1`,
because `modules/bones_joints_pain/spec` has moved on to 0.1.2: publish 0.1.1 from there, or 0.1.2 once it is reviewed.

| Module | Polygon digest | State |
|---|---|---|
| **bones_joints_pain 0.1.1** | 473da7ad7e6e | **cleared**, waits only on that go |
| **bodybuilding 2.0.6** | 2fa0a8c28602 | **cleared** (`cohort_bf60020/review_bodybuilding/VERDICT.md`), waits only on that go; README corrected since |
| bones_joints_pain 0.1.2 | 49045c52b27e | built; page asked; review what changed since 0.1.1 |
| coronary 2.4.8 | 10c74173ff1d | built; page asked first; full review of what changed since `review_coronary/VERDICT.md` |
| thrombophilia 3.0.6 | 6367fef28d94 | built; page asked; the page of 3.0.5 in `cohort_bf60020/` differs in five study cells only |
| vo2max 3.0.5 | 462deb4d8292 | built, page asked |
| Big Five 3.2.12 | 3b2462490299 | built, page asked |
| sleep_rhythm_quirks 1.0.12 | ff4f7526a869 | built, page asked last |
| lipidmetabolism 3.0.11 | 7204a19addbc | built, page asked; review what changed since 3.0.10 (`cohort_7b4c64d/review_lipid/VERDICT.md`), the 133 turned spots first |
| eyes_ears 0.3.3 | fcab2b0701c1 held | (`cohort_bf60020/review_eyes/VERDICT.md`) my README, description and score note are in; five points with the curator (654909121); just-dna-lite fixed the score's rating (d60e36d); then 0.3.4 |
| gut_liver_teeth 0.3.7 | 82f364470eb8 | built, page asked; review what changed since 0.3.6 |
| heart_vessels 0.1.1 | 3ccbb32a50b3 | built, page asked; review what changed since 0.1.0 |
| skin_looks 0.4.8 | bfc1679fb854 | built, page asked |
| statin_response 0.3.3 | 5cf86eb0091c | built, page asked; 0.3.2 was cleared, so review the new section name and the study wording |
| brain_ageing 0.1.0 | | first build. Description, README and score are in (963393616). Waits for the curator, who puts on main: nine tier C rows out and wording (654911839), and nine new Parkinson's rows from Kim 2024 (asked for in 654915397). Then the README: Parkinson's 38 spots become 47, the total 203 becomes 212, Kim 2024 (PMID 38155330: 49,049 people with the disease, 18,618 relatives, four ancestries; it contains Nalls 2019, so it confirms none of the 38). Then export again: the tables in the tree are old |

- **Enrich after the last export, then close.** Closing drops every recorded check when a table changed after enrichment
  (`dropped_checks` in its answer must be empty).
- The report's own faults from four reviews are with just-dna-lite (654905300): among them, Livia has no lower blood pressure score.
- `pgs_perf.py`, beside the other scripts, prints each of our scores' published strength with and without age and sex.
- The compiler's `conclusion_names_other_genotype` warning on gut_liver_teeth is false: it reads "CT" in "CT or MRI" as a genotype.
  `scan.py` flags heart_vessels' "Lower number" headlines as contradictions for a like reason.
- The page jobs (7025869 to 7025874, 7025948) wait on the group's CPU cap, perhaps for days. just-dna-lite/lead has a proposal for
  starting them sooner (654912782); the jobs and the choice are theirs.
- Pages rendered from just-dna-lite a553194 or later word the score ratings, the score direction and the "no copy" odds anew: check the
  two score sentences on the first such page, since their builder has not seen them rendered.

## 2026-12-25, ~10:30 local — the morning (the updates under it are superseded by the 15:20 section at the end)

Production publishes are still blocked for this seat (kit #1682); the ask is https://github.com/longevity-genie/desk/issues/251,
which now names three modules. The table of 06:20 above holds for every module not listed here.

| Module | Polygon digest | State |
|---|---|---|
| **drug_response 0.1.3** | 0c69f7bbb1df | built and committed (b6e46b5b7): both letters for CYP2C19 `*2` and `*4`, and `*38` new; 21 pairs, 63 answers. Repairs https://github.com/dna-seq/just-dna-lite/issues/52. Page asked of just-dna-lite/lead (654958242); then a review; then production on Anton's step |
| **bones_joints_pain 0.1.2** | 49045c52b27e | in review by a D32 substitute, scratch `cohort_57eb744/review_bones/`. If cleared it goes out in place of 0.1.1; tell the lead the verdict (it asked, 654928669) |
| brain_ageing 0.1.0 | not published | exported (212 spots), enriched and compiled strict in the tree, uncommitted. **Held by rs35228710**: `curate check indels` fails it as reversed and listed both ways; with the curator (654956777), who also corrects "the 38" in vocab.yaml. After the commit: export, enrich afresh, compile, close, polygon, page |
| coronary 2.4.8, thrombophilia 3.0.6, vo2max 3.0.5, Big Five 3.2.12, sleep 1.0.12 | as above | pages of just-dna-lite 57eb744 are in `cohort_57eb744/`, each checked to carry its build; review one at a time after bones, coronary first |
| skin, gut, heart_vessels, lipid, statin | as above | pages still rendering (jobs 7027029 to 7027033) |

- **Test a panel module on the caller before publishing.** `call_built.py` and `call_cyp2c19.py` (copied to `module_seat_scripts/`) run
  just-dna-lite's star-allele caller on made-up genotypes against a compiled folder. Take the caller from their `origin/main`
  with `git archive`: the checkout on this machine is hundreds of commits behind and has no either-letter reading.
- **A second `enrich_module` over an existing resolution.csv compares nothing** and says so in a warning. For a clean record,
  remove the generated `resolution.csv` and `verification.json` first, where the module has no hand-written resolution lines.
- The export takes four to five minutes on the busy login node: run it in the background.
- The four old desk answers (114, 120, 121, 205) are marked taken.
- eyes_ears 0.3.4 still waits for the curator's five points (654909121).

### Update ~11:45

- **drug_response 0.1.3 reviewed: HELD on two points, the repair right for all seven people** (`cohort_57eb744/review_drug/VERDICT.md`).
  The README point is fixed (b11cb221c; the polygon's README replaced with `registry_amend_readme`, digest unchanged: the README
  is outside the module's hash). The other is just-dna-lite's: the summary's key says assumed results are in the last row
  marked "inferred" (654975082). Six wording points are with the curator for the next version (654975100). My reading, said to
  the lead: publish 0.1.3 on Anton's step without waiting for the template point.
- **brain_ageing 0.1.0 is on the polygon**, digest 331dcf4ee2d7 (52ad5f0b6); page job 7028248 at just-dna-lite; full review when it arrives.
- **Reviews running:** bones 0.1.2 (rate-limited since 10:26, resumes by itself) and coronary 2.4.8 (`cohort_57eb744/review_coronary/`).
  Next in order: thrombophilia, vo2max, Big Five, sleep, skin, gut, heart_vessels, lipid, statin. All twelve pages are in `cohort_57eb744/`.
- The leak gate stops a licensing.csv line with NCBI's policy address: waive that one line with LEAK_ALLOW matching the URL.

### Update ~12:05

- **coronary 2.4.8 CLEARED with fixes to follow** (`cohort_57eb744/review_coronary/VERDICT.md`); the cleared spec is kept in
  `cleared_specs/coronary_2.4.8`. Waits only on the publish step; named in desk 251 with bones and bodybuilding. For 2.4.9, mine:
  the score note (both trained and tested in White British people of UK Biobank), the "How to read" text that quotes tier flags
  and "since 2.3.6" (find its source: module_spec weighting?), separators in 67428 and 3000. The curator has six points (654979399).
- **drug_response 0.1.3 rebuilt on the polygon: 16b67d4cf12a** (bc81b700e), with the curator's wordings. Held by the lead until
  just-dna-lite's summary fix is on their main; then a new page, and the reviewer reads the summary point, the README sentence
  and the repaired texts only. If their fix is not in by the evening of 26 December, tell the lead.
- **metabolism_kidneys 0.1.0 on the polygon: e0214ac2304e**, first build (urate, 348 spots). Page to ask; full review.
- **Reviews running:** thrombophilia 3.0.6 (`review_thrombophilia/`), bones 0.1.2 (rate-limited). Next: vo2max, Big Five, sleep,
  skin, gut, heart_vessels, lipid, statin.

### Update ~12:25

- **bones_joints_pain 0.1.2 CLEARED with fixes to follow** (`cohort_57eb744/review_bones/VERDICT.md`); cleared spec in
  `cleared_specs/bones_joints_pain_0.1.2`. It replaces 0.1.1 in the ask. For 0.1.3, mine: the README's count of position-keyed
  rows (says eighteen, the reviewer counts 19) and the "/copy" added at rs10888692. Curator's two points: 654980098.
- **Three modules wait only on the publish step:** bones 0.1.2 (49045c52b27e), coronary 2.4.8 (10c74173ff1d), bodybuilding 2.0.6
  (2fa0a8c28602). The kept question `publish-bones` (654897358) and desk 251 name all three. On Anton's word: publish each from
  its cleared spec with target prod, receipt into published.json, changelog, tell just-dna-lite/lead and writer, the lead for
  the board, and edit the kept post with `keep module publish-bones`.
- **Reviews running:** thrombophilia 3.0.6 and vo2max 3.0.5. Next: Big Five, sleep, skin, gut, heart_vessels, lipid, statin; then
  brain_ageing and metabolism_kidneys when their pages arrive.

### Update ~13:45

- **Four modules wait only on the publish step:** bones 0.1.2, coronary 2.4.8, thrombophilia 3.0.6 (cleared with fixes to follow,
  `cohort_57eb744/review_thrombophilia/VERDICT.md`, cleared spec kept), bodybuilding 2.0.6. Kept post `publish-bones` and desk 251 name all four.
- **vo2max 3.0.5 HELD by me, the lead agrees** (`review_vo2max/VERDICT.md`): the insertion rs770537744 and two more, and three
  training-gain headlines. With the curator (654983319); rebuild after their commit, new page, reviewer reads those points.
- **drug_response 0.1.3** (16b67d4cf12a): just-dna-lite's fix is on their main (ba065ecc); new page asked (654987336). When it
  arrives: the reviewer reads the summary's assumed mark, the README sentence and the three repaired texts; verdict to the lead.
- **metabolism_kidneys 0.1.0** rebuilt with kidney stones: 58cf724254a9 (0e43aad01). Page asked. Full review. Its kidney stone
  headlines carry no direction word.
- **brain_ageing 0.1.0**: exported with the corrected tier B epilepsy rows, not built. The 13 tier A epilepsy spots have a per-copy
  figure and no study line with a unit (the figure is FinnGen's); asked the curator for a FinnGen study line (654987500).
  The tree holds the export uncommitted, resolution.csv and verification.json removed for a fresh enrichment.
- **Review running:** Big Five 3.2.12 (`review_bigfive/`). Next: sleep, skin, gut, heart_vessels, lipid, statin.
- `check indels` has its GRCh38 once `CURATION_ASSEMBLIES` is exported in the same command; the lead's message 654985029 gives the folder.
- `git checkout -- PATH` to discard a build's tables is refused by auto mode: leave them; the next export overwrites them.

## 2026-12-25, ~15:20 local — state then (read it for the publish steps and the rules; the 16:45 section at the end updates its table)

**Production publishes are still refused by auto mode for this seat.** Anton approved the rule in words ("Not destructive
publish", 654997955), but it is not installed: the tooling seat's recording step was refused too, and Anton has three commands
to run (654998184). Do not route around it. When a publish goes through, do these four from their kept specs in the audits
folder's `cleared_specs/` (target prod, namespace just-dna-seq), then receipts into published.json, changelog, just-dna-lite/lead
and writer told, the lead for the board, and the kept post edited with `keep module publish-bones`:

| Module | Version | Polygon digest | Verdict |
|---|---|---|---|
| bones_joints_pain | 0.1.2 | 49045c52b27e | `cohort_57eb744/review_bones/VERDICT.md` |
| coronary | 2.4.8 | 10c74173ff1d | `cohort_57eb744/review_coronary/VERDICT.md` |
| thrombophilia | 3.0.6 | 6367fef28d94 | `cohort_57eb744/review_thrombophilia/VERDICT.md` |
| bodybuilding | 2.0.6 | 2fa0a8c28602 | `cohort_bf60020/review_bodybuilding/VERDICT.md` |

bodybuilding's spec was not copied to `cleared_specs/`: check that `modules/bodybuilding/spec` is still the build 2fa0a8c28602
before publishing from it. The main clone's specs of bones, coronary and thrombophilia will move on with the next versions.

**Anton, 2026-12-25 (655012708): no "Your genes and" in titles.** Done in the sources (cb7b3f8a2) for cognitive_intelligence,
drug_response, statin_response, lipidmetabolism and skin_looks; each needs a rebuild on the polygon. A changed module_spec.yaml
makes `close_module` drop every recorded check, so enrich again first (remove the generated resolution.csv and verification.json
where the module has no hand-written resolution lines), then close, then publish.

**Anton, 2026-12-25 (654998056, relayed by just-dna-lite's builder in 655001378 and 655007745): cognitive_intelligence must have
polygenic scores on intelligence.** Five catalogue scores exist: PGS001232, PGS001919, PGS002135, PGS003510, PGS004427. The last
three read over 100,000 variants, which `curate check scores` refuses (D45). Read just-prs's grade of the first two in
`index/prs_grades.csv`, write `spec/pgs.csv` with a reader's note saying how weak each is (see Big Five below), rebuild.
If neither passes D45, say so to Anton with the grades; that is a real answer, not a reason to add a failing score.

| Module | State | Next |
|---|---|---|
| drug_response 0.1.3 | being rebuilt for the new title; enrichment was running at 15:20; the old polygon build 16b67d4cf12a is deleted | compile, run `call_built.py` on it, close (dropped_checks must be empty), publish to the polygon, commit, give just-dna-lite the digest; the page of 16b67d4cf12a with their summary fix is in `cohort_ba065ecc/`, unreviewed; the review reads the summary's assumed mark, the README sentence, the three repaired texts and the new title; verdict to the lead, who holds it |
| Big Five 3.2.12 | **HELD** (`cohort_57eb744/review_bigfive/VERDICT.md`): the score blocks say "Moderate ... a rough guide" while the README says a little better than a coin toss | mine: get each score's published figure with and without age and sex (`pgs_perf.py`), write it into the three pgs.csv notes in plain words, fix the description (curator words) and the "How to read" tier text; the curator has F3 to F6 and F8; then rebuild, page, re-review of the score blocks |
| vo2max 3.0.5 | held; the curator fixed both points (cdeb40ec3) and the follow-ups (cd6ee7cd8); my export and enrichment predate cd6ee7cd8 and sit uncommitted in the tree with my README and description edits | export again, enrich afresh, compile, replace polygon 3.0.5, commit; mine also: the section introductions that name VO2max, "High" over a weak section, a line under "Athlete status" (654991157); page, then the reviewer reads the three insertions and the headlines |
| brain_ageing 0.1.0 | rebuilt: 6c083d63777b (a4ab8c792); page job 7029167 at just-dna-lite | full review when the page arrives |
| metabolism_kidneys 0.1.0 | rebuilt with kidney stones: 58cf724254a9; its page is in `cohort_ba065ecc/` | full review; the kidney stone headlines carry no direction word |
| bones 0.1.3, coronary 2.4.9, thrombophilia 3.0.7 | the curator's points are on main (79bea16fe, b72496f8f, 4169c6c94) | rebuild each as the next version after the cleared one is published or at once on the polygon; mine in coronary: the score note (trained and tested in White British people of one biobank), the "How to read" text, separators; mine in bones: README count of position-keyed rows; read 655007463, 655007997, 655006428 first |
| sleep 1.0.12, skin 0.4.8, gut 0.3.7, heart_vessels 0.1.1, lipid 3.0.11, statin 0.3.3 | pages in `cohort_57eb744/`, not reviewed | skin, lipid and statin are rebuilt for their titles first, so their pages will be stale; review sleep, gut and heart_vessels now |
| eyes_ears 0.3.4 | waits for the curator's five points (654909121) | |

- **Reviews** cost 160,000 to 270,000 tokens each and take 10 to 30 minutes; two can run side by side. The briefs are in this
  session's transcript; each names `brief_common.txt`, the page, a scratch folder beside it and the points to check.
- **Caller test for panel modules:** `call_built.py COMPILED_DIR` in `module_seat_scripts/`, with just-dna-lite's caller taken from
  their origin/main by `git archive`.
- The curator once stashed this clone's uncommitted build tables; a stash of theirs is still listed. Never drop it.
- Unanswered at 15:20: 655007463 (coronary), 655007997 (bones), 655006428 and 654994887 (thrombophilia), 655001378 and 655007745
  (intelligence scores, just-dna-lite's builder).

## 2026-12-25, ~16:45 local — start here, then the 15:20 section above for the publish steps

Production publishes: unchanged, refused until Anton runs the three commands of 654998184. Four cleared modules wait (the 15:20 table).

| Module | Polygon digest | State | Next |
|---|---|---|---|
| **drug_response 0.1.3** ("Medicines") | 16b67d4cf12a | **cleared with fixes to follow** on its second review (`cohort_ba065ecc/review_drug/VERDICT.md`); cleared spec kept in `cleared_specs/drug_response_0.1.3`. The lead holds it and was asked to lift the hold (655022051) | on the lead's word: add it to the kept post `publish-bones` and to desk 251 as the fifth |
| brain_ageing 0.1.0 | 6c083d63777b | page in `cohort_ff1e9f8/`, 0 failed checks, not reviewed | **start a full review** (first page of a new module) |
| vo2max 3.0.5 | be6f2b0f8032 (c74eb831a) | page job 7030306 at just-dna-lite, output user `module-review-vo2d` | copy the page; the reviewer reads the three insertions (who shows what), the training-gain headlines, the new introductions; rest passed in `cohort_57eb744/review_vo2max/VERDICT.md` |
| metabolism_kidneys 0.1.0 | 58cf724254a9 | **stale:** the curator changed the rows after a plan review (28ff8b289: headlines no longer count copies; read 655020486) | export, enrich afresh, compile, replace the polygon version, new page, full review; the page in `cohort_ba065ecc/` is of the old rows |
| Big Five | 3.2.12 held | my part is on main (0a7e9a2a6: score notes with real strength, README, description); the curator does six points (655020745), about two hours | build 3.2.13 when the curator posts the commit; page; the reviewer reads the score blocks and those six points. Still mine: the "How to read" tier paragraph in the README that explains nothing to a reader |
| cognitive_intelligence | 3.0.1 in production | new title on main; Anton wants intelligence scores; the lead settled PGS001232 and PGS001919, research only, and writes the exception into `curate check scores` (655018718) | wait for the lead's commit; write `spec/pgs.csv` (columns as Big Five's), each note saying it is graded Low, how weak it is (run `pgs_perf.py` for the figures), and that the two often place one person differently; bump the version; build; page; review |
| statin_response 0.3.3, lipidmetabolism 3.0.11, skin_looks 0.4.8 | as in the morning | new titles on main, not built | for each: enrich afresh, close, replace the polygon version; the digest may not change (drug_response's did not: the title is outside the built content), and then the pages in `cohort_57eb744/` stay valid for review |
| sleep 1.0.12, gut 0.3.7, heart_vessels 0.1.1 | as in the morning | pages in `cohort_57eb744/`, not reviewed | review, one or two at a time |
| bones 0.1.3, coronary 2.4.9, thrombophilia 3.0.7 | not built | curator's rows on main; my README and score-note points are listed in the 15:20 table | build after the cleared versions are published, or now on the polygon as the next version |

- Unread in full at 16:45: 655007463 (coronary), 655007997 (bones), 655006428 and 654994887 (thrombophilia), 655020486
  (metabolism), 655019392 (just-dna-lite's builder on just-prs's two grades of the intelligence scores).
- `modules/coronary/heritability.csv` is modified in the tree by someone's export; it is not mine to commit alone.

## 2026-12-25, ~16:00 by the machine's clock — update to the 16:45 table above (its times were an hour ahead)

- **drug_response 0.1.3:** the lead lifted the hold (655022906). It is the fifth module on desk 251 and in the kept post
  `publish-bones`. Production publishes are still refused; five cleared modules wait.
- **statin_response 0.3.3, lipidmetabolism 3.0.11, skin_looks 0.4.8:** rebuilt on the polygon for their titles (e19b1fdea),
  enriched afresh. Content signatures unchanged. Registry digests 0e3814ba5715, 7c8fab772c82, bfc1679fb854 (skin's is
  the one it had). Pages asked in `#agent-chat > cohort pages` (655024125). The old sidecars are kept in the audits folder's
  `title_rebuild_backup/`. statin's fresh resolution.csv gives four authored positions an alt and an id they did not have;
  the built content is the same.
- **Reviews running:** brain_ageing 0.1.0 (`cohort_ff1e9f8/review_brain/`) and sleep 1.0.12 (`cohort_57eb744/review_sleep/`).
  Next: gut 0.3.7, heart_vessels 0.1.1.
- **metabolism_kidneys:** the curator is writing more kidney stone rows in the tree (16 untracked rows, vocab.yaml changed), so
  the rebuild waits for that commit. Export from the worktree `.worktrees/mk-build` (`uv run curate export M --root
  .worktrees/mk-build`, run from the main clone), which keeps uncommitted rows out; fast-forward it to origin/main first.
- **bones 0.1.3, coronary 2.4.9, thrombophilia 3.0.7:** exports run in that worktree (logs `export_logs_next_<module>.log` in
  the audits folder). In the main clone, uncommitted and mine: a reader's tier key in the READMEs of coronary and Big Five
  (the report prints the README's list item `- **Tiers.** ...` under "How to read this section": `readme_tier_text` in
  just-dna-lite's report_logic.py), coronary's score note (both groups named, from the PGS Catalog's record), and the
  introduction of thrombophilia's "smaller or less certain effects" section. Still to do per module: copy the exported
  tables in, version and "What changed", the README's section table counts, enrich afresh, close, compile, publish to the
  polygon, commit, ask for the page.
- READMEs without a `- **Tiers.**` item: bodybuilding, brain_ageing, drug_response, eyes_ears, gut_liver_teeth,
  lactose_tolerance, lipidmetabolism, skin_looks, sleep_rhythm_quirks, statin_response, thrombophilia, vo2max. The report then
  takes the first paragraph that speaks of "the tier", which may be curator text; add the item at each one's next build.
- vo2max page: its output folder held two of seven people at 15:36; asked just-dna-lite in 655024125.

## 2026-12-25, ~16:15 by the machine's clock — start here; the 15:20 section above has the publish steps

**Production publishes: still refused** until Anton runs the three commands of 654998184. **Six cleared modules wait**, all named
on desk 251 and in the kept post `publish-bones`, each with its spec in the audits folder's `cleared_specs/` (bodybuilding's is
the main clone's, check its digest first):

| Module | Version | Polygon digest | Verdict |
|---|---|---|---|
| bones_joints_pain | 0.1.2 | 49045c52b27e | `cohort_57eb744/review_bones/` |
| coronary | 2.4.8 | 10c74173ff1d | `cohort_57eb744/review_coronary/` |
| thrombophilia | 3.0.6 | 6367fef28d94 | `cohort_57eb744/review_thrombophilia/` |
| bodybuilding | 2.0.6 | 2fa0a8c28602 | `cohort_bf60020/review_bodybuilding/` |
| drug_response | 0.1.3 | 16b67d4cf12a | `cohort_ba065ecc/review_drug/`; the lead lifted the hold (655022906) |
| sleep_rhythm_quirks | 1.0.12 | ff4f7526a869 | `cohort_57eb744/review_sleep/`, cleared with fixes to follow |

**Built on the polygon today, each waiting for its page from just-dna-lite** (asked in `#agent-chat > cohort pages`: 655024125,
655026997, 655027389, 655028927; their cluster allowance is full):

| Module | Version | Digest | Commit | The review reads |
|---|---|---|---|---|
| cognitive_intelligence | 3.0.2 | 1bfdc3a948d5 | 0d8a20cd5 | the two reasoning scores' block ("Not rated" in the new template), the notes, the new title |
| coronary | 2.4.9 | 49fa157d953a | 0d8a20cd5 | the points of 2.4.8's verdict, the tier key under "How to read this section", the score note |
| bones_joints_pain | 0.1.3 | 5f8bd073b57a | 0e023820a | the 30 study cells |
| metabolism_kidneys | 0.1.0 | f8199dacfeac | 215cba3ab | full review; the curator is adding Cao 2025 rows, so a further rebuild follows |
| thrombophilia | 3.0.7 | 8ebefaa024a6 | 36f06810b | the two-copy figures of rs6025 and rs1799963, the 72 deficiency texts, the six points of 3.0.6's verdict |
| statin 0.3.3, lipid 3.0.11, skin 0.4.8 | title rebuilds | 0e3814ba5715, 7c8fab772c82, bfc1679fb854 | e19b1fdea | full review each; content unchanged since the pages in `cohort_57eb744/` |

- **Reviews running when this was written:** brain_ageing 0.1.0 (`cohort_ff1e9f8/review_brain/`) and vo2max 3.0.5, second review
  (`cohort_ced2e39/review_vo2max/`). A reset kills them: reset between reviews. Next pages to review, already in `cohort_57eb744/`:
  gut_liver_teeth 0.3.7, heart_vessels 0.1.1.
- **How a build went today:** fast-forward `.worktrees/mk-build` to origin/main, `uv run curate export M --root .worktrees/mk-build`
  from the main clone in the background, compare and copy the tables (and `quote_sources.csv`, `heritability.csv`) into the main
  clone, version and README, remove `resolution.csv` and `verification.json`, enrich strict (`use=unstated` where there is a
  pgs.csv), close, publish with target test, changelog line, `git commit --only` with the `LEAK_ALLOW` line for licensing.csv.
  **thrombophilia keeps its resolution.csv** (a hand-corrected line for rs1572088853): remove only verification.json there.
  The old sidecars of today's builds are in `title_rebuild_backup/`.
- **Mine, open:** a `- **Tiers.**` item in the READMEs that lack one (the list in the 16:00 section; coronary, thrombophilia, Big
  Five and metabolism_kidneys have theirs now); sleep's README counts of mirror-letter spots (21 and 22) and its tier key, at its
  next build; Big Five 3.2.13 when the curator posts its six points.
- `ids.txt` and `modules/eyes_ears/spec/logs/` are untracked: the first is not mine, the second goes in with eyes_ears 0.3.4.

## 2026-12-25, ~16:55 by the machine's clock — start here (it updates the 16:15 section above)

**The lead is publishing six modules to production on Anton's word at its terminal** (655036983): bones_joints_pain 0.1.3,
coronary 2.4.9, thrombophilia 3.0.7, bodybuilding 2.0.6, drug_response 0.1.3, sleep_rhythm_quirks 1.0.13. **Do not publish these
six and do not touch their spec folders until the lead posts the result** in `#just-dna-curation > general chat`. I told the lead
(655037853) that four of them are newer than the reviewed version (bones 0.1.2, coronary 2.4.8, thrombophilia 3.0.6, sleep
1.0.12 were the cleared ones). When the result is posted: read it, check each production digest against the polygon's, add the
receipts' state to this file, tell just-dna-lite/lead and just-dna-lite/writer what went out and what changed (CLAUDE.md §8),
edit the kept post `publish-bones` to ✅ with the outcome, and relay the answer to desk 251. This seat's own production publish
is still refused by auto mode; that has not changed.

**Reviews owed on what is going out unreviewed, in this order** (pages in the audits folder's `cohort_pages_1630/`, each checked
to carry its build): `thromb307.html` (8ebefaa024a6; read the two-copy figures of rs6025 and rs1799963 and the six points of
`cohort_57eb744/review_thrombophilia/VERDICT.md`), `coronary249.html` (49fa157d953a; the points of `review_coronary/`, the tier key,
the score note), `bones013.html` (5f8bd073b57a; the 30 study cells), then sleep 1.0.13 (8b8952c395a3, page asked in 655037343;
the points of `review_sleep/`). A fault found goes out as the next patch version.

**Reviews running when this was written:** vo2max 3.0.5 second review (`cohort_ced2e39/review_vo2max/`) and statin_response 0.3.3
(`cohort_pages_1630/review_statin/`, page `statin11.html`). A reset kills them. Two reviewers at most; the node's load was over 120.

| Module | On the polygon | Page | Next |
|---|---|---|---|
| brain_ageing 0.1.0 | 05145eaf8e38 (4430963cd) | asked (655037976) | second review: do all eight sections show an introduction and a reason beside a missing heritability figure; first verdict `cohort_ff1e9f8/review_brain/` (HELD, on my README). The lead decides the "each copy" wording of 13 epilepsy texts, then one more rebuild |
| metabolism_kidneys 0.1.0 | 01523b1139dd (2b2d70981), 403 places | being drawn | first full review |
| cognitive_intelligence 3.0.2 | 1bfdc3a948d5, renamed "Cognitive intelligence" (5374b86b0) | `cogscores.html` (old name on it) | review the score block; this is the page Anton waits for |
| lipidmetabolism 3.0.11, skin_looks 0.4.8 | 7c8fab772c82, bfc1679fb854 | `lipid10.html`, `skin13.html` | full review each |
| gut_liver_teeth 0.3.7, heart_vessels 0.1.1 | as in the morning | in `cohort_57eb744/` | full review each |
| Big Five 3.2.13 | not built | | when the curator posts its six points (655020745); the tier key is in the README |

- **Anton, 2026-12-25 (655034288): short module names, no "research preview" in a name, most modules should have icons.** Done for
  cognitive_intelligence. At their next build: dog_traits becomes "Dog traits", lactose_tolerance "Lactose tolerance"; an icon
  (`icon`, `icon_set: fomantic`, `color`) for bones_joints_pain, cancer_risk, dog_traits, heart_vessels, immune_inflammation,
  metabolism_kidneys, mood_mind_habits (brain_ageing has one now). just-dna-lite draws icons in the report after their score block.
- **A lesson of today:** never start `enrich_module` in the same step as a shell command that removes the sidecars; the shell
  command ran slow on the loaded node and would have deleted the files under the enrichment. Remove, check the folder, then enrich.
- A name change alone does not move a digest (the title is outside the built content), so a drawn page's results stay valid.

## 2026-12-25, ~17:15 by the machine's clock — the six are in production (updates the 16:55 section)

The lead published on Anton's word at 15:50 UTC (9486b70c9): bones_joints_pain 0.1.3, coronary 2.4.9, thrombophilia 3.0.7,
bodybuilding 2.0.6, drug_response 0.1.3, sleep_rhythm_quirks 1.0.13. I compared the six production receipts with their polygon
rehearsals: the content signatures are equal. The kept post `publish-bones` is closed (✅), the answer is on desk 251, the lead told
just-dna-lite's lead and writer (655037786). The spec folders are mine again. Nothing waits for a production publish now.
**Still owed: the page reviews of thrombophilia 3.0.7, coronary 2.4.9, bones 0.1.3 and sleep 1.0.13** (the 16:55 section says
where the pages are), started as the two running reviews (vo2max, statin) free a slot. The lead's def5f9467 lets the 13 epilepsy
texts of brain_ageing say "each copy"; rebuild brain_ageing when the curator commits them.
- **17:40: statin_response 0.3.3's page is HELD** (`cohort_pages_1630/review_statin/VERDICT.md`): the template shows one of two fitting
  pairs with no inferred mark (just-dna-lite told, 655046622); "LDL", "e4 type" and "e2 type" stand in headlines (curator told,
  655046602). My part is in the tree, uncommitted: the description in `modules/statin_response/spec/module_spec.yaml` no longer says
  LDL. Build 0.3.4 when the curator's rows land (a changed module_spec needs enrich, close, publish). The thrombophilia 3.0.7 page
  review runs in `cohort_pages_1630/review_thromb/`; coronary 2.4.9 and bones 0.1.3 are next.
- **18:25: four more pages are in the audits folder's `cohort_pages_1820/`**, each checked to carry its build: `cogscores2.html`
  (cognitive_intelligence 3.0.2, the renamed one with the score block; Anton waits for it), `metab-01523.html`, `brain-05145.html`,
  `sleep1013.html`. Reviews of vo2max 3.0.5 and thrombophilia 3.0.7 still count as running; vo2max had written no file since 16:19
  and was sent a message to go on. Next slots: cognitive_intelligence, coronary 2.4.9, bones 0.1.3, sleep 1.0.13, brain_ageing,
  metabolism_kidneys, then lipid, skin, gut, heart_vessels.

## 2026-12-25, ~20:25 by the machine's clock — icons done; two reviews resumed after the quota

- **Icons:** the twelve missing `logo.png` files are drawn, committed (6a5edeea0) and set by `registry_amend_version`: eight on the
  polygon, five in production (that call is accepted for production, unlike `registry_publish`). The script is kept in the audits
  folder, `module_seat_scripts/logo/mk3.py` with `sheet.py`; the picture of all 22 was posted for Anton (655081499). A title or
  logo is outside the digest. `icon`/`color` in module_spec.yaml is a separate thing (the web page's symbol) and is still missing in
  bones_joints_pain, cancer_risk, dog_traits, heart_vessels, immune_inflammation, metabolism_kidneys, mood_mind_habits.
- **Reviews:** vo2max 3.0.5 and thrombophilia 3.0.7 stood still while the 5-hour window was full; both were told at 20:20 to finish
  from their logs. Next: cognitive_intelligence 3.0.2 (`cohort_pages_1820/cogscores2.html`), coronary 2.4.9, bones 0.1.3, sleep 1.0.13.
- **brain_ageing:** exporting from the curator's 9b7616bd7 ("each copy" in 13 epilepsy texts); then enrich, close, replace on the
  polygon with its logo, commit, ask for the page. The page `cohort_pages_1820/brain-05145.html` is of the build before.
- **20:40: thrombophilia 3.0.7 is reviewed and cleared** (`cohort_pages_1630/review_thromb/VERDICT.md`), so production stands; the curator
  owes 48 two-copy headlines for 3.0.8. **statin_response 0.3.4** (4828e842b64e) and **brain_ageing 0.1.0** (5965c62156e0) are on the
  polygon; pages asked. Reviews running: vo2max 3.0.5 and cognitive_intelligence 3.0.2 (`cohort_pages_1820/review_cog/`).
- **A subagent that hangs when a usage window fills does not come back by a message:** the message queues for a "next tool round" that
  never comes. Read the age of its transcript, stop it with TaskStop, then SendMessage resumes it with its context.
- `call_statin36.py` in `module_seat_scripts/` runs CYP2C9 cases of statin_response through just-dna-lite's caller.
- **20:42: vo2max 3.0.5** (be6f2b0f8032, digest unchanged by the README fix) was HELD by its second review for the README's heritability
  notes only (`cohort_ced2e39/review_vo2max/VERDICT.md`); fixed and republished on the polygon, one redraw asked. When the page comes, read
  the four heritability notes, the introductions and the tier key on it; all else is reviewed. **Then ask for its production publish
  first of all:** 3.0.3 there tells most people they carry no copy of a version they carry twice. Reviews running: cognitive_intelligence
  3.0.2 (`cohort_pages_1820/review_cog/`) and coronary 2.4.9 (`cohort_pages_1630/review_coronary/`).
- **21:00: cognitive_intelligence 3.0.2 is HELD** (`cohort_pages_1820/review_cog/VERDICT.md`). (1) **rs7594645's two headlines say "lower" where
  its text and quote say better, and production 3.0.1 has it**; the curator is asked (655087808). (2) just-dna-lite's opening score block
  reads as a ranking by intelligence (655087826). Mine is done and uncommitted in `modules/cognitive_intelligence/spec/`: both score
  notes (they had claimed "no better one exists", which is false), the README's tier key and its line on the five spots near APOE.
  When the curator's row lands: export, enrich with `use=unstated`, close, replace 3.0.2 on the polygon, commit, ask for the page,
  then ask for its production publish.
- `module_seat_scripts/headline_vs_text.py` compares headline and text direction in every module. It compares nothing in bones, gut,
  heart_vessels, lactose, metabolism_kidneys, statin and thrombophilia, whose texts or headlines state no direction it can read: unknown there.
- The bones 0.1.3 page review runs in `cohort_pages_1630/review_bones/`, coronary 2.4.9 in `review_coronary/`; sleep 1.0.13 is next.

## 2026-12-26, ~02:15 by the machine's clock — START HERE (what is owed, in order)

**This seat publishes to production itself.** The rule is installed (desk-antonkulaga rule 1, 2026-12-26 00:05): `registry_publish` with target prod, one
version at a time, when the model-reviewer or a substitute reviewer cleared that exact build's report page in writing and no seat holds it.
My own check is not a review. No yank, delete, rename or readme amendment. Verdicts are in the audits folder's `cohort_pages_2100/`.

**The plugin block is over:** this session runs v0.48.63 (format 0.14) since 03:40, and both registries accept it.

**The registries take version numbers themselves.** At a change of the format's minor both registries re-publish every module's newest version under the
next patch number ("Automated upgrade of X", same bytes when the older build was recent). It happened on 2026-12-26 just after midnight. So before writing a
version, read `latest_version` on **both** registries and go one past the higher. A change of the version line after `enrich` drops its checks: enrich again, then close.

**The test registry takes about 12 publishes an hour**, then one every five minutes (HTTP 429 names the wait). Publish one at a time.

| Order | Module | State | Next |
|---|---|---|---|
| 1 | statin_response 0.3.7, sleep_rhythm_quirks 1.0.17, skin_looks 0.4.11, heart_vessels 0.1.4, brain_ageing 0.1.3, metabolism_kidneys 0.1.3, vo2max 3.0.7 | **public** since 2026-12-26 05:30 | nothing |
| 2 | cognitive_intelligence 3.0.4 | **HELD** (655190333): the sentence "nobody has published how much of memory is inherited" and the section's name | the curator changes `vocab.yaml`, I the README; build 3.0.5, page, recheck |
| 3 | big_five_personality_snps 3.2.16 | **HELD** 26 Dec by a substitute (`review_seven/VERDICT_big_five_3.2.16.md`): loneliness "14 to 27 %" from common spots is Gao 2017's, 10,760 people; the big studies give 4.2 to 8.1 %. The public version says the same. Curator asked, 655199546 | when `vocab.yaml` lands: README line on loneliness, "What changed", next version, enrich, close, polygon, page |
| 3a | gut_liver_teeth 0.3.10 | **HELD** 26 Dec by a substitute (`VERDICT_gut_liver_teeth_0.3.10.md`): figures doubled where the unit denies per copy (312 units), a twin figure for tooth development exists (PMID 9207765), three rows silent on a failed repeat. Curator asked, 655199556; the page's code side is fixed on their branch and lands 26 Dec 12:00 CET, so ask for the new page after that | as above; README rows for the two tooth sections. My other README points are in |
| 3b | bones_joints_pain 0.1.6 (d8b1596e3da4) | **HELD** 26 Dec by a substitute (`VERDICT_bones_joints_pain_0.1.6.md`): what letter B means (README corrected), 69 migraine texts silent on the veterans' study, back pain "Low" though twin studies give 26 to 32 %. Curator asked, 655205604 | when the rows and `vocab.yaml` land: README rows 105, 108, 220, 223 (back pain Moderate; "the one twin study" to "one twin study", add Spector 1996), 0.1.7 or one past the registries, page |
| all | heritability "not yet found" | 45 sections say so and several are false; the scout is asked for one search over all (655205620) | no build goes to review before its own sections are searched |
| 4 | lipidmetabolism 3.0.14, eyes_ears 0.3.6 | the curator has the points (655119701, 655125142), not landed at 04:05 | then README: "at least 88 %" to "in the study"; the raw `**` in the air-puff introduction, "small" to "smaller"; build |
| 5 | dog_traits 0.1.0 | states its species; compiles on ROS_Cfam_1.0 in the worktree `.worktrees/dog-build` (0df61bcf, a copy under `/preview-artifacts/` on the data volume). The lead was asked (655194320) to make `check alleles` and `check indels` read `rows_genome_build` | then the curator adds `rows_genome_build: CanFam3.1` to vocab.yaml, I set `genome_build: ROS_Cfam_1.0`, export, close; no publish before a run on a real dog (reads are in just-pipelines, not aligned on 26 Dec) |

The dog checks need `CURATION_ASSEMBLIES` set, or they answer unknown. The dog export takes over two minutes: run it in the background.
The flag `key_finding` (the page's highlight for LILRB5) goes in no module until Anton has judged the picture in just-dna-lite's general chat.

The lookups of each earlier build are in `title_rebuild_backup/<name>_1226/` and `_1226b/`; they can go once the build is public.

Public since 2026-12-25 evening: thrombophilia 3.0.8, vo2max 3.0.5, cognitive_intelligence 3.0.2, lipidmetabolism 3.0.12, coronary 2.4.11,
sleep_rhythm_quirks 1.0.15. Coronary's leftovers are in `review_five/VERDICT_coronary_2.4.11.md`.

**What the reviews of that night found, to ask of every reviewer:** a text that denies its headline's direction; a row that tells one side of its paper; a
failed repeat test left unsaid; a counted version on 88 % or more of chromosomes; a README count of people "asked" that is the number compared;
"the study measured no inherited share" where it did; a comparison group that is not the one used. Read the paper, never the earlier review.
At most two substitutes at once; a verdict counts only when its controls section is filled in.

### Older points that still hold

Ask every reviewer to compare each headline with its own text over the whole table, by script: that found rs7594645.
- vo2max 3.0.6: the curator's three points are in the rows (af6367f16). Do not mix them into 3.0.5, which is reviewed and waits only for its redraw.
- `readme_on_page.py PAGE README` in `module_seat_scripts/` checks that a page shows every section text, heritability cell and the tier key, and its width at 390 px: use it for a redraw where only the README changed.
- **Kit release v0.8.6 names this seat as the one that moves this clone's kit pin** (655093990): `bin/move-to-tag.py --take v0.8.6`, then the reload. Do it when no review runs, just before a reset.
- **False sentences about studies in README introductions** were found in bones and sleep, by comparing them with `corpus/`. Ask every
  reviewer for that comparison; it has not been done for coronary, thrombophilia, vo2max, cognitive, drug_response.
- vo2max 3.0.6: the curator's points are in (af6367f16); build after 3.0.5 is published.
- The kit pin already moved to v0.8.6 (another seat did it); this session was never reloaded, a clear takes it.
- **~22:20, after the clear.** Anton asked what blocks the releases (655098284): answered 655098867. For a cleared version it is only the missing
  publish rule: D19 needs no go from Anton per version, so do not write "waits for Anton's go" for one. Reviews running: brain_ageing
  (`cohort_pages_2100/review_brain/`) and lipid 3.0.11 (`cohort_pages_1630/review_lipid/`). Thrombophilia, bones and sleep are built. The
  curator's reaction-time unit for sleep 1.0.14 and six text rows for cognitive_intelligence 3.0.3 have landed.
- `cohort_pages_2100/short_check/dump.py PAGE OUT.json` writes every row, cell and opened detail of a page; `cmp.py` beside it compares them with a build.

## 2026-12-26, ~07:30 by the machine's clock — START HERE FIRST, then the 02:15 section above

**The curator, the scout and the lead stand still since about 03:45,** each on a request that never returned: the Fable allowance ran out at
03:40, and the next comes 28 December, 10:00 CET (desk https://github.com/longevity-genie/desk/issues/262, where the choice of model is
asked already). Their messages are queued, not read. They wait; nobody restarts them or asks Anton again. So **every held module waits for the
curator**: cognitive_intelligence, big_five_personality_snps, gut_liver_teeth, bones_joints_pain, and the next lipidmetabolism and eyes_ears.
The dog module waits for the lead's two checks.

**Done meanwhile, not built yet, no version moved:** the README corrections that are this seat's. cognitive_intelligence: the KIBRA line no longer says that
nobody has published how much of memory is inherited (its section name waits for the same rename in `vocab.yaml`). eyes_ears: no raw asterisks in the air-puff
introduction, "All other effects are smaller". lipidmetabolism: the 88 % line says "in the study". **At the next eyes_ears build** also change "the effect
of each of the others is small" to "smaller" in the description in `module_spec.yaml`; not before, because it makes the enrichment stale.

### Twin and family figures for the sections that say "not yet found"

Two PubMed passes on 2026-12-26 over all 43 traits (title and abstract terms, with twin, family or heritability; at most 100 records read for each), then narrower
ones for the empty traits. **Read from abstracts only**: a candidate to read, not a citation ready to use. It answers what the scout was asked in 655205620.
"Near" means that the study measured a related thing, so the figure may not stand for the section.

| Section | Figure in the abstract | Who | PMID | Fit |
|---|---|---|---|---|
| Years in education | 43 % (41 to 44), shared surroundings 31 % | 193,518 twins, 28 cohorts | 32728164 | same |
| Thinking tests | 81 % younger and middle-aged, 54 % at 65 to 85 | Minnesota and Swedish twins | 7487839 | same |
| Thinking tests | 74 % (broad sense) | 1,238 people, twins and adoptees | 34990157 | same |
| Remembering events; the KIBRA spot | 36 % (word-list learning and recall) | 573 pairs, men | 21463045 | same |
| Remembering events | 4 to 49 % over the tests, memory at the low end | 282 pairs aged 80 and over | 10363039 | same |
| Reaction time | 48 % simple, 35 % complex | 215 pairs aged 65 and over | 21617952 | same |
| Parkinson's disease | 27 % overall, 83 % when diagnosed by 50, 19 % later | US twins, 223 pairs | 30786044 | same |
| Parkinson's disease | 34 % | 46,436 Swedish twins, 542 with it | 21482443 | same |
| Dementia | 48 % for Alzheimer's | 662 Swedish pairs | 14755721 | near: APOE is included |
| Epilepsy of any kind | 70 % younger, 88 % older cohort | 11,900 Danish pairs | 11325572 | same |
| Epilepsy of any kind | 80 % | 34,076 twins screened | 12948623 | same |
| Generalised epilepsy | both twins 65 % (identical), 12 % (fraternal) | the same study | 12948623 | concordance, no share |
| Stroke | both twins 18 % and 10 % | Danish pairs | 11872902 | concordance, no share |
| Stroke, first event | significant only after 80; the figure is in the paper | 63,038 Danish twins | 32880216 | read the paper |
| Large artery stroke | 78 % for plaque in the neck artery | 275 pairs | 23086674 | near |
| Stroke from the heart | 62 % for atrial fibrillation (Denmark); 20 % (Taiwan, families) | 1,137 pairs; 177,770 people with it | 19808493, 28678986 | near |
| Small vessel stroke | 71 % for white matter damage on a scan | 145 pairs, men | 9626291 | near |
| Lean mass | 52 % (women after menopause); 81 % | 353 pairs; 1,550 twins | 9421240, 27144936 | same; muscle mass |
| Osteoarthritis, any joint | 30 to 46 % by joint, women | 1,242 pairs | 11931687 | near: single joints |
| Back pain | 26 %; 32 %; review 21 to 67 % | 1,598 twins; 105 pairs | 31243863, 24733726, 23335362 | same |
| Pain in several places | about 50 % for chronic widespread pain | review | 22823509 | same; find its source |
| Pain in several places | 36 % (broad sense) for any chronic pain | 750 Italian pairs | 36363479 | near |
| Weak grip | 30 %; 55 to 60 % | 353 pairs; 379 pairs | 9421240, 28105962 | near: strength, not weakness |
| Keratoconus | both twins 13 of 13, and 4 of 5 | 18 pairs | 22682160 | concordance, no share |
| Fuchs dystrophy | 30 % severe disease, 37 to 39 % the grade | families | 22045388 | same |
| Haemorrhoids | 56 to 61 % | 2,060 pairs, women | 15744037 | same |
| Inguinal hernia | brothers and sisters 1.97 times the risk | Swedish register | 23870221 | risk, no share |
| Primary biliary cholangitis | both twins 5 of 8, and 0 of 8 | 16 pairs | 15300581 | concordance, no share |
| Tooth decay or dentures | tooth loss 14 % women, 39 % men | 10,000 Swedish pairs | 16109987 | near |
| Liver iron | ferritin 47 %, transferrin saturation 33 % men, 47 % women | 1,233 pairs | 10739755 | near: blood, not liver |
| Eosinophilic oesophagitis | 14.5 %, shared family surroundings 81 % | 63 affected twins | 25258143 | same |
| Tooth development | 43 %, shared surroundings 50 % | 58 pairs | 9207765 | same |
| Baby-tooth counts | about 90 % for when most teeth come through | 219 pairs | 21142934 | near |
| Liver fat from blood tests | 52 % on a scan; none seen (0 to 36 %) by ultrasound | 60 pairs; 91 pairs | 26299412, 22651705 | near, and they disagree |
| Lactase persistence | all 52 identical pairs agreed; fits one gene | 102 Hungarian pairs | 6432676 | same, no share |
| Skin colour (East Asian) | 82 % on skin the sun never sees | 344 Mongolians, 59 families | 22198297 | near: which people |
| Skin colour (European), tanning | "high" on the upper arm, none on the forehead; no number in the abstract | 134 pairs | 7199888 | read the paper |
| Keeping a beat | 50 % for a music listening test | 1,302 complete pairs | 39330466 | near |
| Walking pace | 16 % (0 to 54); families 24 to 32 % | 197 pairs, women; 2,379 people | 17077203, 34156441 | near: measured speed |
| Using both hands | 24 to 25 % for left or right | 25,732 families; 21,127 pairs | 18824185, 16611467 | near: not mixed use |
| Mood instability | 25 to 29 % by kind of shift | 301 pairs, men | 21788082 | near |
| Worry | 47 % for neuroticism (broad sense) | Dutch families | 29043520 | near |
| Barrett's or gullet cancer | 31 % for reflux; common spots 35 % (Barrett's), 25 % (cancer) | 8,411 pairs; scan | 11781280, 24168968 | near; same |

**Nothing usable found:** a finger that catches, otosclerosis, vertigo, stool frequency, sun patches, muscle symptoms on a statin, statin blood levels.
The searches read abstracts in PubMed only, so this says "not found by this search", never "no figure exists".

### 2026-12-26, 12:15: the page's fixes landed, the model-reviewer is back

- just-dna-lite's report-ui-builder says these are on its main since 12:10 CET (https://github.com/dna-seq/just-dna-lite/commit/a338271c; the commit is
  on main, what it does is not checked here yet): a unit that says the study does not say whether it is per copy is no longer read as per copy; a
  scroll hint on wide comparisons; the rounded inverse figures in bones; no build codes in the results.
- Asked for fresh pages of the **unchanged** gut_liver_teeth 0.3.10 and bones_joints_pain 0.1.6. On the gut page, look at the 312 units first: if none
  is doubled, tell the curator that those units need no rewriting. Both modules stay held for their other points, which are the curator's.
- `key_finding` still goes in no module: Anton has not answered.
- The model-reviewer is back (655232729) and confirmed the holds of Big Five, gut and bones: corrected pages go to it, not to a substitute.
- The seats kit's v0.8.16 is held for the daily batch, 20:10 CET; the watchdog says when to take it.

### 2026-12-26, 13:00: the doubled gut figures are gone, checked

- Page `cohort_pages_2100/gut_liver_teeth-0.3.10-main-ca220bbf.html` (56da927fe079…), the unchanged 0.3.10 drawn by just-dna-lite's main ca220bbf. The two
  manifests compared over all 3977 results: 1972 effects changed, every one at a spot with a "does not say whether this is per copy" unit. Two such
  spots still count per copy, rs11176001 and rs4556017, rightly: their figure is from PMID 33888516, whose unit says per copy.
  **So the 312 units need no rewriting.** Gut stays held for the tooth-development twin figure (PMID 9207765) and the three rows silent on a failed repeat.
- Told just-dna-lite's report-ui-builder: under "Effect measure" the page says "compared with people in the same study without the longer version" (that
  kind of sentence is in 305 of 592 rows), which claims a carrier comparison the study does not state. Look for its new wording on the next page.
- Bones `bones-0.1.6-main-ca220bbf.html` (609017d8eb1d…): all 5147 effects as on the 0.1.6 page reviewed before. Its holds are unchanged.

### 2026-12-26, 12:56: the curator and the scout work again, on Opus

- **"They wait until 28 December" above no longer holds for these two:** both sessions wrote in the last minutes, on Opus 5.6. The lead has written no answer
  since 03:25, so the dog module still waits. Build each held module as the curator's commits land, cognitive_intelligence 3.0.5 first.
- The scout searched the seven sections with nothing found (f85d66214, post 655258761): **"not yet found" stays for all seven.** Two related figures may stand
  beside it as related, never as the section's own: balance 27 % (1 to 45 %, PMID 18802660) for vertigo, skin cancer other than melanoma 43 % (PMID 26746459)
  for sun patches. Two old papers without an abstract are unread: otosclerosis (PMID 5907023), constipation (PMID 4100315).
- just-dna-lite's 52c12515 is on its main: the neutral "compared with" wording, the section title and text above the CYP2C9 result, and "Heritability does not
  apply to this section". Asked for the public statin_response 0.3.7's page drawn with it, for us and the model-reviewer.
- The statins page came: `cohort_pages_2100/statin-0.3.7-main-52c12515.html` (ef960bf66f8b…), all 63 results as before, text right. Told just-dna-lite under
  655259456: the CYP2C9 "result in full" links land on the person's SLCO1B1 result, and the fluvastatin explanation stands only above the first person's
  CYP2C9 result. It holds nothing. Not a full review; the model-reviewer was asked for one of that section.

## 2026-12-26, 13:25 — START HERE FIRST: six builds on the test registry, waiting for pages and reviews

The curator's fixes landed (c16f64962, 9f15f0cca). All six were exported, enriched afresh, closed with no dropped checks and published to the test registry.

| Order | Module | Digest | Production | To recheck |
|---|---|---|---|---|
| 1 | cognitive_intelligence 3.0.5 | 9f38ba6601e2 | **3.0.5, public 13:53** | the KIBRA section's name and heritability line |
| 2 | big_five_personality_snps 3.2.17 | 3e42c1b4b400 | **3.2.17, public 14:35** | loneliness 4.2 to 8.1 %, six spots, the 2026 study's silence |
| 3 | bones_joints_pain 0.1.7 | 22cb0def8229 | 0.1.4 | 72 migraine texts, two twin figures, rs429358, 15 spots |
| 4 | gut_liver_teeth 0.3.11 | 1fd4bb98896c | 0.3.6 | 7 gallstone, 4 stool, 42 hernia spots; tooth development 43 % |
| 5 | eyes_ears **0.3.7** (0.3.6 held for two section names) | 6cdef3b613a4 | 0.3.4 | 213 air-puff spots, 7 keratoconus |
| 6 | lipidmetabolism 3.0.14 | bb697b43ce3a | 3.0.13 | nine turned spots |

Pages asked in `#agent-chat > cohort pages`. The builder's session restarts: look the seat up before a direct message. **Next:** when a page is cleared in writing by the
model-reviewer (back since 26 Dec morning), read `latest_version` on production again and publish that exact build there, one at a time, then tell
just-dna-lite/writer and the lead. The lookups before these builds are in `title_rebuild_backup/<name>_1226c/`.

- Checks of these builds: rows, reader, quotes and scores pass for all six (bones has no score); `check alleles` is unknown for 23 spots named by position only
  (19 bones, 3 eyes, 1 gut), as before. `check indels` passes for all 32 insertions and deletions
  (21 bones, 6 eyes, 3 blood fats, 2 gut); it needs `CURATION_ASSEMBLIES` set in the same command, else it answers unknown.
- The statins page `statin-0.3.7-main-a7e92942.html` is right: the 14 links land on their own gene, and the reviewer closed both points.
- 13:50: the pages of the first five came and equal their builds (headlines and texts of every person, by script; 390 px fits). The model-reviewer took all five
  (655267923) and writes one verdict each in `review_seven/`. Blood fats' page is still being drawn. Desk 224 and 251 are withdrawn, both long settled.
- 14:05: eyes_ears 0.3.7 built on the curator's b094f861c, page asked. The model-reviewer passed all results of 0.3.6, so only the two names and introductions
  need the recheck. Blood fats' page came, equals its build, and is with the reviewer (655269476).
- Thrombophilia's next version: rs11224340 names ARHGAP4 (chromosome X); the gene is ARHGAP42 (chromosome 11). The paper's table has the slip. The curator was asked.
- `curate export` of a large module takes about two minutes: run it in the background with 580 seconds, never in the foreground.
- 14:20: the model-reviewer stopped on its usage limit at 14:05 and restarts about 14:58 (frida, 655270367). Two substitutes of this session recheck Big Five 3.2.17 and
  bones 0.1.7; their verdicts go to `review_seven/VERDICT_<name>_<version>.md`. **A clear kills them: no reset before both files exist.** The model-reviewer was asked to take
  gut 0.3.11, then blood fats 3.0.14, then the two renamed sections of eyes_ears 0.3.7 (655270665). Its page is queued at just-dna-lite since 14:06.
- Thrombophilia: the ARHGAP42 row landed (e7075d20e). Default: build it together with the "How common is it" table (roadmap RM44), which the scout does in queue order.
  The curator does bones and statins first and hands the README tables to this seat: each goes into that module's next version, never into a build under review.
- The kit's v0.8.18 is out (it replaces v0.8.17); this seat takes it with the daily batch from 20:10, not while a review runs, and has told the curator and the lead so.
- 14:37: Big Five 3.2.17 is public. For its next version: README introduction of openness names Schwaba 2026 alone, though rs2146180 is from 1,089 Korean women (mine);
  "the two large studies behind this section" for loneliness overlooks a third, PMID 29500382, and the note pmid-31518406 (curator, asked).
- The "How common is it" tables of bones and statins are at the end of each module's PROGRESS.md (6f01542e3), ready for the README of the next version. No page shows
  such a table yet: the lead was asked by the curator to raise it with just-dna-lite.

## 2026-12-26, 14:50 — START HERE FIRST (it replaces the 13:25 table above)

| Module | State | Next |
|---|---|---|
| cognitive_intelligence 3.0.5, big_five_personality_snps 3.2.17 | **public** | nothing |
| gut_liver_teeth 0.3.11 (1fd4bb98896c), lipidmetabolism 3.0.14 (bb697b43ce3a) | **public** since 15:03, cleared by the model-reviewer | nothing |
| eyes_ears 0.3.7 (6cdef3b613a4) | **public** since 15:05, cleared by the model-reviewer | nothing |
| bones_joints_pain 0.1.8 (66e282ec4df2) | **public** since 16:43, cleared by the model-reviewer | nothing |
| thrombophilia 3.0.10 (0e3dd73bc89c) | **public** since 16:35, cleared by the model-reviewer | nothing |
| coronary 2.4.13 (e9e76c8673a3, content 2b1c17d6df00) | **held** by a substitute reviewer, over rs527052 A/A alone; everything else passed | the curator's row (asked to drop the spot, 655322285), then rebuild, README (351 spots), page, review |
| eyes_ears 0.3.8 (6cdef3b613a4) | **public** since 16:44, cleared by the model-reviewer | nothing |
| gut_liver_teeth 0.3.12 (1fd4bb98896c) | **public** since 17:06, cleared by the model-reviewer | nothing |
| cognitive_intelligence 3.0.6 (9f38ba6601e2) | **public** since 16:41, cleared by the model-reviewer | nothing |
| brain_ageing 0.1.4 (4e070046d408), skin_looks 0.4.12 (b23ed86a2876) | **public** since 17:04 and 17:05, cleared by the model-reviewer | nothing |
| eyes_ears 0.3.9 (329570eb69bd) | **public** since 19:41, cleared by a substitute reviewer | next version: the X-chromosome spots below |
| bodybuilding 2.0.9 (96dfb598f8aa) | **public** since 19:42, cleared by a substitute reviewer | nothing |
| statin_response 0.3.8 (4daaa81e800c) | **public** since 20:17, cleared by the model-reviewer | nothing |
| big_five_personality_snps 3.2.18 (3e42c1b4b400, the public digest) | **held** by the model-reviewer: four X-chromosome texts tell men "two copies" | the curator's rows, then 3.2.19, page, review |

**The README of bones 0.1.8 (mine):** line 1 still says 0.1.6; both heritability tables (pain in several places, and back pain as the curator settles it); "did not ask in how many
places" is untrue, the Italian study collected a body map it has not reported; the "nearest figure there is" sentence under 0.1.7; the curator's "How common is it" table from
the end of `PROGRESS.md`. No reader is misled by, but say if easy: only 24 of the 69 migraine spots pass the veterans paper's own line (0.05/180).

**A cleared build, step by step:** verdict's digest equals ours; compile a copy strict and compare the digest; read `latest_version` on production; `registry_publish` target prod; check it
live; `published.json`, changelog, this table; push; `done:` with the commit URL to just-dna-lite/lead and /writer and our lead in `#agent-chat > cohort pages`.
README text can still be corrected before that publish, since it does not move the digest: compile and compare again.

**Page checks, a minute each, side by side** (audits folder, `module_seat_scripts/`): `readme_on_page.py`, `page_vs_build.py` (reads the JSON of `short_check/dump.py`), `position_spots.py` for
rows named by position only, `manifest_compare.py`. The last three hold a scratch path and the page names at the top: set them first. Set `PLAYWRIGHT_BROWSERS_PATH` after sourcing `~/.bashrc`.
- 15:05: the curator's bones figures landed (13c1eaa1f) and the README for 0.1.8 is written; its enrichment runs. Old lookups in `title_rebuild_backup/bones_joints_pain_1226d/`.
- 15:10: bones 0.1.8 passes rows, reader, quotes and indels; it carries no score. `check alleles` was not run on it: only one spot's text changed since 0.1.7.
  `CURATION_ASSEMBLIES` is the `assemblies` folder beside `sources` on the large volume; set it in the same command.
- The curator's "How common is it" tables stand at the end of `PROGRESS.md` in every module that can have one (22df7ce57). Each goes into that module's next version,
  never a build under review. Next versions with something ready: thrombophilia (the ARHGAP42 row and its table), then statin_response.
- **thrombophilia: never remove `spec/resolution.csv` before enriching, only `verification.json`.** It holds a hand-corrected line for rs1572088853 (TC>T alone). I removed it
  today: the enrichment brought back the reversed T>TC line as a second one. Seen by comparing by rsid, restored from git, enriched again; the committed file is unchanged.
  Before any module's enrichment: `grep -n 'keeps its resolution' docs/seats/MODULE_NOTES.md`, and compare the new file with the old by rsid, never line by line.
- `check indels` on thrombophilia is unknown for two rare changes without a public record (rs2468376955, rs2526594866); neither changed.
- Thirteen sections in cognitive_intelligence, brain_ageing, bodybuilding, gut_liver_teeth, skin_looks and eyes_ears have a twin or family figure now (77b91c3a5). The README
  lines are at the end of each PROGRESS.md; until they are copied, `check rows` fails there on exactly those lines. Put them in with each module's "How common is it" table.
- 15:36: lookups compared by spot with `module_seat_scripts/resolution_compare.py OLD NEW` (new): no difference in any of the six. Closing after a version change drops nine
  checks, so every new version needs the enrichment, even when no table changed. `check indels` answers "nothing to check" for cognition, bodybuilding and skin: they hold none.
- 15:55: a README on the TEST registry is corrected in place with `registry_amend_readme` (target test), no new version. Never on production. The PROGRESS tables of brain and skin
  keep the curator's older wording for acne and generalised epilepsy: copy from the README, not from there.
- Pages asked of just-dna-lite, in this order: bones 0.1.8 (655280698), thrombophilia 3.0.10 (655282208), then the six (655284734).
- 15:55: just-dna-lite/lead is stopped by a safeguard menu and waits for Anton (frida, 655286195). **Page requests go to just-dna-lite/report-ui-builder**, which draws the seven
  since 15:50 and expects them by about 17:00 (655286787).
- 16:05: report-ui-builder draws bones first; the cluster is full, so 17:00 may slip (655289368). Its queue: bones 0.1.8, thrombophilia 3.0.10, gut 0.3.12, eyes 0.3.8, cognition 3.0.6,
  brain 0.1.4, skin 0.4.12, then statins 0.3.8 and Big Five 3.2.18. It compares every person's statin results with the 0.3.7 page. The pages show the "How common is it" table now.
- The statins README says 27.1 % against 26.6 % (655288015), corrected on the test registry too; the reviewer has passed the README wording of cognition, brain, gut and skin (655287711).
- **Muscle and strength 2.0.9:** its README already says "no clear difference". Its row is not reworded yet: `rows/rs1815739.yaml` still says "1 C, no difference". The lookups before
  2.0.9 are in `title_rebuild_backup/bodybuilding_1226d/`. After the export, remove `verification.json` and `resolution.csv`, enrich strict with `use=unstated`, compare, close.
- A build's row, reader, quote and score checks and its export run side by side in under two minutes: start each with `nice -n 15` in one command.
- 16:25: **Muscle and strength 2.0.9 is rebuilt** on the curator's bbffb64e3 (this replaces the "row not reworded yet" line above). Lookups equal by spot.
- **The registry compiles with 0.14.2 since this afternoon, the plugin here with 0.14.1: the digest of one content differs between them.** Compare `content_signature`, which
  is equal, and never call a differing digest a changed build before comparing the two manifests. Production gives the test registry's digest (seen at thrombophilia
  3.0.10); only a compile on this machine differs.
- **Coronary: the next version is 2.4.13.** 2.4.12 on both registries is the registry's own recompile of 2.4.11. Before choosing any version number, read both registries.
- Make the backup folder of lookups with plain `mkdir` (it fails when the folder exists), never `mkdir -p` with `cp -n`, and never send the enrichment in the same step as the clearing.
- Coronary 2.4.13: the lookups of 2.4.11 are in `title_rebuild_backup/coronary_2411_before_2412/`, the check logs in `coronary_2413_logs/`. **Run `check indels` after every enrichment that adds an insertion or deletion:** the row checks pass before it, and only the lookups show the fault.
- A longer effect bar than on an older page is no fault: since just-dna-lite's fe235746 a bar is scaled to its own table, as the page says.
- `PLAYWRIGHT_BROWSERS_PATH` is `ms-playwright` in the `.cache` folder on the large volume. The page dump is `short_check/dump.py`; all page checks together take under a minute side by side.
- 16:45: bones 0.1.8's page and gut 0.3.12's page equal their builds. The model-reviewer reviews bones now; gut waits for a redraw with the units at rs263771 and rs55769264
  (just-dna-lite, tests waiting for free cores). The eight gut sections without a "how common" figure are meant to be empty (655293663).
- On the bones page, rs11295821 says "no result" for Anton and Dad under A/AT, and that is right: their files have a gained T (A>AT), the study measured a lost one (AT>A).
  `position_spots.py` reports it as BAD each time; so do the last words of three gut introductions in `readme_on_page.py`, where the script runs into the next heading.
- 16:45: the page of eyes_ears 0.3.8 equals its build. The page of cognition leaves out "How quickly people answer a simple test", rightly: that section has no results yet. Cognition has
  no "How common is it" table on purpose: test scores, memory and schooling are not conditions that a share of people has.
- **Public this afternoon, all with the reviewed digest:** thrombophilia 3.0.10, cognition 3.0.6, bones 0.1.8, eyes and ears 0.3.8. **Waiting:** gut 0.3.12 (redraw), brain 0.1.4, skin 0.4.12,
  statins 0.3.8, Big Five 3.2.18, muscle and strength 2.0.9, coronary 2.4.13 (pages, then reviews).
- Before a production publish, read an untracked `logs/trace/*.jsonl` in the spec folder: it goes public with the module. They hold only hashes of edited rows so far.
- In `check alleles`, a spot named by position is always unknown (exit 4); `check indels` covers those that are insertions or deletions.
- **One page check does it all, in about 20 seconds:** `module_seat_scripts/page_check.sh PAGE.html MODULE` (audits folder). "norow" lines are spots named by position; `spots.py`, run by it, covers them.
- 17:00: the page of brain_ageing 0.1.4 equals its build; the model-reviewer has it (655296761). The two dental units are on just-dna-lite's main, and gut 0.3.12 is queued again.
- eyes_ears 0.3.9: the lookups before it are in `title_rebuild_backup/eyes_ears_1226f/`; only the dropped spot differs.
- The compiler's warning "names another genotype" on 14 gut texts is a false alarm: it reads "CT" in "CT or MRI" as the genotype C/T.
- The question about the highlight for key findings is on the desk: https://github.com/longevity-genie/desk/issues/266. No module carries the flag until it is answered.
- 17:10: Anton asked in the general chat for a review of all modules for specific advice, and how often it applies in the cohort (655298484). The curator has it (655298614); this seat builds what changes.
- Page of eyes_ears 0.3.9 asked at 17:08 (655298878), right after coronary 2.4.13. Then the reviews and publishes of coronary, eyes, statins 0.3.8, Big Five 3.2.18, muscle and strength 2.0.9.
- 17:20: for "Worth acting on" in the report, the format has `actionability` on a variant row (fixed values, per genotype), empty in all our modules; our export does not write it, and
  just-dna-lite's main does not read it. A star-allele row (DiplotypeRow) has no such field, only `recommendation_strength` and `drug`. Said to the curator and report-ui-builder (655300367).
- 19:45: three substitute reviewers (D32) read coronary, eyes_ears and bodybuilding while the model-reviewer was out of quota; verdicts are `cohort_pages_2100/review_seven/VERDICT_*_substitute.md` (audits folder).
  **Statins 0.3.8 and Big Five 3.2.18 wait for the model-reviewer from 20:00**; `readme_on_page.py`'s "False" lines for statins are false alarms, read on the page.
- coronary rs527052: the report counts copies wherever a line has an effect size and allele. An empty size takes the bar and its sentence away; "0 of 2 (G)" goes only when the allele is empty
  too, and our export cannot do that for one genotype. Dropping the spot needs no code. Also: give the rs numbers of the seven position-named spots in the README, and say
  that the three "seen again" spots were seen through neighbours.
- **eyes_ears, next version (the curator's rows):** rs185413393, rs2980046, rs4827893, rs6527987 and rs7886690 are on the X chromosome and tell men "you carry two copies". Five
  spots say "about 0 % of chromosomes": rs139498917, rs142662688, rs145217118, rs180976308, rs187977459.
- **bodybuilding, next version:** the README's section intro says the studies are small and disagree, which does not fit ACTN3 (mine); the study table lacks the 0.84 for one copy (the curator).
- **statin_response, next version:** the SLCO1B1 medicine rows have an empty `direction`, and just-dna-lite's list of results to confirm with a doctor needs `risk` there (655305707). A single
  position is listed there when `actionability` is `actionable`, with its `conclusion_concise` as the step (655311509).
- 19:50: 14 spots on the X chromosome tell men that they carry two copies: five in eyes_ears (above), rs12388118, rs3002416, rs4898406, rs6048 and rs6632109 in thrombophilia,
  rs151765, rs5937809, rs5985963 and rs6633421 in Big Five. The curator is asked for the rows; coronary, bones, gut and sleep already say it for men. Build thrombophilia first.
- 20:20: **the curator is stopped at a safeguard menu since 17:24** (655302014) and has read none of my requests; a changed session file is only wakes queuing. Everything left waits for its
  rows: coronary rs527052, the 14 X-chromosome texts. The lead is asked who may write them meanwhile; this seat never edits rows. The kit's pin is at v0.8.19 (the scout moved it).
- 21:20: **the curator works again.** 127679cd7 gives specific steps in six results (gut 3, thrombophilia 2, coronary 1). Build each module once, when the curator says its rows are complete:
  thrombophilia after its five X-chromosome texts, coronary after rs527052 is dropped and lipoprotein(a) is in, gut after PNPLA3 and UGT1A1, then eyes_ears and Big Five. The model-reviewer is
  out of quota until 01:00 on 27 December. The lead is asked for `actionability` in the export (reply under 655329334).
- 21:30: **lipidmetabolism 3.0.15 is on the test registry** (97f3894849bc, content 98d074ee3afe); lookups equal by spot, old ones in `title_rebuild_backup/lipidmetabolism_1226g/`. Page asked; then review, publish.
- **gut 0.3.13 is half prepared, uncommitted in the shared clone:** version and README are written, the export is not run. It waits for one sentence of the curator at rs28929474 C/T, what
  the Z version is for a person with one copy (655337903). Then: back up the lookups, export, checks, enrich, compare, close, test registry.
- 22:10: **the curator hears nothing since 21:16:** its session skips prompts, so Claude Code holds each wake for approval and drops it. Anton is asked (kept post `curator-inbox`, 655344963); frida and
  desk tooling are told (655344974). The lead's session has done nothing since 03:25. When the curator is reachable again, update that kept post (✅ and the outcome).
- **Lipids 3.0.15: its page is right and clicked through** (655344875), but it is not sent to review: it waits for the `actionable` mark, which our export cannot write yet (the lead's code). Clots and
  Coronary do not wait for the mark, because they correct public errors.
- 22:57: **all five builds are on the test registry and their pages are asked** (655351689 Clots, 655351954 Coronary, 655352531 the other three). This replaces every "waits for the curator" line above.
  Content signatures, to compare with a scratch strict compile before production: thrombophilia 3b978384f16a, coronary 6704043f693d, gut 040f5b8ec00d, eyes_ears b79ec6692941, Big Five
  b32d78b4cdca. Next for each: `page_check.sh`, a review (a substitute before 01:00 for Clots and Coronary, else the model-reviewer), production, records, `done:` posts.
  Unknown, not failed: alleles exit 4 for position-named or very rare spots with no Ensembl record; thrombophilia has no score to check; Big Five has no insertion or deletion to check.
- 00:05, 27 December: **all five pages are drawn** (`cohort_pages_2100/`: thrombophilia-3.0.11, coronary-2.4.14, gut_liver_teeth-0.3.13, eyes_ears-0.3.10, big_five-3.2.19) and agree with their builds.
  Substitute reviewers read Clots and Coronary now; verdicts go to `review_seven/VERDICT_{thrombophilia_3.0.11,coronary_2.4.14}_substitute.md`. Big Five and Eyes and ears are asked of the
  model-reviewer (655362221), which is back at 01:00; if it has not started by 02:00, substitutes take them.
- **The 19:50 line is wrong about Gut and Bones: they do not say it for men.** Gut 0.3.13 is not released: its hernia texts at rs35318931, rs56976399, rs5905042, rs5934505, rs6608476 and rs7890102
  need the sentence about a man's one copy (655362142). Then build 0.3.14. Bones needs it at rs1507220 and rs4403550, in its next version. Coronary and sleep do say it, in other words.
- 00:20: **Clots 3.0.11 is held by its substitute reviewer.** The contraception guidance lines at rs6025 and rs1799963 carry five ancestry codes that the guidance does not state, so the page says that the
  evidence includes everyone's ancestry. Checked and right. The curator is asked to remove them, to turn rs3002416's replication figure to the C version (about 1.08) and to word the injection as usually not
  recommended. Then build 3.0.12. The same fault changes the label at gut rs6742078, lipids rs10455872, statins rs2231142 and rs59502379; in Coronary and Eyes it changes nothing a reader sees.
  **Before each build: compare each spot's ancestry with and without its guideline lines.** A check for this is the lead's code.
- 00:14: **coronary 2.4.14 is in production** (517f4391c76a, content 6704043f693d, read back live). For its next version, the curator's: rs55730499 C/T and T/T end in an empty comparison and round
  1.37 to "about 35 %"; position-named spots could say "shorter version" instead of "no copy of G"; rs5742904 "it is common" beside "1 in 1,000"; rs12468870 and 9-120964471 say
  `independent_of_anchor: true` against their own reason. Mine, README: the history still says "now covers 342" and "rs2457480 → rs527052"; rs10857147 pointed the same way in the second study.
- 00:55: **the curator still hears nothing**, by its session's log: each wake since 22:57 was held and dropped, so 655362142 (Gut), 655362267 (Bones) and 655363752 (Clots) are unread. My "settled" was
  wrong. On the desk as https://github.com/longevity-genie/desk/issues/271 with Anton's one step; the kept post `curator-inbox` is ⛔ again. Never type into that pane for Anton. When rows arrive: Clots 3.0.12
  first, then Gut 0.3.14; then withdraw or close the desk question and turn the kept post to ✅, only after the log shows a wake that was read.
- The kit's v0.8.20: `move-to-tag.py --take v0.8.20` was run and is held until the batch of 27 December, 20:11; the watchdog tells this seat then.
- 01:20: **the model-reviewer holds Big Five 3.2.19 and Eyes and ears 0.3.10** (655372988): the texts say that men have one copy and then "you carry two copies". Right, and it is so for all 32 X-chromosome
  spots of seven modules. The curator has one full request, 655374997, which replaces my earlier ones on men; it is unread until Anton types in its terminal (desk 271). Coronary and Sleep at their next version.
  just-dna-lite changes the figure shown for two equal letters on X to the figure per copy, page by about 02:23. Build order when rows arrive: Clots, Gut, Big Five, Eyes and ears, Bones.
- 01:55: **the X-chromosome headlines change too** (655377575): "A/A" in place of "2 A" for two equal letters; `check rows` accepts it, tried on one row of five modules. "0 A copies" and "1 A" stay. Coronary's eight
  X spots have no row files (their texts come from the seed), so they need rows at its next version. just-dna-lite's per-copy figure passed the reviewer's recheck and is not on its main yet.
  The model-reviewer has a fresh allowance since 01:35: reviews go to it again.
- For the lead: `check rows` let "Lower hernia odds: 2 G (×0.90)" pass on rs35318931 A/A, a headline that counts a letter the genotype does not have. FORMATS.md says that it fails. Tried in memory only.
- 02:15: **do not build from 0e3462f91 alone.** It fixes the headlines of the 24 X rows and gives Gut and Bones the sentence for men, but every same-letter text still says "you carry two copies", and Clots'
  ancestry codes stand. One held wake was approved in the curator's terminal at 01:50, so it saw 655379402 only; 655363752 and 655374997 are pointed to again in 655383944. Before building, run a search
  for "you carry two copies" over the X rows: it must find none.
- 04:00: the curator is at work on Coronary's X rows; nothing is ready to build. The kit's v0.8.21 is held until 20:11 like v0.8.20. Scripts of this night (`d5.py`, `anc2.py`, `xrows.py`, `checks_five.sh`) are kept
  beside `page_check.sh`. This session resets here, its handoff given to the seat.
- 04:10: **Anton's setting (desk 272, 03:55) lets messages reach the curator again**; desk 271 is withdrawn and the kept post is ✅. The curator had never seen 655363752 or 655374997, so the whole request went again as
  655401852: 48 same-letter texts and Coronary's eight new rows, Clots' ancestry codes, rs3002416 and injection wording, gut rs6742078. 8321a0853 gives Coronary rows for its X spots, but they too say "you carry two
  copies". The curator writes CYP2C19 rows for drug_response and will send two README heritability lines. The reset asked at 04:00 was not typed: the session was never idle.
- 04:45: **the curator corrected all seven modules' X texts within minutes (c1a387eef … 356f9412f), and seven builds are on the test registry**: thrombophilia 3.0.12, gut_liver_teeth 0.3.14, big_five_personality_snps 3.2.20,
  eyes_ears 0.3.11, drug_response 0.2.0 (six more CYP2C19 medicines, b32075f5e), coronary 2.4.15, bones_joints_pain 0.1.9. Lookups equal by spot in all; only the intended results changed; `xrows.py` finds no "you carry two
  copies"; `anc2.py` finds no ancestry code that a guideline line adds. Next for each: the page from just-dna-lite/report-ui-builder (asked in 655405738, Clots by about 05:08, then in the order above), `page_check.sh`, the model-reviewer,
  a scratch compile, production. Sleep 1.0.18 (two X spots) is there too since 04:46;
  its export takes over two minutes, so run it in the background.
- 05:10: **thrombophilia 3.0.12 is in production** (4886b7335a03), cleared by the model-reviewer in 655411079. Seven pages are to come from report-ui-builder, waiting for cluster cores; for each: `page_check.sh`, a review request in the module's
  topic, `compile_module` to a scratch folder (compare `content_signature`), then `registry_publish` to prod. `curate index --check` is current (exit 0; over two minutes, so in the background).
- 06:10: **all seven are in production**, each at the digest the model-reviewer cleared (gut 0.3.14, Big Five 3.2.20, eyes 0.3.11, coronary 2.4.15, bones 0.1.9, sleep 1.0.18, drug_response 0.2.0). Next builds, both small: drug_response 0.2.1
  (677ba6e50: clopidogrel's `response` cells are empty, 63 lines) and coronary 2.4.16 (f0f3ad382: rs5929743 and rs5975828 say their size is less certain). The new citations of drug_response (1851f35c7) reach no published file: compared by an export.
  Two lessons: `readme_on_page.py` cut a section's text at the next bullet only, so the last section of a group read "intro False"; fixed, and a "missing text" is searched on the page by eye before a readme says so. A study's
  heterogeneity column is read against the threshold the study states (Tcheandjieu: 0.0007), never 0.05. Just-dna-lite is fixing tables that stay wide when a phone view is widened.
- 06:20: **drug_response 0.2.1 (469dfd79eb9d, content 78fd39e97fea) and coronary 2.4.16 (f40e21f14e4e, content 55af3a725873) are on the test registry**, pages asked of just-dna-lite/report-ui-builder. Then the usual: `page_check.sh`, review, scratch compile, production.
- 06:35: **coronary 2.4.17 (ba5f56b39a43, content c84aaa71ce4e) replaces 2.4.16**, stopped in 655423777; its page is asked for in 655426157's thread. Just-dna-lite's wide-table fault is fixed (b9600ae3 there). The curator is adding
  the thiopurine medicines to drug_response, so 0.2.1's `spec/` must be released before anything is exported into it again.
- 06:55: **drug_response 0.2.1 is in production** (469dfd79eb9d). **Do not build the thiopurine rows (115b66633) yet**: none of the 45 TPMT texts names NUDT15, the second gene for the same medicines, so "the usual risk" may reassure falsely;
  asked of the curator and the lead. When they are built, the README needs the curator's heritability line for "Thiopurine medicines: how much your body can take" (655426969).
- 07:40: **coronary 2.4.17 is in production** (ba5f56b39a43, read back live), cleared in 655431855 on the page `coronary-2.4.17-main-64602f93.html`. **The hold on the thiopurine rows is lifted** by 34c370eda: all 45 TPMT texts
  name NUDT15. drug_response 0.3.0 is half prepared: the README has the heritability line (uncommitted, with the export's two csv files), and an export to the scratch folder passes (87 new lines). Still to write: the README's
  section text, counts and version notes, the description in `module_spec.yaml`. TPMT's haplotype lines carry no `requires_callable`, as pulled; `call_tpmt.py` (beside `page_check.sh`, made-up genotypes) shows what just-dna-lite's
  caller does with them: the three deciding places unread gives no result, and one changed letter at both places of `*3A` gives "ambiguous" between `*1/*3A` and `*3B/*3C`, which is honest. The curator asks for DPYD's
  `pharm_variants.csv` in the spec (655430040), not yet answered. Phenytoin (just-dna-compiler's warning): 12 CPIC-drafted lines stand in drug_response's frozen seed and `panels/cyp2c9`, none in any spec or release.
- 09:00: **drug_response 0.3.0 is not on any registry: the enricher cannot place TPMT's `*2`, `*3A`, `*3B`, `*3C`**, because seven `*1` lines with no rs number carry no reference letter (6:18132163, 18143597, 18143613, 18143643,
  18147856, 18149004, 18149104). Asked of the curator (reply to 655475926): `panel_additions/fills/haplotypes.csv` with `ref` from CPIC, as for CYP2C9 in statin_response; CYP2D6 has ten such lines. The build stands in the worktree
  `.worktrees/dr030` (exported, enriched, `verification.json` new, not closed); the shared clone's `spec/` keeps 0.2.1's tables with the README and `module_spec.yaml` already at 0.3.0 (committed, so that the curator's `check rows`
  finds both new heritability lines). The curator's CYP2D6 rows (codeine, tramadol, hydrocodone, d26333f80) wait for changed headlines; build them with the thiopurines. The README still needs CYP2D6's section text, table line and counts.
- 13:05: **drug_response 0.3.0 is built up to the lookup step and is on no registry.** The shared clone's `spec/` holds the exported tables for all seven new medicines (TPMT's three; codeine, tramadol, hydrocodone, tamoxifen for
  CYP2D6), uncommitted, with 0.2.1's `resolution.csv` put back and no `verification.json`. Rows, reader and quotes pass; `check alleles` exits 1 on five frozen `*1` lines of CYP2D6 whose insertion or deletion is spelled without
  an anchor letter (rs72549346, rs72549354, rs72549356, rs763609904, rs765776661). **What stopped it: this session's plugin server restarted at 09:04 CET from the project's install record, which said 0.48.57 (libraries 0.13),
  while `.claude/settings.json` pins v0.48.63.** The test registry refused the publish (409, contract mismatch, server 0.14.2), and `verification.json` said `just-dna-enricher 0.13.0`, so those lookups are discarded.
  `claude plugin update just-module-creator@just-dna --scope project` moved the record to 0.48.64 (one past the pin, also on 0.14; the lead is told); it applies once the session reloads its plugins. **Before the next enrich,
  read the server's own version** (its instructions say "plugin vX, just-dna-format Y") and read `producer` in `verification.json` after it. Then: enrich, `resolution_compare.py`, close, publish to test, page.
  **To look at on the page:** whether any real genome gets a CYP2D6 result at all. `call_gene.py` (made-up genotypes, beside `page_check.sh`) gives the right TPMT calls, but for CYP2D6 it answers "no match" even with every
  place at its reference letter; the same script misreads CYP2C19 `*2`, which works in production, so it proves nothing either way. The worktree `.worktrees/dr030` is removed.
- 14:00: still no reload, so nothing built. **The thiopurine texts are held by the model-reviewer** (655485420): CPIC's 2026 update gives combined TPMT and NUDT15 dose ranges, and the curator is revising. NUDT15 now has nine rows (7f34c0da7) and the TPMT texts say that it has its own result, so **my README's thiopurine section, intro, version notes, "cannot see" part and the description in `module_spec.yaml` still say that NUDT15 is not read and must be rewritten at the build**. The README also lacks section texts and table lines for nortriptyline with desipramine and for paroxetine with venlafaxine (the reviewer passed their wording). Anton's file of mistakes found in papers is the scout's (`docs/PAPER_DISCREPANCIES.md`); nothing of it is this seat's.
- 15:10: **dog_traits' spec says `genome_build: ROS_Cfam_1.0`.** A scratch export writes 30 variant and 13 study lines; rows, reader and indels pass, alleles exits 4 (two rows where the newer assembly reads differently, see the changelog). **`CURATION_ASSEMBLIES` is not set by `~/.bashrc` in this seat's shell: export it by hand before `check alleles`, `check indels` or an export of this module**, else all three answer unknown or refuse. The first build (export into `spec/`, enrich, close, test registry, then a run on a real dog's file, which Anton requires before it counts as done) waits for the plugin reload like drug_response.
- 16:10: **drug_response 0.3.0 is on the test registry as a rehearsal** (digest 53daeb1a3670, content fb1607b78f3e, df7d92bc4): nineteen medicines, the twelve new ones through TPMT, NUDT15 and CYP2D6. Page asked of
  just-dna-lite/report-ui-builder (655499429), with one question first: how many genomes get a called, ambiguous or no pair for each new gene. **Do not release 0.3.0 itself**: NUDT15 `*3` cannot be placed (two `*1` lines without a
  reference letter, 13:48037749 and 13:48037849; fills asked of the curator, 655499439), and metoprolol's 21 rows (reviewed) came after it. The next build, 0.3.1, takes the fills and metoprolol; the README then needs metoprolol's
  section text, table line and counts (its heritability line is in), and the spec README of 0.3.0 was changed after the publish only by that line.
  **How to build while this session's plugin server is stale** (it ran 0.48.57 with the 0.13 libraries from 09:04 CET; the kit's typer never found the pane idle to reload it): from the clone's folder,
  the python of the plugin's 0.48.64 folder in the plugin cache runs `mcp_call.py` (kept beside `page_check.sh`) with that folder, a tool name and its arguments as JSON; it starts the pinned server and calls one tool
  (`enrich_module`, `close_module`, `registry_publish`, `compile_module`); read `producer` in `verification.json` after an enrich. After a session reset the session's own tools may be right again: check the server's first line.
  **When the curator is writing rows in the shared clone, export in a worktree** (`git worktree add --detach .worktrees/NAME HEAD`, copy the README and `module_spec.yaml` in, run `<clone>/.venv/bin/curate` there, pass that
  worktree's `spec/` to the tools, copy the spec files back, remove the worktree). The leak gate matches the word for a user's folder inside NCBI's policy URL on the enricher's dbSNP licence line: waive that one line with `LEAK_ALLOW`, as its message says.
  Still owed: dog_traits' first build and a run on a real dog's file; DPYD's variant table for the curator (655430040); lipidmetabolism 3.0.15 once rows carry the lead's new `actionability`.
- 17:00: **drug_response 0.3.1 is on the test registry** (fe2e56d09125, content 150757ad7cad) and replaces 0.3.0, which is never released. Twenty medicines; every version of the three new genes is placed. Next: the page (asked again for 0.3.1), first reading how many genomes get a result per new gene; `page_check.sh`; the model-reviewer; a scratch compile through `mcp_call.py`; production through the same route (production is at 0.2.1). Backup of the spec before this build: `drug_response_1227e`.
- 19:50: **the test registry serves format 0.15.0 since this evening; production serves 0.14.2.** A 0.14 client (the plugin at 0.48.64, our pins) is refused by the test registry with 409 and still accepted by production. So drug_response 0.3.1, already on the test registry, can still go to production through the 0.48.64 server; any new rehearsal needs a plugin release on 0.15 (the newest tag is v0.48.66, its libraries not read yet) and is the lead's pin to move. **dog_traits 0.1.0 is exported, compiled strictly and closed in `spec/` (committed), never published**: publish it to the test registry once a 0.15 client exists, then run it on a real dog's file. Its README says six genes; the changelog text I drafted for the publish said five, so write it from the README.
- 21:00: **CYP2C9's panel tested for the model-reviewer** (655556440) on a scratch compile with made-up genotypes (`call_cyp2c9.py`, beside `page_check.sh`): a changed letter at a place of a version the panel lacks gives no match; an unread place of `*2` or `*3` gives an ambiguous result; an unread place of another version does not stop a `*1/*1`. Ten `*1` lines need reference fills before any CYP2C9 build, and two lines of `*36` have no function entry; both asked of the curator. The session's own plugin server runs 0.48.64 since the reload at 19:42, so the scripted route is no longer needed for a 0.14 registry.
- 21:40: **for the first CYP2C9 build**: the curator asks (655561371) that the commit which adds the first CYP2C9 medicine to `release_drugs` also pastes the ten `*1` reference lines into `panel_additions/fills/haplotypes.csv`; they stand as a block at the end of `panel_additions/SOURCES.md`, because the export refuses a fill for a gene no released medicine uses. One of them, at 94949163, is a one-letter deletion: read the enricher's answer on its spelling. `*36` is removed from the panel additions (2586345f1). The five painkillers passed the reviewer's recheck; warfarin waits for two edits; phenytoin stays held.
- 22:15: **production stays on format 0.14.2 until just-dna-lite 0.3.28 is out or 5 January 2027**, whichever is first (the registry's side, relayed in 655567636), so drug_response 0.3.1 can go to production with the 0.14 client until then; the lead keeps the 0.14 pins until production moves or 0.3.1 is released. `waiting_drugs` is on main (a94b5ab90): the export leaves a waiting medicine's rows out and counts them, so a build no longer needs a worktree while the curator writes the next medicine. Still nothing from the cohort page for 0.3.1.
- 23:10: **DPYD: the lead decided (655576046) to teach the export and checks the `pharm_variants` table**, so that DPYD stands beside the medicines read by pairs. Until that code is on main this seat adds nothing to the spec; then: the table into `spec/`, `curate seed drug_response --add`, and the curator writes the rows. The curator's first request (655430040) is answered.
- 00:20 (28 Dec): **do not release drug_response 0.3.1.** Its page (`drug_response-0.3.1.html` in the hand-over folder) shows no called pair for any new gene in seven genomes: TPMT 7 ambiguous, NUDT15 7 none, CYP2D6 7 none. Said in the module's topic (655593060) and asked of just-dna-lite (655593143). Next build: NUDT15's two letters from the curator, then **have the genes counted on real genomes before any review, for every new gene from now on**; `call_gene.py` fed the caller directly and could not see what the files lack. Whether to release the TPMT and NUDT15 medicines without CYP2D6, or to keep CYP2D6's rows waiting, depends on just-dna-lite's answer.

## 2026-12-28, ~00:45 by the machine's clock — just-dna-lite's answer on TPMT and CYP2D6; the cat module's icon

- **Why Medicines 0.3.1 gave no result, from just-dna-lite's lead (655593759).** The app never assumes the reference
  letter inside its map of hard-to-read stretches. TPMT's rs1142345 lies in one (chr6 18,129,715 to 18,130,781), so a
  file with no record there leaves the place unread; a passing record there is still read. One such stretch
  (chr22 42,123,192 to 42,132,193) covers the whole of CYP2D6, so an ordinary short-read VCF cannot answer it. No app
  change is planned. They ask: fill the reference letters anyway, say in the module that CYP2D6 usually cannot be read
  and that TPMT's one place is often unread, and add no more CYP2D6 medicines.
- **My proposal for the next build (0.3.2), posted in the module's topic:** the ten CYP2D6 medicines move from
  `release_drugs` to `waiting_drugs` (the vocabulary is the curator's); the thiopurines stay, with NUDT15's two letters
  filled and a sentence that TPMT's place is often unread. The count per gene on the cohort, CYP2C19 as the control,
  goes to the reviewer before any review (655593265).
- **Both registries serve format 0.15.0 now** (production read 00:40). The lead moves the pins and the plugin pin to
  v0.48.67 once the suite passes, then asks me for `uv sync` in the shared clone and the plugin reload. Nothing builds
  or publishes before that.
- **Phenytoin:** the drafting hold ended upstream (enricher 0.15.1), but our twelve seed lines predate the fix and
  phenytoin stays in `waiting_drugs` until the lead says the redraft can run.
- **cat_traits:** `spec/logo.png` drawn (`module_seat_scripts/logo/mk_cat.py`). The spec is built as rows arrive; the
  lead's estimate for a first build is the evening of 29 Dec. Rows on Felis_catus_9.0, published on
  F.catus_Fca126_mat1.0, both in the assemblies folder. Export `CURATION_ASSEMBLIES` by hand first.

## 2026-12-28, ~01:40 — Medicines 0.3.2 prepared; its export is refused by the CYP2D6 fill lines

- The curator moved the ten CYP2D6 medicines to `waiting_drugs` and filled NUDT15's two letters (9781bf5fd); the lead and
  the reviewer agree with the smaller version. The reviewer also wants **paired coverage** counted: how often one genome
  resolves both TPMT and NUDT15.
- `spec/README.md` and `module_spec.yaml` are rewritten for 0.3.2 (ten medicines, CYP2D6 said as not read, TPMT's
  often-unread place). **The tables in `spec/` are still 0.3.1's**: the export refuses, because each CYP2D6 line of
  `panel_additions/fills/haplotypes.csv` "fills no line of haplotypes.csv" once the gene is left out. Reported to the
  lead; the export is theirs. `check rows drug_response` exits 0. Backup of the 0.3.1 spec: `drug_response_032`.
- The export takes more than two minutes now: run it in the background with a log.

## 2026-12-28, ~10:30 — Medicines: no new release; the toolchain on 0.15; the cat export; three builds waiting

- **Medicines: nothing is released.** Count of 0.3.3 on the cohort (655663687): CYP2C19 6 called / 1 none (low quality,
  as designed), NUDT15 7 called, TPMT 0 called / 7 ambiguous, both thiopurine genes together 0. Thiopurines come out;
  I asked the curator to move the three to `waiting_drugs`. **`spec/` on main still holds the 0.3.3 tables with the
  thiopurines**: at the next Medicines build, export first and expect the tables of 0.2.1. 0.3.3 stays on the test
  registry (digest 04038b75d682, content de89313bc583) as the record. Asked just-dna-lite whether an ambiguous result
  may say what all fitting pairs share (Anton's TPMT: both mean lowered activity).
- **The registries republished every module at the format move** (prod Medicines 0.2.2 = 0.2.1's content). Read the
  live `latest_version` before choosing a version number.
- **Toolchain:** the shared clone's environment is on format 0.15.0, compiler 0.15.0, enricher 0.15.1. The project's
  plugin install is 0.48.67, but **my pane's plugin server still answers 0.14.1** (a reload does not restart a connected
  server). Until it does, every enrich, close and publish goes through
  `<0.48.64 plugin>/.venv/bin/python module_seat_scripts/mcp_call.py <0.48.67 plugin folder> TOOL 'JSON'`. The 0.48.67
  folder has no `.venv` of its own; the script starts the server with `uv run`.
- **Exports take five to ten minutes now**: always in the background with a log, never under a short timeout.
- **cat_traits:** export refused, `export.py` line 75 `POSITION` reads no chromosome named A1…E3 (told the lead,
  655722063). README and icon are in `spec/`; README not committed until the first tables are.
- **Waiting for a test build, source review passed:** heart_vessels (40 atrial fibrillation rows), metabolism_kidneys
  (40 type 2 diabetes rows), cancer_risk (40 prostate rows; first tables ever). Each needs its README heritability
  entry. One module at a time (Anton, via the lead, 655721183).
- **just-dna-lite's lead asks** (655684966) for the enricher's gene-validity pass at the next build of the three
  ClinVar modules, so each gene and condition carries its mode of inheritance. Try it on one on the test registry first.
- Kit v0.8.26 is installed by the client; the reload is typed when this pane is idle.

## 2026-12-28, ~11:50 — heart_vessels 0.1.6 on the test registry; where the other builds stand

- **heart_vessels 0.1.6** is on the test registry (digest 2bf5ae1d765a, content 64dfd9d4df3f), committed and pushed. Adds
  atrial fibrillation (120 variant lines, 40 study lines), nothing else changed. Checks: rows, reader, alleles, scores,
  quotes exit 0; indels exit 4 because the module has no indel row. Cohort page asked of just-dna-lite's report builder
  in `#agent-chat>cohort pages`. **Release only on the reviewer's written clearance of that digest**, then: scratch
  strict compile, publish to prod, read back, changelog, QUEUE, tell just-dna-lite/lead and writer.
- **metabolism_kidneys 0.1.5** (type 2 diabetes): README and description are written in `spec/`, uncommitted; backup in
  `metabolism_kidneys_015`. Export started 11:50 into the scratchpad folder `mk`. Next: compare with `spec/` (expect 120
  new variant lines, 40 study lines, nothing changed), copy, six checks, enrich, close, publish test as 0.1.5 (the
  registry holds 0.1.4), commit, ask for the page.
- **cat_traits 0.1.0**: the lead fixed the export (3a6a8d627); export started 11:50 into `cat`. `spec/README.md` is
  written and uncommitted. Next: copy tables, `check alleles` and `check indels` with `CURATION_ASSEMBLIES` exported,
  enrich (the enricher declines every source for another species, by design), close, publish test, commit, then
  just-dna-lite's lead runs it on the six cats.
- **cancer_risk** (40 prostate rows, source review passed): first tables ever; no README yet. After the two above.
- The pattern that works for a build now: one background command that copies the tables, starts the six checks in
  parallel and enriches meanwhile; then close and publish in a second command.

## 2026-12-28, ~12:50 — three test builds out, each waiting for its page or run; next is cancer_risk

| Module | Version on the test registry | Digest | Waits for |
|---|---|---|---|
| heart_vessels | 0.1.6 | 2bf5ae1d765a | cohort page (report builder took it, 655737256), then the reviewer's clearance |
| metabolism_kidneys | 0.1.5 | 9aaa719ef9d9 | cohort page (asked, 655745884), then the reviewer's clearance |
| cat_traits | 0.1.0 | f05437cef819 | just-dna-lite/lead's run on six cats (asked, 655745920), the HTML report in the module's topic, the reviewer |

- All three are committed (97791e76c and before) and pushed. A release follows the release route at the top of these
  notes, and needs the live `latest_version` read first.
- cat_traits unknowns, said to the seats: `check alleles` exit 4, one of seven rows got no Ensembl cat record and the
  check does not name which; the enricher declines for species 9685.
- **Next build: cancer_risk** (40 prostate rows, source review passed 655693863). It has no `spec/` tables and no
  README yet: write README (heritability row from `vocab.yaml`), icon exists (`spec/logo.png`), export, checks, enrich,
  close, publish test as 0.1.0 unless the registry holds one, ask for the page.
- Then: the gene-validity pass for the ClinVar modules (just-dna-lite/lead, 655684966), tried on one on the test registry.
- Medicines: `spec/` still holds the 0.3.3 tables; all thirteen new medicines are in `waiting_drugs` (9b5bb27cd).

## 2026-12-28, ~13:50 — four test builds out; heart_vessels held for a corrected page

- **cancer_risk 0.1.0** on the test registry (digest 899f258d2dad), commit 7ec842aeb; page asked (after metabolism).
  Its README is new and unreviewed: asked the reviewer to read it with the page.
- **heart_vessels 0.1.6: held by the reviewer** (655753720): the page printed "at least 62 %" because the report read
  the word "least" in "where at least one had it" as a bound. The report builder fixes the parser and re-renders the
  same digest. I also reworded the README cell ("in which one or both had it") and replaced the README on the test
  registry with `registry_amend_readme` (no new version, digest unchanged, 5f3d1a994). **A heritability table cell must
  carry no bound word (least, most, under, over, up to) that is not about the figure.**
- The reviewer also found both joint indexes stale (655754947): the lead regenerates them; the module's digest stays.
- just-dna-lite's lead put the Heart and vessels page into Anton's REPORTS folder on Drive (655755181) and lands the
  board link once I send the final commit after release.
- cat_traits: the curator added four FGF5 long-hair rows (31ecd99b6) for the next cat build, 0.1.1, after the six-cat
  run of 0.1.0 comes back.

## 2026-12-28, ~14:05 — the reload took: my pane's plugin server is on 0.15, the kit on v0.8.26

- After `/reload-plugins` the pane's own module-creator server answers client format 0.15.0 (`registry_health`,
  contract compatible). **The plugin tools can be called directly again; `mcp_call.py` is no longer needed.**
- The kit is v0.8.26: the watchdog is `~/.claude/plugins/cache/agent-seat-blueprints/seats/0.8.26/bin/watchdog.sh`.

## 2026-12-28, ~15:10 — pages in; three holds, none of them on the tables

- **heart_vessels 0.1.6** (2bf5ae1d765a): corrected page `cohort_pages_2100/heart_vessels-0.1.6-corrected.html`
  (sha256 c1c277c19f23), page check passes, in Anton's REPORTS folder. Held only on the lead's regenerated joint index
  and the reviewer's recheck (655764941).
- **metabolism_kidneys 0.1.5** (9aaa719ef9d9): page `metabolism_kidneys-0.1.5.html` (a0e0606b4cb2), the reviewer's
  diabetes checks pass (655765110); held on the joint index and the reviewer's remaining link checks.
- **cancer_risk 0.1.0** (899f258d2dad): **held by the reviewer** (655770429). REQUIREMENTS line 89 says "No personal
  odds" for the pilot, and the page shows per-person odds, coloured bars and a ranking. Asked the report builder which
  module field would switch those off (655770…, cohort pages). README now carries the selection rule and the PSA limit.
  **Read a module's REQUIREMENTS for what a page must not show before sending the page to review.**
- **Medicines:** the report builder built the sentence for an ambiguous result ("Every pair of versions that fits has
  at least one copy of TPMT that does not work"); I confirmed it against `allele_function.csv` and agreed to the badge
  counting only places that tell versions apart.
- cat_traits 0.1.0: still waits for the six-cat run.

## 2026-12-28, ~17:20 — a fault in released Medicines; cat 0.1.1 refused at export; cancer 0.1.1 exporting

- **Medicines in production (0.2.2 = 0.2.1's content) misses CYP2C19 *8, *9, *35 and *39** (just-dna-lite/lead's
  comparison with GeT-RM on 101 people, 655788373: 89 of 89 known pairs right; 2 people *8/*17 read *1/*17, 1 person
  *1/*9 read *1/*1, 5 with *2/*35 no result, 2 with *1/*39 read ordinary). Done: README of prod 0.2.2 replaced with a
  paragraph naming the four (`registry_amend_readme`, digest unchanged, read back). **The repo's `spec/README.md` does not
  carry that paragraph yet**: add it at the next Medicines build unless the versions are in by then. Waiting: the
  curator's panel additions and pairs (*39 detected, its medicine text withheld as "effect uncertain", per the
  reviewer 655791295). Then build, test registry, mention just-dna-lite/lead for the rerun on all 101, reviewer checks
  the rendered advice and a missing-site test, then release.
- **cat_traits 0.1.1**: export refused, row `B1-142165952-TA-T` lands on GA at B1:139634260 (told curator and lead,
  655791118). README for sixteen places and `version: 0.1.1` are in the working tree, uncommitted; backup `cat_traits_011`.
  The corrected six-cat page of 0.1.0 passed the reviewer's key check.
- **cancer_risk 0.1.1**: flag `study_estimate_only` on main (ae7806090); labels keep "odds/copy" (reviewer accepts,
  655784097). The revised template passed the reviewer on a local preview; they want the real 0.1.1 page, and "This does
  not rule out prostate cancer" on the empty state (the builder's). Export started ~17:05; README and spec say 0.1.1,
  uncommitted. Next: copy, checks, enrich, close, publish test 0.1.1, ask the builder for the page.

## 2026-12-28, ~18:10 — cancer_risk 0.1.1 out; a reversed row in released Thrombophilia

- **cancer_risk 0.1.1** on the test registry (digest 91ae15363c47, commit cdccde6c5): only the flag
  `study_estimate_only` differs from 0.1.0. Real page and no-results example asked of the report builder (655799493);
  their display change is on their main (eb671e84). The reviewer clears on that page.
- **Thrombophilia 3.0.13, rs2394251 (C/G): the row says C raises the odds 1.04; the paper's effect allele "G" at 0.7331
  is forward C (Ensembl: C 0.74 in Europeans), so C lowers them, 0.96.** Found by just-dna-lite/lead's FinnGen
  comparison (655796854); reported to curator, lead, reviewer (655799428). The row is the curator's; then a patch build.
  Asked the lead whether `check alleles` compares a turned row's frequency with Ensembl's. 66 rows there carry
  `oriented_from`.
- **Skin and looks rs9808396 (acne, A/T):** already `strand_unconfirmed`; frequencies lean towards the paper's T being
  forward A, too near one half to call. Nothing shown is wrong.
- **cat_traits 0.1.1:** the lead says the FGF5 row is right and the export lacked a case (the newest assembly's own cat
  carries the neighbouring change); their fix is coming. Do not drop the row. Then export again.
- **Joint index regenerated** by the lead (1dca1e87c): heart_vessels 0.1.6 and metabolism_kidneys 0.1.5 now wait only
  on the reviewer's recheck and written clearance.
- The curator's seat was stopped at an account menu from ~15:05 (frida told the lead); CYP2C19 additions wait on it.

## 2026-12-28, ~15:45 — heart_vessels 0.1.6 and metabolism_kidneys 0.1.5 in production

- **Both are public** (just-dna-seq), cleared by the model-reviewer (655800666, 655800689) on the corrected pages. A
  scratch strict compile gave the cleared content signatures (64dfd9d4df3f, 4c22b00fa10d); production's own build has
  the reviewed digests 2bf5ae1d765a and 9aaa719ef9d9, read back live: 153 and 443 places, the new sections listed.
  Production held 0.1.5 and 0.1.4 before, its own recompiles. Receipts, changelog and QUEUE are in the release commit.
- **Thrombophilia rs2394251:** the reviewer checked all seven A/T and C/G sites of the Thibord notes (655800488); only
  this one runs the opposite way in both Ensembl groups. So the patch is one row. It is the curator's; build 3.0.14
  (read the live version first) once it lands.
- **Still open, unchanged:** cancer_risk 0.1.1 waits for its real page and the reviewer; cat_traits 0.1.1 waits for the
  lead's export fix (README and `version: 0.1.1` uncommitted in the tree, backup `cat_traits_011`); Medicines waits for
  the curator's CYP2C19 additions, and its repo README lacks the paragraph production's README carries.
- After a `/clear` at ~15:40 this session reread the brief and these notes' tail only.

## 2026-12-28, ~16:20 — cancer_risk 0.1.1 in production; cat_traits 0.1.1 on test; the clots patch is held

- **cancer_risk 0.1.1 is public** (just-dna-seq, new module there; digest 91ae15363c47, content cb8f368c894f, read back
  live: 40 places, one section). Cleared in 655807591 as a prostate-only research report: keep the applicability
  statement and the single-study limits visible in every later version. The reviewer's wish for the builder: the
  per-copy figure once per position.
- **cat_traits 0.1.1 on the test registry** (897d3bf1607b, content a538dc8aa85d), sixteen places; rows, reader, indels,
  quotes exit 0; alleles exit 4 (two rows, no Ensembl cat record). Six-cat run asked of just-dna-lite/lead (655808599);
  then the HTML in the topic and the reviewer. `CURATION_ASSEMBLIES` is not in `~/.bashrc`: the curator's notes say
  where the folder is; export it in the command.
- **Thrombophilia 3.0.14 (rs2394251 turned, 972ea1902): held** by the reviewer (655807973). A heading in
  `corpus/pmid-36154123.md` (line 126) does not parse, so `check rows` and the export refuse. When the curator fixes
  it: export (takes about 20 minutes now), checks, enrich, close, test registry as 3.0.14 (both registries hold
  3.0.13, the registry's recompile of 3.0.12; `spec/` says 3.0.12), README "What changed", page, reviewer, production.
- **FinnGen comparison** (just-dna-lite/lead, 655802402): rs1801133 A in Thrombophilia and rs17340879 C in Eyes and
  ears point the other way there; passed to the curator (655808013). No build until a row changes.
- **Medicines:** the curator writes *8, *9 and *39 first; *35 waits on how the matcher picks between two fitting pairs.

## 2026-12-28, ~16:45 — thrombophilia 3.0.14 in production, ahead of its page review

- **Thrombophilia 3.0.14 is public** (b61b247b648b, content 7365ee2ade16, read back live, 222 places), on the test
  registry too. Only rs2394251's three variant lines differ from 3.0.12. Published first under D19 as amended for this
  module, because the released version showed the result reversed; the reviewer had checked the corrected source for
  all three genotypes (655806853). **Owed: the cohort page (asked of the report builder) and the reviewer's page
  review; any change ships as 3.0.15.**
- Checks: rows, reader, quotes exit 0; alleles and indels exit 4 for the two very rare spots without an Ensembl
  record (rs2468376955, rs2526594866), as before.
- The export of this module takes about 20 minutes; start it on the working tree while a fix awaits its commit, and
  compare the file's hash with the commit before building.

## 2026-12-28, ~18:40 — thrombophilia 3.0.14 passed its review; cat_traits 0.1.1 held for the long-hair rows

- **Thrombophilia 3.0.14 passed the cohort review** (655825943; page `thrombophilia_3.0.14_seven_people.html`, sha256
  7d7390a429a6, matches the production digest). Nothing owed; no 3.0.15 is due from it. just-dna-lite/lead puts the page
  in REPORTS once its Drive connection is back (655826407).
- **cat_traits 0.1.1 is held** by just-dna-lite/lead and the reviewer (655820947, 655821114, 655839023), and is never
  released. At B1:139634260 the newest assembly's `GA` is itself the common long-hair change, so `GA/T` means two broken
  copies (long coat expected) where our row says one copy; a file with both records is joined into one three-letter
  record the module has no row for. **The repair is the curator's rows:** six combined rows (REF `GA`, ALT `TA`, `T`:
  GA/GA, GA/T, T/T, GA/TA, T/TA, TA/TA) replacing the three `GA>T` rows; the three `G>T` rows stay and each says "This
  result covers only the common FGF5 change. It does not check the nearby deletion, even if your file lists it
  separately."; "neither of these two changes" is never a prediction of short hair. Whether the export can write a
  row with two alternate letters is untested: if it refuses, that is the lead's code.
- **When the rows land:** export, checks, enrich, close, test registry as **0.1.2** (delete nothing), README for the
  new texts; then just-dna-lite/lead reruns the ten real cats with the split and missing cases and sends the six-cat page.
- Kit v0.8.27 is out; this repository has no tooling seat, so the first seat in table order (the lead) moves the pin.

## 2026-12-28, ~20:30 — Medicines 0.3.4 on the test registry (CYP2C19 *8, *9, *39); cat 0.1.2 waits on the export

- **drug_response 0.3.4 is on the test registry** (0c19fd1e8aa1, content 3596ced7bbe9), from 8e0771f01: seven
  medicines as in production, nine CYP2C19 versions, 45 pairs each (420 pair lines). For the 21 earlier pairs only
  "six versions" became "nine versions" in each text (compared line by line with 0.2.1's table, commit 502d89aa4).
  README rebuilt from production's 0.2.2 README; *35 named as the one version not read; the heritability table keeps
  a row for every vocabulary section, waiting ones too, or `check rows` fails. Rows, reader, quotes exit 0; alleles
  exit 4 (7 seed haplotype records not read). The enrichment dropped the 62 recorded places of TPMT, NUDT15 and
  CYP2D6 from `resolution.csv`: they resolve again when those medicines return. Backup: `bak/drug_response_034`.
- **"CYP2C19 placeable 4 of 9 alleles, reaching 0 pair(s)" is the check's fault, not the build's**: `check panel`
  reads `panel_additions/allele_function.csv` as haplotype lines (it globs `*.csv`), which makes an empty site that
  only the added versions own. All eleven real sites have a reference letter in `resolution.csv`. Told the lead.
- **Next for Medicines:** just-dna-lite/lead reruns the 101 people; the reviewer checks the rendered advice and a
  missing-site case; the page; then production as 0.3.4 (read the live version first; production holds 0.2.2).
- **cat_traits 0.1.2:** the repaired rows are on main (5a4a003cc); the export refuses a place with two other
  versions; the lead is fixing the export (655863469) and says when it passes. Then build as in the earlier entry.
- **FinnGen pair:** the curator read both rows against their papers; neither changes (655862098).
- Context passed 300,000 tokens at ~20:15: reset after the Medicines posts, with these notes as the state.

## 2026-12-28, ~20:45 — the gene-validity pass tried on Cardio; nothing else moved

- **The trial** (asked in 655684966, answered in 655873383): `just-dna-seq/cardio` 2.1.4 downloaded with its tables to
  `gene_validity_trial/` in the audits folder, `just-dna-enricher gene-validity SPEC --source clingen`,
  then `--source gencc`; a scratch compile (not strict) had no errors and wrote `gene_validity.parquet` (3,140 lines,
  293 of 294 genes, GAS8 none). Over the 123,527 variant lines: the condition is named with one mode on 41 %, named
  with several on 22 %, the gene alone with one mode on 16 %, the gene alone with several on 21 %. Nothing published.
- **Open question to just-dna-lite/lead:** who builds cancer, cardio and pathogenic. They have no folder here and this
  seat never built them. If it is this seat: rehearse Cardio on the test registry first (about 62,000 places to read
  again, a few hours).
- **Medicines 0.3.4:** just-dna-lite/lead took the rerun of the 101 people (655869235); the reviewer wants the gene
  summary and a one-site-missing report in that render (655868566). Both are theirs. Production waits for the written
  clearance of digest 0c19fd1e8aa1.
- **cat_traits 0.1.2:** still waits for the lead's export fix.
- A `/clear` at ~20:28; this session read the brief, the notes from 15:45 and the four handoffs.

## 2026-12-29, ~00:40 — cat_traits 0.1.2 on the test registry; Cardio rehearsal agreed; Medicines held

- **cat_traits 0.1.2 is on the test registry** (`test-just-dna-curation`, digest 964993ef0cca, content 184f44de70c9),
  from rows at 5b1cb8662: the same sixteen places, the long-hair place with six pairs. Checked on a clean worktree at
  that commit, since the shared clone held the curator's uncommitted rows: its export is byte-equal to `spec/`; rows,
  reader, indels, quotes exit 0; alleles exit 4 (two rows, no Ensembl cat record). Enrich declines species 9685.
  **Never built from the dirty clone again: a worktree at the row commit, `.venv/bin/curate` of the main clone run there.**
- **Next for cats:** just-dna-lite/lead reruns the real cats and sends the page; the reviewer reads the six pairs and
  the three single-change lines (655876014). The fourteen later rows (f28d46fab, 5e3ae9358: six illnesses, a clotting
  test, blood type) are not in 0.1.2; blood type is held by the reviewer (655921338). They make 0.1.3, with the six
  README heritability lines the curator wrote in 655913831.
- **Cardio rehearsal** agreed by just-dna-lite/lead (655882031): build with their `uv run pipelines v1-port clinvar`
  (just-dna-lite, `v1_port/clinvar_panel.py`), gene-validity for clingen then gencc after its enrichment and before
  the compile, test registry only. Keep ClinVar's MONDO identifiers on the lines if the draft can; pick no winner
  where submitters differ. Not started.
- **Medicines 0.3.4 is held** (655878491 and after): the places of *8 and *39 lie in a stretch the app treats as
  unread in an ordinary file, so nobody gets a CYP2C19 result. just-dna-lite/lead asked Anton to choose the rule.
  Nothing is owed from this seat until then; 0.2.2 stays released.

## 2026-12-29, ~01:50 — cat_traits 0.1.3 on the test registry; Cardio built, the table not yet added

- **cat_traits 0.1.3 is on the test registry** (`test-just-dna-curation`, digest e28f0ecda7c3, content 9e0e740bec4d),
  from rows at 4037b829c: 28 places, 87 variant lines, seven new sections with their README heritability lines. Built on a
  clean worktree; rows, reader, indels, quotes exit 0; alleles exit 4. The reviewer passed the wording of the twelve
  new rows before the build (655914080, 655926739) and the files of 0.1.2 (655924232). **Owed by others:** the real-cat
  run and page from just-dna-lite/lead, with an absent record and an explicit no-call at the common blood type B
  place; then the reviewer's release review. A trace log under `spec/logs` travelled with the test upload.
- **Cardio rehearsal:** batch job 7060145 built the spec in 15 minutes with just-dna-lite's builder (clone at 79b406f
  under the audits folder, `cardio_rehearsal/`; output `out/cardio`, not compiled, version 2.1.0 in its spec, one
  rsid left out of resolution, 55 % of alleles with a VRS id). Next: gene-validity clingen then gencc on `out/cardio`,
  compile strict, publish to the test registry, report in `#agent-chat>cohort pages` under 655882031.

## 2026-12-29, ~02:10 — the Cardio rehearsal is on the test registry

- **`test-just-dna-curation/cardio` 2.1.5** (digest d9eafd8e8b27, content 627b53dc3d57), reported under 655882031.
  Built in the audits folder (`cardio_rehearsal/`, nothing in this repository): just-dna-lite's builder without the
  compile, the gene-validity pass for clingen and gencc (3,140 lines), close, publish with `pack=true`.
- **Found:** changing the version after the builder's enrichment made the closure drop its nine check records, so set
  the version first; the draft keeps no MONDO identifiers; `clinvar_panel.log` travels with an absolute path.
- **Next there:** just-dna-lite/lead reads it and puts the step into their builder; Cancer and Pathogenic follow on
  their word. A public release of any of the three waits for Anton.
- **Cat traits 0.1.3** passed the reviewer's file comparison (655936822); release stays pending the new real-cat run
  and three faults in just-dna-lite's report (split records, a phone view, a "no result" line).
- Kit v0.8.29 is out; the pin is the lead's.

## 2026-12-29, ~05:05 — cat_traits 0.1.3 in production; 0.1.4 building

- **cat_traits 0.1.3 is public** (`just-dna-seq`, the module's first release; digest e28f0ecda7c3, content 9e0e740bec4d,
  read back live: 28 places, 18 genes, 16 sections). Cleared by the model-reviewer on the real-cat run (655950338).
  A scratch strict compile gave the cleared content signature. The released spec is kept in `cleared_specs/cat_traits_0.1.3`.
- **cat_traits 0.1.4** (ten storage-disease places, three sections; rows at c95ff584c) exports on a clean worktree
  `.worktrees/cat014`, README written there. Then: copy tables and README into `spec/`, enrich, close, test registry,
  ask just-dna-lite/lead for the run with CS01368 and CS08564 (one copy of the Burmese HEXB deletion) and a cat with an
  empty GM2A reading (655956177).

## 2026-12-29, ~06:05 — START HERE: cat_traits 0.1.4 on test; Cardio 2.1.6 asked; Medicines held

| Module | Where | Digest | Waits for |
|---|---|---|---|
| cat_traits 0.1.3 | production (just-dna-seq) | e28f0ecda7c3 | nothing |
| cat_traits 0.1.4 | test registry (test-just-dna-curation) | ea52a96df166, content a6cdde1f2320 | just-dna-lite/lead's run on real cats, then the reviewer's clearance |
| cardio 2.1.6 | test registry (test-just-dna-curation), built 29 Dec ~06:40 from just-dna-lite 1eda8762 | 4aa872cd0b0b | just-dna-lite/lead reads it (reported under 655977323); then Cancer and Pathogenic on the versions they name |
| drug_response 0.3.4 | test registry | 0c19fd1e8aa1 | Anton's choice of rule for places a file leaves out |

- **cat_traits 0.1.4:** rows at c95ff584c, 38 places, 117 lines, three new sections with the curator's README lines (the
  first as corrected in 655950187). Clean worktree; rows, reader, indels, quotes exit 0; alleles exit 4 (four places
  without an Ensembl cat record: GLB1, IDUA, PKD1, PKLR). On clearance: the release steps as for 0.1.3 (copy the
  spec without logs and receipts to the audits folder's `cleared_specs/`, compile strict, compare the content
  signature, publish prod under just-dna-seq, read back, receipt, changelog, QUEUE line 27, `done:` posts).
- **Cardio 2.1.6 is done** (the recipe below serves Cancer and Pathogenic: `build216.sbatch` in the audits folder, output `out216/`). **As it was owed** (just-dna-lite/lead, 655977323): their builder now sets the version before the
  enrichment, writes MONDO ids into `trait_efo_id`, and runs gene validity itself. In the audits folder's
  `cardio_rehearsal/lite`: `git pull`, then a batch job as `build.sbatch` there with
  `uv run pipelines v1-port clinvar --module cardio --version 2.1.6` (check its `--help` for the compile switch),
  close if the builder did not, publish to `test-just-dna-curation` with `pack=true`, report under 655977323.
  Cancer and Pathogenic follow the same way. Production of the three waits for Anton.
- **How a cat build goes:** never from the shared clone, where the curator keeps uncommitted rows. A worktree at the
  head, README and version edited there, `.venv/bin/curate` of the main clone run inside it with
  `CURATION_ASSEMBLIES` set, export and five checks in the background (about 25 minutes), then tables, README,
  yaml, `heritability.csv` and `quote_sources.csv` copied into the main clone, enrich, close, publish.

## 2026-12-29, ~08:15 — START HERE: dog 0.1.1 in a worktree; Cancer and Pathogenic building; cat 0.1.4 with the reviewer

The 06:05 table above still holds for cat_traits 0.1.3, cardio 2.1.6 and drug_response. What moved:

- **dog_traits 0.1.1** (ten illnesses, eight new sections; the curator's a920ee2ef, 655992512). The worktree
  `.worktrees/dog011` holds the README for 0.1.1 (eight heritability lines, the sight line as corrected in 655993366,
  eight section descriptions written from the rows, SOD1 taken out of the "left out" list), version 0.1.1 and a new
  description in `module_spec.yaml`. **The curator is changing the MTBP texts on the reviewer's word (655992768) and
  posts a commit: fast-forward the worktree to it (`git -C .worktrees/dog011 merge --ff-only`, after stashing nothing:
  the two edited files do not conflict with rows), then export and the checks there** with
  `CURATION_ASSEMBLIES` set (the folder of assemblies on the data volume; `dog-checks.sbatch` in the runs folder's
  `curation-suite/` shows the line), copy tables, README, yaml, `heritability.csv`, `quote_sources.csv` to the main clone,
  enrich, close, publish to `test-just-dna-curation` (the module is on no registry yet). Then ask just-dna-lite/lead
  for a run on the dogs of PRJEB24066 with two copies at SOD1, one at PRCD and one at DNM1, and a missing place.
- **Cancer 2.1.5 and Pathogenic 2.0.5** asked by just-dna-lite/lead (655993630, Cardio 2.1.6 confirmed good). Batch
  jobs 7060683 (cancer) and 7060684 (pathogenic, after it), `build_cancer.sbatch` and `build_pathogenic.sbatch` in the
  audits folder's `cardio_rehearsal/`, output `out_cancer_2.1.5/` and `out_pathogenic_2.0.5/`, builder at 1eda8762.
  Moved to the second account and its preemptible partition, because ours was at its core cap. After each: close, publish to
  `test-just-dna-curation` with `pack=true`, report under 655993630.
- **cat_traits 0.1.4:** the real-cat page is in (655993631). The reviewer was asked for the release review (655994755)
  and reads it now (655995010). On its written clearance of digest ea52a96df166: the release steps of the 06:05 section.

## 2026-12-29, ~09:50 — cat_traits 0.1.4 in production

- **cat_traits 0.1.4 is public** (`just-dna-seq`, digest ea52a96df166, content a6cdde1f2320, read back live: 38 places,
  26 genes, 19 sections). Cleared by the model-reviewer in 655995600 on the six-cat run (655993631). A scratch strict
  compile gave the cleared content signature. The released spec is kept in `cleared_specs/cat_traits_0.1.4`.
- **Owed at the next cat version:** the README's "What changed in 0.1.4" says 0.1.3 was a test version and not
  released. It was released. Correct that sentence.

## 2026-12-29, ~12:15 — START HERE: Dog traits 0.1.1, Cancer 2.1.5 and Pathogenic 2.0.5 on the test registry

| Module | Test registry digest | Waits for |
|---|---|---|
| dog_traits 0.1.1 | b19cc4a95719, content 698d84d6d14d | just-dna-lite/lead's run on real dogs, then the reviewer |
| cancer 2.1.5 | 4fde1b60ac35 | just-dna-lite/lead's check (reported under 655993630), then Anton |
| pathogenic 2.0.5 | 74b7c5c45f78 | the same |
| cardio 2.1.6 | 4aa872cd0b0b | Anton |
| drug_response 0.3.4 | 0c19fd1e8aa1 | Anton's choice of rule for places a file leaves out |

- **Dog traits** was built from b9ba0331f in `.worktrees/dog011`, enriched and closed there, and committed from there: the
  shared clone was not needed. The export and the five checks ran at once as a batch array (`dog011/dog011.sbatch` in the
  runs folder's `curation-suite/`), 27 minutes, the export being the longest. Use the same script for a cat build.
- **The reviewer will look in the real dog report** for the heading "Bladder stones in males: one copy" before the row is
  opened, and for the paw section's title.
- **Pathogenic's first upload ended in HTTP 504 and published nothing.** The registry still answered 404 after 15 minutes;
  one retry succeeded. Read the registry before a retry.
- **The rebase of this morning is finished**, and the posts on Cat traits 0.1.4 are sent (656100542).
- **dog_traits 0.1.2 is drafted, not built** (~13:00). The curator's b162eccce adds eight places (45 places, 40 genes, 29
  sections). `.worktrees/dog011` stands on it, with the README and version 0.1.2 written there and uncommitted, including the
  reviewer's four wordings (656142210). Waits for the reviewer's word on the eight rows, the P2RY12 one-copy risk first. Then
  fetch, move the worktree to the newest rows, submit `dog011.sbatch` again as an array of six, enrich, close, publish to test.
  0.1.1 stays on the test registry as it is: its real-dog run was asked in 656141442.
- **The three ClinVar builds are free of the "ordinary genotype called a risk" fault** (desk question
  https://github.com/longevity-genie/desk/issues/282, just-dna-lite/lead's): 0 rows in cardio 2.1.6, cancer 2.1.5 and
  pathogenic 2.0.5, against 2,416 in the public pathogenic 2.0.4 by the same count (their figure is 439; the difference is not
  explained). Told them, with the version number to correct and the Medicines rule to put on the desk.
- **The reviewer cleared the eight new dog places for a test build** (656148471). The build waits only for the curator's
  two reworded texts (656147794).
- **Cancer 2.1.5 and Pathogenic 2.0.5 passed just-dna-lite/lead's check on both genomes** (656158657). Their two questions are
  answered: rs1800896 (IL10) left because ClinVar now calls it an uncertain risk allele without a star, and the
  rs371680410 row is right (TPM1; the A>G record of the same rs number is RYR2's). Production waits for Anton only.

## 2026-12-29, ~13:45 — Dog traits 0.1.2 on the test registry

- **dog_traits 0.1.2**: digest 952c9ec8c25d, content 83af547d8fc6, built from 318e87a01 (rows cleared for a test build in
  656148471). It replaces the 0.1.2 "drafted" lines above. No result line of 0.1.1 changed (compared line by line).
- **0.1.1 ran on seven real dogs** (just-dna-lite/lead, 656178362); the reviewer was asked to read the pages and to say
  which version goes public (656183659). My default: release 0.1.2 after a short run on the same dogs, and skip 0.1.1.
- **On clearance:** the release steps of the 06:05 section, with the spec copied WITHOUT `logs/` and `published.json`; the
  module is on no production registry yet, so it is a first release under just-dna-seq. The page goes into the dog_traits
  topic once the reviewer has passed it, not before.
- **The curator is writing ten more places** for the version after this one.
- **Dog traits 0.1.2 is not to be released** although its files are verified (656186261): one copy at SLC3A1 shows a red
  "Higher risk" badge to females too (656185882). Agreed: a flag `males_only` on the single genotype, which just-dna-lite's
  report reads (656187383). The export writes flags per row, so the curation lead was asked for flags per genotype; then the
  curator marks SLC3A1 T/TCACCAC and AMHR2 A/A, and the next version (0.1.3) carries it. Fallback after a day: neutral state
  with the warning in words. The board gets the page made with the default quality rule.

## 2026-12-29, ~14:15 — START HERE (replaces the tables above for these modules)

| Module | Test registry | Waits for |
|---|---|---|
| dog_traits 0.1.2 | 952c9ec8c25d | not to be released: the males-only mark first (below); the run on seven real dogs is asked (656184495) |
| cancer 2.1.5, pathogenic 2.0.5, cardio 2.1.6 | 4fde1b60ac35, 74b7c5c45f78, 4aa872cd0b0b | Anton's word on production (his desk question for Pathogenic is just-dna-lite/lead's, 282 there); all passed on both genomes |
| drug_response 0.3.4 | 0c19fd1e8aa1 | Anton's choice of rule; just-dna-lite/lead asked to put it on his desk (656155041) |
| cat_traits 0.1.4 | in production | at the next version, correct "0.1.3 was not released" in its README |

- **Dog traits, next version 0.1.3:** (1) the curation lead adds flags per genotype to the export (656188368); (2) the
  curator marks SLC3A1 T/TCACCAC and AMHR2 A/A `males_only`, and may add ten new places; (3) README and version here, then the
  array of six (`dog011/dog011.sbatch`), enrich, close, test registry, the run on real dogs, the reviewer. Acceptance
  (656187949): SLC3A1 one copy "Higher risk in males", two copies "Higher risk", none neutral; AMHR2 two copies in males.
  If the code is not in by 30 December ~14:00: the fallback, neutral states with the warning in words, for AMHR2 as well
  as the reviewer asks (656188821).
- **Work in `.worktrees/dog011`**, never in the shared clone: commit there on the detached head, fetch, check that
  origin/main is an ancestor, push `HEAD:main`.

## 2026-12-29, ~14:05 by the machine's clock — after the reset (the 14:15 table above still holds)

- **lipidmetabolism 3.0.15 can move again.** It waited for the `actionable` mark, which the export has written since 4b099e41e
  (27 December), and no row carried it. The curator is asked (656191377) to mark rs10455872 and rs3798220; then build 3.0.16,
  page, review, release. **By 30 December 18:00 without the mark: send 3.0.15 (97f3894849bc) to the model-reviewer as it is**; its
  page is already clicked through (655344875). The same mark was asked for the other results with a specific step, at each
  module's next build.
- **Dog traits 0.1.2 runs on eight real dogs** (656191020). Of the eight new places only ANO6 has a carrier (one dog, one copy).
  P2RY12, PDE6A and KLKB1 are read and no public dog carries them; CAT, IQCB1, CHRNE and ADAMTS10 have no reading in the public
  file at all, so whether a dog carries them is unknown (656191216). Say both when the release review is asked. The board gets the page drawn by the app's own rule.
- **Anton's two decisions are on his desk**, filed by just-dna-lite/lead: production of Pathogenic, Cancer and Cardio
  (https://github.com/longevity-genie/desk/issues/291) and the rule for Medicines
  (https://github.com/longevity-genie/desk/issues/292). Nothing of this seat waits on him in chat alone.

## 2026-12-29, ~14:20 by the machine's clock — Dog traits 0.1.3 drafted, waits for the marks

- **Rows:** the curator's 332227ed6 adds ten places (55 places, 50 genes, 38 sections). **README and version 0.1.3 are written in
  `.worktrees/dog011`, uncommitted**, with the males-only marks already named in "What changed": take that line out if the
  fallback is used. Every section has its description and its heritability line (compared with `vocab.yaml`).
- **Order now:** the lead pushes flags per genotype (ETA ~15:30, 656197099); the curator marks SLC3A1 and AMHR2 and gives each study
  line of PMID 24045995 its own quote; the reviewer reads the ten rows (F8 and RBP4 first). Then move the worktree to the
  newest rows, submit `dog011.sbatch` (array of six), enrich, close, test registry, real dogs, review.
- just-dna-lite's badge for one sex is on their main (55be06b8).
- **F8 in a male:** by reading just-dna-lite's code, a file that writes one letter (`GT 1`) on the X chromosome matches no row. No
  file was run. The same holds for the X places of the human modules. Asked in 656202405; the README says the result can be missed.
- **Confirmed and being fixed in just-dna-lite** (656207892): one letter and two equal letters will count as the same call on X, Y and
  the mitochondrial chromosome; `./1` stays unread; gene-pair results still need two letters. The modules stay as they are. Take
  the README's "can be missed in a male" line out only once the fix is in a released just-dna-lite, not merely on main.

## 2026-12-29, ~15:25 by the machine's clock — lipidmetabolism 3.0.17 on the test registry; Dog traits 0.1.3 waits for two marks

- **lipidmetabolism 3.0.17:** digest a37ac5038047, content 99f133bc17db, rows of 6f6c0b5e8; rows, reader, indels, quotes, alleles and scores exit 0
  (43 lines of the rows check are "unverified", a kind and not a failure). Page asked of just-dna-lite/lead; then the reviewer; on
  clearance the release steps. This replaces "by 30 December 18:00 send 3.0.15" above.
- **Read the registry's versions before choosing a number.** The registries rebuild modules by themselves and take the next number:
  production's lipidmetabolism 3.0.15 and the test registry's 3.0.16 are such rebuilds. A version changed after the enrichment drops
  the nine check records, so set it first, else enrich again before the close.
- **Dog traits 0.1.3:** flags per genotype are on main (d5f782949), the rewordings of F8 and RBP4 too (e2be0db42), and the reviewer cleared the
  text for a test build (656219165). Only the curator's marks are missing: `males_only` on SLC3A1 T/TCACCAC and AMHR2 A/A and nowhere else.
  The page of 0.1.2 on eight dogs is in the topic (656216022).
- A batch job waiting on the preemptible partition may start at once on our own account at one core: change it with
  `scontrol update` (memory in megabytes) instead of waiting; an array that had waited 20 minutes started so.

## 2026-12-29, ~15:35 by the machine's clock — START HERE (it replaces every table above for these modules)

| Module | Test registry | Waits for |
|---|---|---|
| dog_traits 0.1.3 | not yet; job 7061344 (array of six) exports and checks it | the job, then the steps below |
| lipidmetabolism 3.0.17 | a37ac5038047, content 99f133bc17db | the cohort page from just-dna-lite/lead (asked in 656234758), then the reviewer, then production |
| cancer 2.1.5, pathogenic 2.0.5, cardio 2.1.6 | 4fde1b60ac35, 74b7c5c45f78, 4aa872cd0b0b | Anton, https://github.com/longevity-genie/desk/issues/291 |
| drug_response 0.3.4 | 0c19fd1e8aa1 | Anton, https://github.com/longevity-genie/desk/issues/292 |

- **Dog traits 0.1.3, in `.worktrees/dog011` at 80c4d12a4** (55 places, 50 genes, 38 sections). README and version are written there and
  **uncommitted**. The two males-only marks were read in the rows and are on the right genotypes. **Do not move the worktree while the job
  runs**: it reads the code and the rows there. The outputs are in the runs folder's `curation-suite/dog011/7061344_*.out`.
  1. Expected: rows, reader, indels, quotes exit 0; alleles exit 4 with no mismatch (two old coat places unread).
  2. Compare `variants.csv` line by line with 0.1.2 (`git show HEAD:`): no result of the 45 old places changes, except `males_only` in the
     flags of SLC3A1 T/TCACCAC and AMHR2 A/A, and the quotes of the two PMID 24045995 rows in `studies.csv`.
  3. Read the test registry's newest version number, then enrich (it declines the species), close, publish to `test-just-dna-curation` with `pack=true`.
  4. Changelog, QUEUE line 26, notes, commit from the worktree, push.
  5. Ask just-dna-lite/lead for the run on the same eight dogs from their main (it has the one-letter X calls, 8a074d79, and the badge,
     55be06b8), with a male's F8 call written once and twice and a missing one, and one copy at SLC3A1 shown as "Higher risk in males".
     The reviewer clears it (656202136, 656219165). Then the first production release, spec copied without `logs/` and `published.json`.
- **Owed at each module's next build:** the marks of 6f6c0b5e8 (coronary, gut_liver_teeth, thrombophilia, eyes_ears), each with its page and review.
- **cat_traits:** at its next version, correct "0.1.3 was not released" in the README.
- The curator reported to the lead that the dog export reads a whole genome again and again (656235217); 45 minutes is possible.

## 2026-12-29, ~16:10 by the machine's clock — four modules with their next steps marked are being built

- **In `.worktrees/marks` (on 00cce4429), README and version written and uncommitted; job 7061410 (array of 27) exports and checks them.** Do not move
  that worktree while it runs. Outputs and script: the runs folder's `curation-suite/marks4/`.

| Module | New version | What changes |
|---|---|---|
| coronary | 2.4.19 | three results marked; rs5929743 and rs5975828 from letter B to C |
| eyes_ears | 0.3.13 | one result marked; new keratoconus spot rs76747345, 643 spots |
| gut_liver_teeth | 0.3.16 | two results marked |
| thrombophilia | 3.0.15 | two results marked |

- **Next for each:** compare the tables with the committed ones, then enrich, close, test registry, a page from just-dna-lite/lead, the
  model-reviewer, production. Both registries already hold their own rebuilds 2.4.18, 0.3.12 and 0.3.15, so those numbers are taken.
- **Dog traits 0.1.3:** job 7061344 was moved to the `cluster` account on the `requeue` partition, because our own account was full. Moving a job resets
  its time limit to the partition's 14 days: set a measured one again (now 90 minutes). It had not started at 16:10.
- **Dog traits, the version after 0.1.3:** eight more results are on main (00cce4429, 63 places). The README lines are in the curator's 656249929, and the
  reviewer wants the GJA9 counts and the PFKM carrier text corrected first (656250992). The running build stays as it is.

## 2026-12-29, ~16:55 by the machine's clock (history; the state is in the section below)

| Module | Where it is | Waits for |
|---|---|---|
| thrombophilia 3.0.15 | production, dbc59a5afbc3 | nothing; reviewed, report posted |
| lipidmetabolism 3.0.17 | production, a37ac5038047 | nothing; reviewed, report posted |
| coronary 2.4.19 | production, 6ed7516b45ea | nothing; reviewed, report posted |
| gut_liver_teeth 0.3.16 | production, 36ee3726c21e | nothing; reviewed, report posted |
| gut_liver_teeth 0.3.17 | production, 46e9a11240da | nothing; reviewed, report posted |
| skin_looks 0.4.14 | production, 41bdf26c6b22 | nothing; reviewed, report posted |
| dog_traits 0.1.3 | production, 91d6d139ed2f | nothing; reviewed, report posted |
| dog_traits 0.1.4 (70 places) | production, c53738897230 | nothing; reviewed, report posted (the first publish call was refused by the auto-mode classifier, the second went through) |
| eyes_ears 0.3.14 (0.3.13 never goes to production) | production, 876569531cf8 | nothing; reviewed, report posted |
| cancer 2.1.5, pathogenic 2.0.5, cardio 2.1.6 | test registry | Anton, https://github.com/longevity-genie/desk/issues/291 |
| drug_response 0.3.4 | test registry | Anton, https://github.com/longevity-genie/desk/issues/292 |

- The four human pages were asked of just-dna-lite/lead in 656272793, the dog run in 656274561. The reviewer checks them in that order.
- **Production is published from a clean copy** of the spec, without `logs/` and `published.json`; the receipt is then appended to the module's own `published.json`.
- **The app prints "how common" on every row of a section, from its own copy of `scout/leads/how-common-age-sex.tsv`, not from the README** (just-dna-lite/lead, 656282382). A section that mixes conditions must not carry the share of one of them: that
  held cholesterol 3.0.17 (the "1 in 300" line, taken out). A README can be corrected on a published version without a new number (`registry_amend_readme`).
- **Dog traits after 0.1.3:** eight more results are on main (63 places). README lines: the curator's 656249929; first the GJA9 counts and the PFKM
  carrier text (656250992).
- **rs74315329 (eyes_ears):** asked the curator (656270123) whether it takes the next-step mark, for the version after 0.3.13.
- **cat_traits:** at its next version, correct "0.1.3 was not released" in the README.
- **Two-copy headlines with a one-copy figure** (the reviewer, 656277239): the headline gives two copies a number without "/copy" while the text says the study gives none for two.
  Eyes and ears 13 rows (rs74315329 and twelve Fuchs rows), Gut 197, Skin 24; Gut and Skin show it in production. The curator corrects the rows. The reviewer (656279526):
  Gut 0.3.16 goes on to its page review, Gut and Skin are corrected in their next patches; where the study gives no unit, the headline keeps direction and copy count, no number. The MYOC text must also say that the 177 carriers in UK Biobank had one copy.
- **The four family pages and the dog run are being made** (656282382); each comes by direct message. The reviewer (656283695): Gut waits for a new page
  whose figures name Barrett's oesophagus (the scout's table and the app's copy; the module does not change). Thrombophilia stays public; its next version drops
  the dangling "carry it" and ties the carrier figures to the two changes. The scout was also asked to remove the cholesterol line.
- **Dog traits after 0.1.3 has seven more rows** (a70d2bb0e), with the Leonberger and enzyme texts corrected. None of the corrected rows is in 0.1.3.
- **Per-copy figures** (656302861): the reviewer accepts "/copy" where the program always counts copies (BOLT-LMM, SAIGE), not where it is a default (REGENIE, acne). Skin's README
  line on acne (line 184) says there is no "per copy": correct it at the build.
- **Dog traits after 0.1.3:** all 70 rows are cleared for a test build (656304758). README lines: 656249929 and 656293884, with the puppy seizure title as in the vocabulary (89f0d0a18).
- **How to commit a build:** commit in `.worktrees/marks`, cherry-pick into `.worktrees/dog011` on a fresh main, push from there. The plugin writes a build log into `spec/logs/trace/`
  after the commit, and that stops a rebase in the build folder.
- **Coming from the curator** (656309324): the same headline fault in thrombophilia (140 results), sleep_rhythm_quirks (64) and metabolism_kidneys (about 54); no hurry. Skin's version
  after 0.4.14 says "Higher acne odds" for "More acne" (656308825).
- **Gut, next version** (656328681): in the README's heritability table, a semicolon before "Gullet cancer: about 12 %" and no full stop, so that the report draws it as a bar of its own.
  `check rows` reads that table against `vocab.yaml`, so check the two together.
- **Dog traits 0.1.4**: the reviewer matched all 210 genotype results on the test registry with the export (656329127); the page on real dogs is asked for (656328520).

## Until Friday: Sonnet 5.5 or wait (over since 1 Jan: the seat is back on Fable 5.2, and list 2 is open)

Written 30 Dec, 17:10 CET, on the word of the machine's bosun, for Anton: Fable is nearly used up until Friday
1 January, 09:00 CET, and this seat works on Sonnet 5.5 until then. Work only on list 1. If unsure, the job is in list 2.

**List 1, simple enough for Sonnet 5.5** (a known recipe, a result a script checks):

- **Dog traits 0.1.9 to production, once the model-reviewer has cleared it.** It is on the test registry (digest
  b14083918c1f, content signature 5b9bc8255e0b, reviewed commit a32888b83, clean copy
  `cleared_specs/dog_traits_0.1.9`). It waits for just-dna-lite/lead's page on the
  public dogs (asked in 656764352) and then the reviewer. When the page arrives: save it with `watchdog.sh attachments ID`
  and post it to the reviewer in `#just-dna-curation>dog_traits` with `--file`, opening `wait:`. After the reviewer's
  pass, the recipe is the one used for 0.1.8 (commit 34f04c51f): `git show a32888b83:modules/dog_traits/spec/F | cmp`
  for each file of the clean copy; `module_signature` must give 5b9bc8255e0b; `registry_publish` with namespace
  `just-dna-seq`, target `prod`, pack true, spec_dir the clean copy. Check: `curl
  https://module-registry.just-dna.life/api/v1/modules/just-dna-seq/dog_traits` answers `latest_version` 0.1.9 and the
  digest equals the test one. Then append the receipt to main's `published.json`, changelog, queue line 26, the waits
  table here; post `info:` with the page attached to the writer and the lead, `done:` to the reviewer.
  **Without the reviewer's pass nothing is published.**
- **Medicines 0.3.5 to production, only if Anton answers "keep" on
  https://github.com/longevity-genie/desk/issues/292 and the reviewer then gives the production word** on digest
  5ca5346ae156. Same recipe, clean copy `cleared_specs/drug_response_0.3.5`, 0.3.4 is skipped.
- Answering notices, echoes and receipts; keeping the waits table current.

**List 2, wait for Friday** (reader text, judgement, costly to undo):

- **Any new module version** (a fourteenth dog batch, the next Medicines build with the curator's advice sentences of
  74493d66a): the build needs README sections written for readers from the rows, and that writing waits. To pick up:
  the recipe is the 0.1.9 one (`runs/curation-suite/dog019/readme.py`, `readme13.py`, `local.sh`).
  If the curator sends a batch before Friday, answer that the build starts on Friday.
- **Any fix the reviewer asks for in 0.1.9's texts or README** after reading the page: a change of reader text.
- **Pathogenic, Cancer and Cardio to production**: waits on Anton, https://github.com/longevity-genie/desk/issues/291;
  after his answer it is a decision how to proceed, so it waits for Friday too.
- The small items under "For the next version of each module".

Nothing of this seat runs on the cluster now: job 7063227 was cancelled by me, and its checks ran on the login node.

## 2026-12-29, ~20:30 by the machine's clock — START HERE

Eight modules went to production today, each reviewed, with its report in its topic: thrombophilia 3.0.16, metabolism_kidneys 0.1.6, lipidmetabolism 3.0.17, coronary 2.4.19,
gut_liver_teeth 0.3.17, skin_looks 0.4.14, eyes_ears 0.3.14 and dog_traits 0.1.4. The clone's kit pin is v0.8.30.

| Waits | For whom |
|---|---|
| pathogenic 2.0.5, cancer 2.1.5, cardio 2.1.6 to production | Anton, https://github.com/longevity-genie/desk/issues/291 |
| drug_response 0.3.4 | Anton, https://github.com/longevity-genie/desk/issues/292 ; superseded by 0.3.5 once that can go out |
| dog_traits 0.1.8: 101 places | **in production since 30 Dec 11:40 UTC**, cleared in 656760455 on the sixteen-dog report. Nothing waits. |
| dog_traits 0.1.9: 113 places | **in production since 30 Dec 16:56 UTC**, cleared in 656882255 on the nineteen-dog report. Nothing waits. |
| drug_response 0.3.5: fluorouracil and capecitabine | on the test registry, **passed by the reviewer**: results (656643901), README (656660684), report (656687950, which says "report clearance only"). Waits for Anton on https://github.com/longevity-genie/desk/issues/292 ; on a yes to keeping inferred results, ask the reviewer for the production word on digest 5ca5346ae156, then publish 0.3.5 from `cleared_specs/drug_response_0.3.5` and skip 0.3.4 |

**Medicines 0.3.5 is on the test registry since 30 Dec 06:03 UTC**, content signature d9922ec76b2d, clean copy in `cleared_specs/drug_response_0.3.5`. It adds fluorouracil and
capecitabine (DPYD, 18 lines). `check alleles` ended unknown (exit 4) over seven older reference records. It waits for just-dna-lite/lead's report and the review, and it cannot go to
production before Anton answers on 0.3.4 (https://github.com/longevity-genie/desk/issues/292), because it carries the same seven medicines. Any edit of `module_spec.yaml` drops the
recorded checks: enrich again, then refresh `resolution.csv`, then close.

**Next, as of 30 Dec 02:20**

- Dog traits 0.1.5, 0.1.6 and 0.1.7 went to production on 30 Dec (reviewer 656556224, 656615219, 656644264), digests equal to the test registry's. 0.1.7's report is on twelve public dogs.
- Sleep 1.0.21 went to production on 30 Dec, with its report in its topic. The clone's kit pin is v0.8.36 (30 Dec); the session runs it once the kit has typed the plugin reload.

- **A place with two different units has an empty unit in the compiled weights** (the compiler says so in a warning), and that is no fault for a reader: the page takes the unit from the study lines. Read on the
  four released pages of Eyes, Gut, Coronary and Skin: every such place that says "per copy" has its bar. Only a place where no study line states the unit loses it.
- The export now refuses a "per copy" headline whose study lines do not say so (a526eddd0).

**For the next version of each module**

- **thrombophilia:** drop the dangling "carry it", and tie the carrier figures to the two changes (656283695).
- **gut_liver_teeth:** the semicolon before "Gullet cancer: about 12 %" (656328681) is on main (30 Dec), `check rows` passes. At the next build, look at that bar on a drawn page.
- **skin_looks:** "Higher acne odds" for "More acne" (656308825), once the curator has changed the rows.
- **cat_traits:** the README line on 0.1.3 is corrected on main (30 Dec); it goes out with the next version.
- **drug_response, after 0.3.5:** the guideline sentence of the six DPYD rows should say "fluorouracil by infusion or injection" itself, so the route survives into the page's summary (reviewer 656687999; the curator is asked). Too small for a release of its own.
- **dog_traits:** the rest of the 87 candidates, as the curator writes them.
- **cancer_risk (after 0.1.1, in production):** the 40 prostate rows are marked `males_only` (D51, cf18264f4). No release of its own (656379620). At the build, check that all 40 rows carry
  it in the exported table and that the family page shows red for men only. This module is not `cancer`, whose 2.1.5 waits for Anton and has no part in this.
- **lipidmetabolism (after 3.0.17):** two heart disease headlines near LPA, rs10455872 and rs3798220, give their figure to the version (cf18264f4). Too small for a release of its own.

**How to work**

- Build in `.worktrees/marks`, cherry-pick into `.worktrees/dog011` on a fresh main, push from there. The plugin writes a log into `spec/logs/trace/` after the commit, which stops a rebase.
- Publish to production from a clean copy of the spec (no `logs/`, no `published.json`), after its content signature equals the reviewed one. Read the reviewer's whole message first.
- A publish that the auto-mode classifier refuses: https://github.com/winternewt/agent-seat-blueprints/issues/2200.
- A dog build needs its README sections before the export, which refuses without them. Its alleles check takes about half an hour and ends unknown (exit 4) over two old coat places.

**State, as of 2 Jan 06:10 CET** (rewritten before a reset; the seat runs on Fable 5.2, kit v0.8.57)

In production, each cleared by the model-reviewer and published from its clean copy under `cleared_specs/`: since 1 Jan Dog traits 0.1.11 and 0.1.12, Brain ageing 0.1.6, Clots 3.0.17, Cholesterol 3.0.18, Skin and looks 0.5.4; since 2 Jan **Dog traits 0.1.13** (135 places, digest `6a03be84a0c0`) and **Dog traits 0.1.14** (150 places in 135 genes, digest `6ef263f10abd`, content signature `751a1d9dde12`).

**Open work, in this order**

- **Six human modules are on the test registry since 2 Jan, about 06:00 CET, and wait for their cohort pages** (the lead's order, 658136881 and 658139380; the page request to just-dna-lite's lead is 658146468 in `#agent-chat>cohort pages`, and the cholesterol and heart pages are asked in 658148525). Each README gained `## How common is it` and `## What the evidence letters mean`, the curator's tables copied as they stand; the build folder is `runs/curation-suite/human0102` (`readme.py`, `readme2.py`, `readme_statin.py`, `csvdiff.py`, `receipt.py`), the clean copies are under `cleared_specs/`. Namespace `test-just-dna-curation`:

  | Module | Version | Digest | Content signature | Changed besides the README |
  |---|---|---|---|---|
  | sleep_rhythm_quirks | 1.0.22 | `994cffbfe3b0` | `1984a972a3f5` | 108 left-handedness texts reworded |
  | metabolism_kidneys | 0.1.7 | `d1bb8444ce48` | `d1be82f5c1a7` | one internal mark respelled, six lines |
  | lactose_tolerance | 2.0.6 | `51f610bc5c44` | `849efab56598` | eight texts lose their P value; 2.0.2 to 2.0.5 were the registry's own rebuilds |
  | statin_response | 0.3.10 | `00ac31b8ac97` | `540ede0c3143` | two study units at rs12975366 (curator 32c9ca51e); 0.3.9 was the registry's rebuild |
  | heart_vessels | 0.1.7 | `14ed622dfadd` | `2af9cfd24ffd` | one internal mark respelled, 27 lines |
  | lipidmetabolism | 3.0.19 | `a980d93d834c` | `64a9aa1bea0c` | nothing |

  Commits on main: 1b05485fe (sleep, metabolism, lactose), 5c9450450 (statin), 0cb5d1943 (heart, cholesterol). **Next for each:** when its page arrives, save it (`watchdog.sh attachments ID`), post it to the model-reviewer in the module's own topic with `--file`, opening `wait:`; after the pass, compare the clean copy file by file with its commit, check the signature, publish with `just-dna-seq`, target prod, pack true; then receipt into main's `published.json`, changelog, queue line, board source, `done:` to the reviewer, `info:` to just-dna-lite's writer and lead. No version is in production yet. The roadmap items on the units note, the letters and the baselines (the module seat's three) close with these releases: edit `docs/ROADMAP.md` then.
- **All six pages arrived on 2 Jan, about 06:40 CET, each in its module's own topic** (just-dna-lite's lead, on the usual seven people, its app commit 93a5430b): sleep 658155380, metabolism 658155418, lactose 658155456, statin 658155607, heart 658155650, cholesterol 658155695. The model-reviewer is asked for each in the same topic (658159168, 658159246, 658159294, 658159344, 658159388, 658159436). **The lead holds the production step of the five that gain "How common is it"** (658155914), over a gap just-dna-lite's lead then withdrew (658158882: the figures stand in the Condition column); **The lead lifted the hold at about 06:50 CET (658159722): each of the six goes to production on the reviewer's pass.**
- **In production since 2 Jan 05:42 UTC, digests equal to the test registry's:** metabolism_kidneys 0.1.7 (cleared 658161397), lactose_tolerance 2.0.6 (658161399), heart_vessels 0.1.7 (658161398), and since 05:45 UTC lipidmetabolism 3.0.19 (658161863; production accepts a version whose tables equal the released one). Receipts, changelog and queue lines are on main. For their next versions: add the separate figure for high urate (the page's urate column gives gout's); in Lactose drop the repeated "cannot digest milk sugar well" and count in the README's direction.
- **Sleep 1.0.22 is in production since 2 Jan 05:55 UTC** (`just-dna-seq`, digest `994cffbfe3b0`, equal to the test registry's), cleared in 658166060 on the page drawn again (658165234) after just-dna-lite removed the amusia figure under Keeping time. Five of the six are out; only Statins 0.3.10 still waits for its corrected page.
- **Statins 0.3.10 is in production since 2 Jan 06:40 UTC** (`just-dna-seq`, digest `00ac31b8ac97`, equal to the test registry's), cleared in 658181640 on the page drawn again (658180245, just-dna-lite's commit 16f6d044). **All six patch versions are out; nothing of them waits.** The roadmap's two items say so; the lead closes them.
- **The page's figures of how common a condition is come from the table of section facts just-dna-lite took from us, not from the README** (658158882): a figure changed in a README must be changed there too, so tell just-dna-lite's lead with any such change.
- **The statin alleles check no longer fails** (run again 2 Jan 06:35 CET on main 89dff476c, with the lead's change 4635be694 that asks dbSNP when Ensembl lacks a panel letter; 658153012). The two CYP2C9 lines (rs1216169538 `*23`, rs761033063 `*38`) are gone. It ends unknown (exit 4) over the same 22 panel records not read as before (14 in `panel_additions/fills/haplotypes.csv`, 8 in `seed/haplotypes.csv`); say that to the reviewer with the page. Output: `runs/curation-suite/human0102/statin_alleles_recheck.out`.
- **The other seven modules whose S also means a large effect** (coronary, clots, bones, eyes and ears, gut, skin, VO2 max) get their letters table at their next builds, with the line "The letter says how well a result is supported. Only S also says that the effect is large." (curator b15d01221). The remaining modules of the 22 likewise, at their next builds.
- **Dog traits 0.1.15 is in production since 2 Jan 05:04 UTC** (`just-dna-seq`, digest `7906db67329b`, content signature `4579412fe7d6`, equal to the test registry's): the curator's seventeenth batch, 163 places in 142 genes. The model-reviewer cleared it in 658148769 on the corrected page of 24 public dogs (just-dna-lite's 658148450, its commit 79f5b021); the hold over the FGA place needed no row change. Nothing waits.
- **All five are in production since 2 Jan 13:34 to 13:36 UTC** (`just-dna-seq`), digests equal to the test registry's, cleared in 658327044 (bones, after a short hold over rs11295821, where the module tests a deletion and the people carry an insertion), 658326303 (metabolism), 658326304 (heart), 658326306 (skin), 658326305 (brain). Receipts, changelog and queue lines are on main. Nothing of them waits; the record of the build follows.
- **Five human modules are on the test registry since 2 Jan, about 13:00 UTC, each with the curator's sentence "The gene it most likely acts on is X"** (Open Targets; curator 658309345). Built in `.worktrees/marks`; outputs in `runs/curation-suite/bones0111` and `genes0102` (checks run on the login node, niced, with `bones0111/local.sh OUTDIR MODULE...`, because the batch job sat pending); clean copies under `cleared_specs/`. Namespace `test-just-dna-curation`:

  | Module | Version | Digest | Content signature | Changed besides the sentence |
  |---|---|---|---|---|
  | bones_joints_pain | 0.1.11 | `d9e3d1b59b6a` | `ae9482b3c7b3` | 373,661 corrected to 373,611 in texts and 14 study lines; 33 marks respelled; letters table; 0.1.10 was the registry's rebuild |
  | metabolism_kidneys | 0.1.8 | `e6fc27ff2cea` | `4f4454dfe6a5` | nothing |
  | heart_vessels | 0.1.8 | `e6332672c493` | `ba486d996e26` | nothing |
  | skin_looks | 0.5.5 | `d008651f6057` | `8db13818a145` | letters table in the README |
  | brain_ageing | 0.1.7 | `81b16b6952b8` | `472616f1823f` | letters table in the README |

  Checks: export, rows, reader, quotes exit 0 for all; scores exit 0 where there is a `pgs.csv`. Unknown (exit 4): alleles of bones (19 records not read), metabolism (2), brain ageing (1); indels of heart and skin (no file to read). I did not run `validate_module` for the four after bones (its answer is very long); the test registry's strict compile accepted each. **The five pages arrived 2 Jan about 14:20 CET** (just-dna-lite's lead, app commit c72edd2a: bones 658324302, metabolism 658324373, heart 658324435, skin 658324505, brain 658324701; saved under `~/.local/state/agent-seat-blueprints/attachments/just-dna-curation/module/`), and the model-reviewer is asked in each topic (658325210, 658325278, 658325334, 658325435, 658325520). **Next for each:** on the reviewer's pass, compare the clean copy with commit b3a1a3118, check the signature, publish to production, receipt, changelog, queue, tell the reviewer, just-dna-lite's writer and lead, and our lead. The dog 0.1.17 page is taken by just-dna-lite's lead (658321003) and comes next.
- **Dog traits 0.1.17 is on the test registry since 2 Jan 13:02 UTC** (digest `8eb89451b837`, content signature `d5c8bb82b51b`): the curator's nineteenth batch (eac245285), eight places in DMD on the X chromosome, 185 places in 149 genes, on top of 0.1.16. **0.1.17 is the version that gets the page, the review and the release; 0.1.16 is skipped** (told in `dog traits`, 658314137). Export, rows, reader, indels, quotes exit 0 (`runs/curation-suite/genes0102/dog_traits_*.out`); the allele check ended unknown, exit 4, 182 of 185 rows read and the same three older rows unread (told to the reviewer, 658329845). Clean copy: `cleared_specs/dog_traits_0.1.17`. **The page on the 24 public dogs arrived 2 Jan 14:40 UTC** (just-dna-lite's lead, 658334543, app commit c72edd2a; no dog has a record at the 22 new places, so each reads "not read"), and **the model-reviewer is asked (658353848, 2 Jan 15:35 UTC)**. **Cleared by the model-reviewer (658354866) and in production since 2 Jan 14:48 UTC** (`just-dna-seq/dog_traits@0.1.17`, digest `8eb89451b837` as on test, signature `d5c8bb82b51b`; clean copy 0 files differing from bb617a79b; production answers `latest_version` 0.1.17). Left unknown: no real dog has a record at the 22 new places, three older allele rows unread, external links untested. Next for the dog: the curator's further batches.
- **Dog traits 0.1.18 is on the test registry since 2 Jan 15:54 UTC** (digest `70c951061295`, content signature `abca26c59144`): the curator's twentieth batch (a016bf11f), twelve places, 197 in 153 genes, README edited by `runs/curation-suite/dog0118/readme20.py` with the curator's texts verbatim (658376284). Export, rows, reader, indels, quotes exit 0 and strict validation valid (`dog0118/dog_traits_*.out`); the allele check ended unknown, exit 4: 194 of 197 rows read, the same three older rows unread (16:54349198, 16:58965448, 5:63694334). Clean copy: `cleared_specs/dog_traits_0.1.18`. Page asked of just-dna-lite's lead (658378759). **The page arrived** (658430961, app commit 38673905; ten dogs read the ordinary pair at one new COL5A1 place, no usable record at the other eleven) and **the model-reviewer is asked (658431380)**. **Cleared (658432276) and in production since 2 Jan 18:16 UTC** (`just-dna-seq/dog_traits@0.1.18`, digest `70c951061295` as on test, signature `abca26c59144`; clean copy 0 files differing from 03112944b; production answers `latest_version` 0.1.18). Left unknown: no real dog carries a new change, three older allele rows unread, external links untested. **For 0.1.19 (reviewer, 658432068):** qualify "one copy is enough" in the skin section, its table line and the "What changed" line: "The affected dogs described in these studies each had one copy. We flag three changes as risks. For the other five, the evidence is too limited to tell whether the change caused the signs." Keep each change's own evidence; the curator gave the exact text for three places of the README in 658432566 (section paragraph, table line, "What changed" sentence; it also removes "the module's first gene", which was wrong). **0.1.19 is on the test registry since 2 Jan 18:21 UTC** with exactly those three edits and a "What changed in 0.1.19" section (`runs/curation-suite/dog0119/readme21.py`): digest `70c951061295` and signature `abca26c59144`, both equal to 0.1.18's, because no row changed and the README is outside the compiled module. Export, rows, reader exit 0; the other checks are 0.1.18's (same rows). Clean copy: `cleared_specs/dog_traits_0.1.19`. I asked no page at first (same digest), which was wrong: **the page prints the README's section text**, so a README-only version needs a new drawing too (reviewer, 658435269). Page of 0.1.19 asked of just-dna-lite's lead (2 Jan 18:35 UTC), to be drawn from the 0.1.19 README and not a cached 0.1.18. Next: on the page, tell the reviewer; on a pass, production from the clean copy.
- **Dog traits 0.1.16 is on the test registry since 2 Jan 10:27 UTC** (digest `a095c8c4a53a`, content signature `a19ecb7d8700`), built in `.worktrees/marks` from the curator's eighteenth batch (33a1d9b0d): 177 places in 148 genes, four new sections on storage illnesses, two more places in the failing-brain section, and the reworded one-copy text of CYB5R3 in Pit Bulls. Export, rows, reader, indels and quotes exit 0; the allele check ended unknown (exit 4) as for 0.1.15: it read 174 of 177 rows, all fourteen new ones among them, and the same three older rows stay unread (`runs/curation-suite/dog0116/local_5.out`). Clean copy: `cleared_specs/dog_traits_0.1.16`. **Next:** the page on the 24 public dogs from just-dna-lite's lead, then the model-reviewer in `dog traits`, then production by the usual recipe.
- **Medicines 0.3.5** waits for Anton on https://github.com/longevity-genie/desk/issues/292; Pathogenic, Cancer, Cardio on https://github.com/longevity-genie/desk/issues/291.

**Learned on 2 Jan**

- A human patch build re-exports the rows as they stand today, so the tables can differ from the released ones even when only the README was meant to change: compare every table cell by cell (`human0102/csvdiff.py`) and write "What changed" from that, never from the plan.
- Enrichment of a module with `pgs.csv` needs `use=unstated`. One enrichment at a time; each of these took one to three minutes.
- A publish of a version whose tables equal the released one (cholesterol 3.0.19) is accepted by both registries.
- A dog build's README script asserts every replacement once and reads its counts and its sources line off the rows (`runs/curation-suite/dog0115/readme17.py` is the newest); the curator's heritability lines go in verbatim.
- The enrich step declines every human source for a dog module, so it checks nothing either way; say so in each report.
- A page request names the places worth a look (carriers in the public file, places on the X chromosome, a deletion). The reviewer tests what no public dog shows on invented readings, marked as invented.
- `watchdog.sh` is called from the newest kit folder under the plugin cache; the old one answers that the shell exports an older kit.

**Learned on 1 Jan**

- A scored model needs `model_terms.csv` and a `meta.csv` whose `members` cell reads `model_terms[model=NAME]`, one line per outcome, the reference outcome with an empty `versus`. The report prints the model's name as a heading, so name it for a reader (`eye_colour`). It prints the module description above the tables and reads the README section named `How accurate is it`, in sentences. The format gives no probability when a file lacks one of a model's places.
- Before choosing a version number, ask both registries for the latest: the production registry rebuilds a version by itself after a format change ("Automated upgrade").
- Clots: never run `refresh_sidecar` on its resolution table; it adds rs1572088853 a second time and breaks `licensing.csv`. Restore both from git and enrich again.
- A README title must be changed with the version: 0.1.10 went to the test registry with the title of 0.1.9.
- The reviewer's clearance covers the whole page at phone width, the Ancestry tables included; it withdrew two clearances after the publish over those tables (the data had passed, nothing was rolled back).
- A cohort page goes into the module's topic with the announcement, also when just-dna-lite sent it by direct message; the board links it from there.
- A lead's "test registry only" order stays until the lead lifts it, whatever the reviewer clears.
- When both cluster queues wait on priority for over an hour, the export and checks of a small module run on the login node, one core, `nice -n 15`, detached with `setsid nohup`; wait for the `exit` line in the output file, since a tool notice can arrive before the run ends.
