# Where each added allele definition comes from

Definitions added to the seed's panel tables, one section each, with the authority they were read from
and what was checked before they were written. The seed itself is untouched: these are appended, and a
line whose key the panel already holds is refused.

Written by the curator, 2026-12-22, after the lead reported that three alleles named by pairs in this
module's frozen seed are defined by no haplotype line, so those pairs can never match and `curate export`
refuses (CYP2D6 `*6`, 84 pairs; UGT1A1 `*28`, 8 pairs; NUDT15 `*2`, 4 pairs).

One is written below. **Two cannot be written, and that is stated rather than worked around**: a
definition invented to make an export pass would be worse than the gap.

## CYP2D6 `*6`

- **Event:** deletion of the single A at chromosome 22, position 42,129,084 on GRCh38.
- **Written as:** `<DEL:1>` at 42,129,083, the base *before* the deleted A, with `ref` the base at that
  anchor. This follows the convention settled for CYP2C9 `*6` in statin_response: a symbolic allele sits
  on the padding base before the event and the length gives the span, as VCF 4.4 has it.
- **Source:** PharmVar release 6.2.30, the gene's own GRCh38 record for this allele
  (`CYP2D6_6.vcf` in the gene's download archive, cached under the curation cache at
  `manual/pharmvar/`). It reads `chr22  42129083  rs5030655  CA  C`, which names the anchor, the anchor
  base, the deleted base and the identifier in one line.
- **`ref` is `C`, and it is authored rather than left empty.** PharmVar states the anchor base itself, and
  PharmVar is not the thing that checks it: the enricher's reference check is witnessed by a FASTA and by
  seqrepo. So the cell is two artifacts, not one agreeing with itself, and a mistyped letter or a wrong
  anchor fails it.
- **Checked before writing:** the seed's `*1` line carries rs5030655 with allele `A` at 42,129,084, one
  position after the anchor, so the deleted stretch is one letter long and `<DEL:1>` is the right span.
  CPIC's current allele definition table agrees on the event, writing it as `g.42129084del`,
  p.W152fs.
- **One cell of CPIC's definition is deliberately not carried.** That table also marks `*6` with `S` at
  rs1135840, an ambiguity code meaning either C or G. A letter that may be either does not pick anything
  out, our table has no way to say "either", and PharmVar's own record for the allele does not include
  it. The line therefore rests on the deletion alone, which is the core variant both authorities name.
- **`requires_callable` is True.** A deletion read as absent is indistinguishable from a stretch nobody
  could call, so a consumer must prove the position was callable before reading absence as the reference
  version.

## UGT1A1 `*28` cannot be written: it is a repeat length, not a letter change

CPIC's current allele definition table defines `*28` at rs3064744 as `TA(8)` where `*1` carries `TA(7)`,
and gives the position as four alternatives at once: `g.233760235TA[6]; g.233760235TA[7];
g.233760235TA[8]; g.233760235TA[9]`. The allele is *how many times TA repeats* in the promoter, and the
same person's file may spell one extra TA at several positions depending on how the caller aligned it.

Our table holds bases at a position, or a symbolic deletion with a length. It has no way to say "seven
repeats here, eight there", and no authority says which spelling a caller must match. PharmVar does not
cover UGT1A1, so there is no second record to settle it.

So `*28` joins the gaps this repository declares rather than filling: **a reader whose file carries the
extra TA cannot be told apart from a reader whose file does not**, and anything the module says about
UGT1A1 has to say so where the reader meets it. `*28` is common, which makes the gap worth stating
plainly rather than worth guessing at.

One thing the module seat may want, as information and not as a substitute: the panel already carries
rs887829 at 2:233,759,924, which CPIC defines as `*80` (`T` where `*1` has `C`). That is a different
allele with its own name, and writing it would not make `*28` callable.

## NUDT15 `*2` cannot be written: the authorities no longer define it

CPIC's own change log, dated 2026-01-29, reads: *"`*2` has become a sub-allele of `*3`, see Notes tab"*.
Its allele definition table still lists a `*2` row, and that row now defines it by nothing at all: every
cell is empty. PharmVar's release 6.2.30 carries no `*2` for this gene either; its alleles run `*1`,
`*3`, `*4` and upward, with no file for `*2` in the gene's GRCh38 archive.

So the name in the frozen seed's pairs is one that neither authority now defines. Nothing can be written
for it without inventing a definition, and what used to be called `*2` is called `*3` with a sub-allele
suffix today. The seed's `*3` line is already defined, at rs116855232, so a reader carrying that variant
is called, under the name the authorities now use.

The four pairs naming `*2` therefore cannot match, and should be read as that: a name the panel kept and
the field renamed, not a genotype we fail to call.

## What none of this claims

A definition written here does not make the allele placeable in a reader's genome: that depends on the
caller as well as on the table. The placeable count is read from a real run, never predicted here.

## The ambiguity sweep, 2026-12-24: eight haplotypes of ours drop a position CPIC leaves open

Run after the lead found that CYP2C19 `*2` cannot be matched in anyone who is G/G at rs3758581 (654497409). CPIC
defines `*2` by rs4244285 G>A and writes `R`, meaning either A or G, at three further positions. Our panel keeps
only the determinative site, and whatever reads these tables then requires the reference base at a site a
haplotype does not list, so "either" silently became "A".

**Can our tables say "either base here"? No.** `haplotypes.csv` carries one `allele` per line, described by the
format as "the defining (variant) allele on this haplotype". There is no way to write an open site, and the
table's own `requires_callable` column states the convention that makes the omission harmful: absence of the
defining allele is read as the reference base. So this is not a row to edit; it is a finding for the toolchain.

**How many others.** Every star-allele haplotype of both panel modules was compared against CPIC's own allele
definition tables, read from its interface on 2026-12-24 (`allele_definition`, `allele_location_value` and
`sequence_location`, joined on the location id, with any single-letter value outside A, C, G and T counted as an
ambiguity code).

| | |
|---|---|
| Haplotypes we carry that CPIC also defines | 162 |
| Of those, with an ambiguity code in CPIC's definition | 8 |
| Of those 8, with at least one such position absent from our copy | 8 |
| Ambiguous positions in those definitions | 31 |

| Gene | Allele | Module | Ambiguous positions | Absent from our copy | The positions |
|---|---|---|---|---|---|
| CYP2D6 | `*4` | drug_response | 20 | 20 | rs1135840, rs28371736, rs747998333, rs75467367, rs74478221, rs1135837 and 14 more |
| CYP2C19 | `*2` | drug_response | 3 | 3 | rs12769205, rs58973490, rs3758581 |
| CYP2D6 | `*1` | drug_response | 2 | 2 | rs150163869, rs1058164 |
| SLCO1B1 | `*45` | statin_response | 2 | 2 | rs2306283, rs4149056 |
| CYP2D6 | `*2` | drug_response | 1 | 1 | rs1058164 |
| CYP2C9 | `*36` | statin_response | 1 | 1 | rs28371686 |
| CYP2B6 | `*18` | drug_response | 1 | 1 | rs2279343 |
| CYP2C19 | `*4` | drug_response | 1 | 1 | rs12248560 |

The three positions found for CYP2C19 `*2` are the three the lead read by hand, which is the check on the method.

**What this does and does not say.** It says which of our haplotypes are defined by CPIC with an open site that
our copy does not carry. It does not say that each produces a wrong answer: that depends on how the matcher
treats a site a haplotype omits, which is the toolchain question the lead is filing. Two entries are worth
naming for their reach: CYP2D6 `*1` and CYP2C19 `*2`, because a reference haplotype and a common no-function
one are carried by a great many people, and SLCO1B1 `*45`, because one of its two open sites is rs4149056, the
variant statin_response reports in production.

## The open sites written out, 2026-12-24, and the two definition gaps that stop them reaching the spec

The lead's RM45 showed that our haplotype table can spell "either base here" after all: the key is the
haplotype, the position and the allele together, so two lines for one haplotype at one position are distinct
lines rather than duplicates, and `just-dna-format` 0.13 parses them where it refuses the ambiguity codes
themselves.

Fifty-eight lines are appended here, covering every open site the sweep found in this module, read from CPIC's
allele definition tables on 2026-12-24:

| Gene | Allele | Sites | Lines |
|---|---|---|---|
| CYP2D6 | `*4` | 20, two of which CPIC gives no rsid, written by position | 40 |
| CYP2D6 | `*1` | rs150163869 (A or G), rs1058164 (C or G) | 4 |
| CYP2D6 | `*2` | rs1058164 (C or G) | 2 |
| CYP2C19 | `*2` | rs12769205, rs58973490, rs3758581, each A or G | 6 |
| CYP2C19 | `*4` | rs12248560 (C or T) | 2 |
| CYP2C9 | `*36` | rs28371686 (C or G) | 2 |
| CYP2B6 | `*18` | rs2279343 (A or G) | 2 |

**They cannot reach the spec yet, and the reason is not this change.** `curate export drug_response` refuses,
and it refused before these lines were written, which was checked by taking them out and running the check
again: NUDT15 `*2` is named by four diplotype lines and UGT1A1 `*28` by eight, and neither is defined by any
line of `haplotypes.csv`, so a pair naming either can never be matched. The module has therefore been
unexportable since before tonight.

Neither gap is fillable from CPIC's own interface as it stands. NUDT15 `*2` exists in its allele definition
table and carries no position rows at all, read 2026-12-24. UGT1A1 `*28` is the promoter repeat, which CPIC
writes as `TA(8)` at rs3064744, and a repeat count is not a spelling this table's `allele` column takes
without deciding how to write it. Both are reported to the lead rather than guessed at here.

## CYP2C19 `*38`, 2026-12-25

- **Why:** a person with A at rs3758581 and none of the other changes got no result, because no haplotype of the panel has A there except
  `*2` (https://github.com/dna-seq/just-dna-lite/issues/52). A is on about 5 % of chromosomes.
- **Written as:** one line, `*38` with A at rs3758581, and `normal_function` in `allele_function.csv`. The six pairs with `*1`, `*2`, `*3`,
  `*4`, `*17` and itself are rows of this module.
- **Source:** CPIC's allele definition version 190, read 2026-12-25 (`corpus/db-cpic-2026-12-25.md`). CPIC lists 43 sites for `*38`, all with the
  reference letter; rs3758581 is the one among the sites this panel reads that tells it from `*1`.
- **`ref` is left empty**, as on the panel's own lines at that site, and `requires_callable` is True, so a file that did not read
  rs3758581 proves nothing about `*38`.

## Reference bases for 17 lines with no rs number, filled into `fills/haplotypes.csv` (2026-12-27)

The module seat's build of the thiopurines stopped at the lookup step (655476715): seven of TPMT's `*1` lines carry
neither an rs number nor a reference base, so no lookup can place them, and the enricher then cannot place `*2`,
`*3A`, `*3B` or `*3C`. Ten `*1` lines of CYP2D6 have the same gap.

- **What is filled:** `ref` on those 17 lines and nothing else: TPMT at 18132163, 18143597, 18143613, 18143643,
  18147856, 18149004 and 18149104 on chromosome 6; CYP2D6 at 42126625, 42126627, 42126634, 42126681, 42126697,
  42127899, 42128272, 42128796, 42129740 and 42130729 on chromosome 22. Each target cell was verified empty.
- **Where each value comes from:** CPIC's database, read 2026-12-27 through its public interface (tables
  `sequence_location`, `allele_definition`, `allele_location_value`). CPIC marks `*1` of both genes as matching the
  reference sequence, and gives the letter `*1` holds at each of these positions; its own genomic name for each
  change states the same letter first (`g.18132163C>T`, `g.42126625A>G`). The panel's `allele` cell on each line
  agrees with it, 17 of 17.
- **The one site that is not a single letter:** TPMT 18149104 holds `AAGT`. CPIC names the change
  `g.18149104_18149107del`, so the four letters are the stretch a deletion removes, sitting at the position where
  it starts; no anchor base before it is stated anywhere, and none is invented here. CYP2D6 42128796 and 42130729
  are single-letter deletions (`g.42128796del`, `g.42130729del`) and carry the letter that is removed.
- **Why this is two sources and not one:** CPIC states the base; the enricher checks the filled column against the
  genome. Nothing here was read from the genome.
- **Four of our own addition lines had the same gap** and now carry `ref` directly, since they are ours and not the
  panel's: `*4` at 42126625 and 42126627, two lines each, both `A`, from the same CPIC records.
- **Not run by the curator:** `curate export` refuses while the README lacks the tamoxifen heritability line, so the
  export with these fills is the module seat's to run. A refusal there is a finding, not a cell to correct.

## Reference bases for two NUDT15 lines with no rs number (2026-12-27)

The module seat's rehearsal build of 0.3.0 found the same gap in NUDT15 as in TPMT (655499439): two `*1` lines
carry neither an rs number nor a reference base, so the enricher cannot place `*3` beside them.

- **What is filled:** `ref` on two lines of `fills/haplotypes.csv` and nothing else: chromosome 13 at 48037749
  (`G`) and at 48037849 (`A`). Both target cells of the seed were verified empty.
- **Where each value comes from:** CPIC's database, read 2026-12-27 through its public interface. Its `*1` record
  for NUDT15 (allele definition 779064, version 189) is marked as matching the reference sequence and holds `G` at
  location 779046 and `A` at location 779053. CPIC's own genomic names for the two changes state the same letter
  first: `g.48037749G>C` and `g.48037849A>G`. Neither location has an rs number in CPIC's record either. The
  panel's `allele` cell on each line agrees, 2 of 2.
- **Why this is two sources and not one:** CPIC states the base; the enricher checks the filled column against the
  genome. Nothing here was read from the genome.

## CYP2D6 `*6` is now spelled in letters, as a caller writes it (2026-12-27)

The line read `<DEL:1>` at 42,129,083 with `ref` `C`. It reads `CA` to `C` at the same position now. The event,
the position and the source are unchanged; only the spelling is.

- **Why:** the decision of 2026-12-23 (`docs/DECISIONS.md`, D35) says an allele definition we add is spelled as
  an ordinary variant record, the anchor base followed by the event, and that a symbolic spelling is not used for
  an allele we expect a genome file to confirm. This line was written the day before that decision and was never
  brought in line with it. The installed just-dna-format says the same of its own grammar: a symbolic allele is
  matched as written and a deletion at a known position is spelled out in bases. The enricher suggested the
  respelling at the 0.3.0 rehearsal build (655499439).
- **The letters are PharmVar's own**, already quoted in this allele's section above: `chr22  42129083  rs5030655
  CA  C`. The module's `spec/resolution.csv` holds the same spelling for rs5030655 from Ensembl, which is a second
  record and not a copy of the first.
- **What this does not claim:** that anyone's file is matched. That is read from the cohort page.

## CYP2C9 `*36` taken out: it was never this module's (2026-12-27)

Two lines appended on 2026-12-24 defined CYP2C9 `*36` at rs28371686 with either C or G. They are removed.

- **Why they were wrong here:** the sweep of that day found `*36` in statin_response's panel, as its own table above
  says, and statin_response carries the two lines in its own additions. This module's frozen panel names `*1`, `*2`
  and `*3` of CYP2C9 and no `*36`: no pair of `seed/diplotypes.csv` names it and `seed/allele_function.csv` gives it
  no function. So the lines defined a version nothing here could report. The table of 58 lines above counts them;
  the count for this module is 56.
- **Found by** the module seat's trial of the compiled panel (655559705).
- **What CPIC says of `*36`**, read 2026-12-27: uncertain function, no activity value. Nothing here reports it.

## Reference bases for ten CYP2C9 `*1` lines, ready and not yet filled (2026-12-27)

Ten `*1` lines of CYP2C9 carry neither an rs number nor a reference base, the gap TPMT, CYP2D6 and NUDT15 had, so
the enricher cannot place `*2` and `*3` beside them (the module seat, 655559705).

- **Why they are not in `fills/haplotypes.csv` yet:** `curate export` refuses a fill for a gene that no released
  medicine uses, and no CYP2C9 medicine is released. The ten lines below go into that file in the same commit that
  adds the first CYP2C9 medicine to `release_drugs`.
- **Where each value comes from:** CPIC's database, read 2026-12-27 through its public interface. Its `*1` record
  for CYP2C9 (allele definition 777668, version 190) is marked as matching the reference sequence and holds these
  letters; its own genomic name for each change states the same letter first (`g.94938719T>G`, `g.94938788C>T`,
  `g.94942018T>C`, `g.94942226G>T`, `g.94947907A>C`, `g.94949129A>G`, `g.94972123C>G`, `g.94972183A>T`,
  `g.94981199G>T`). None of the ten has an rs number in CPIC's record either. The panel's `allele` cell on each
  line agrees, 10 of 10. All ten target cells of the seed are empty.
- **The one site that is not a letter change:** 94949163 is a single-letter deletion (`g.94949163del`) and carries
  the letter that is removed, as the two CYP2D6 deletions above do.
- **Why this is two sources and not one:** CPIC states the base; the enricher checks the filled column against the
  genome. Nothing here was read from the genome.

```
*1,,10,94938719,CYP2C9,T
*1,,10,94938788,CYP2C9,C
*1,,10,94942018,CYP2C9,T
*1,,10,94942226,CYP2C9,G
*1,,10,94947907,CYP2C9,A
*1,,10,94949129,CYP2C9,A
*1,,10,94949163,CYP2C9,T
*1,,10,94972123,CYP2C9,C
*1,,10,94972183,CYP2C9,A
*1,,10,94981199,CYP2C9,G
```

## Reference bases for two NUDT15 lines at a deletion and an insertion (2026-12-27)

The cohort count for 0.3.1 found NUDT15 unread in all seven genomes (the module seat, 655593060): two `*1` lines have
an rs number and no reference base, at places that a genome record and the panel spell differently.

- **What is filled:** `ref` on two lines of `fills/haplotypes.csv`: chromosome 13 at 48040982 (`A`, rs1457579126) and
  at 48041104 (`G`, rs761191455). Both target cells of `spec/haplotypes.csv` were verified empty.
- **Where each value comes from:** CPIC's database, read 2026-12-27 through its public interface. Its `*1` record for
  NUDT15 (allele definition 779064) holds `A` at 48040982 and `G` at 48041104. CPIC's genomic names for the two
  changes are `g.48040982del` and `g.48041104dup`, each naming the reference base at that very position as the one
  deleted or doubled. The panel's `allele` cell on each line agrees, 2 of 2.
- **What checks them:** `curate check alleles` holds a filled base against Ensembl's record. Ensembl spells the first
  as `GA` to `G` at 48040977 and the second as `T` to `TG` at 48041103 (`spec/resolution.csv`), shifted left as
  callers write it; the check reads the deleted and the repeated base from that spelling.
- **What this does not claim:** that NUDT15 is then read in anyone's file. That is read from the next cohort count.

## CYP2C19 `*8`, `*9` and `*39`, 2026-12-28

- **Why:** just-dna-lite's lead compared the released module with 101 people whose CYP2C19 pair is known (655788373). The wrong
  answers were carriers of versions the panel does not list: a `*8` or `*9` carrier was read as carrying `*1` in its place.
- **Written as:** seven lines. `*8` is C at rs41291556, `*9` is A at rs17884712, `*39` is C at both rs17882687 and rs17885179, and each
  also has G at rs3758581, as `*1` has. `allele_function.csv` gains `no_function`, `decreased_function` and `uncertain_function`.
- **Source:** CPIC's allele definitions, version 190, and its tables of allele function and of pair results, read 2026-12-28
  (`corpus/db-cpic-2026-12-28.md`).
- **The pairs:** 24 new pairs for each of the seven released medicines, 168 rows. A pair with `*8` has the result of the same pair with
  another no-function version. A pair with `*9` is "likely" intermediate or "likely" poor; each guideline gives the likely result the
  advice of the definite one, and each text says "probably". Every pair with `*39` is indeterminate: the row names the pair, says its
  effect is not known and gives no advice (the model-reviewer, 655791295 and 655806770).
- **`ref` is left empty** and `requires_callable` is True on every line, as for `*38`: a file that did not read a site proves nothing
  about the version it defines.
- **`*35` is not added.** CPIC defines it by G at rs12769205 with G at rs3758581, and leaves rs17882687 open. `*2` is open at rs12769205
  here, so an unphased file with one copy of each change fits both `*1/*2` and `*2/*35`, and the matcher then gives no result: on the
  101 people every known `*1/*2` lost its answer (just-dna-lite's lead, 655815755). Narrowing `*2` to one letter was refused, because
  long reads show `*2` without that G (the model-reviewer, 655812469). `*35` therefore waits for a decision of its own, and the
  module's page keeps its warning that `*35` is not read.
- **`*39` shares rs17882687 with `*35`'s open site.** A `*35` carrier with C there and the reference letter at rs17885179 does not fit
  `*39`, which needs both letters, so that person still gets no result rather than a wrong one.
