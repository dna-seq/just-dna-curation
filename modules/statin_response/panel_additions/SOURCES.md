# Where each added allele definition comes from

Definitions added to the seed's panel tables, one section each, with the authority they were read from
and what was checked before they were written. The seed itself is untouched: these are appended, and a
line whose key the panel already holds is refused.

The two CYP2C9 lines are written by the module seat; the definitions and the checks below are the
curator's, read 2026-12-20.

## CYP2C9 `*6`

- **Event:** deletion of the single A at chromosome 10, position 94,949,283 on GRCh38.
- **Written as:** an ordinary deletion record at 94,949,282, `ref` `AA` and `allele` `A`: the anchor base
  followed by the deleted one, which is what a variant caller writes. It was first written as the symbolic
  `<DEL:1>`, on the lead's reading of VCF 4.4 in 653328462, where a symbolic record sits on the padding base and
  the length gives the span. That reading of the grammar still holds and we abandoned it anyway, because a
  symbolic record cannot be matched from an ordinary genome file: see the last section of this document.
- **Source:** CPIC's own CYP2C9 allele definition table, the authority the statin guideline cites
  (`CYP2C9_allele_definition_table.xlsx`, cached under the curation cache at `manual/cpic-alleles/`).
  It gives the legacy name 10601delA, the protein consequence p.K273fs, rs9332131, and the position as
  `NC_000010.11:g.94949283del` — GRCh38.p2, the same build the module's tables use.
- **Checked before writing:** the seed's `*1` line carries rs9332131 with allele `A` at exactly
  94,949,283 — one position *after* the anchor — so the deleted base is one letter long. The check that
  needs no genome and no network: **`n` equals the length of the `*1` allele at the position after the
  anchor**. A wrong length or a wrong anchor fails it, because no `*1` line sits one base along.

## CYP2C9 `*25`

- **Event:** deletion of AGAAATGGAA at chromosome 10, positions 94,942,213 to 94,942,222 on GRCh38.
- **Written as:** an ordinary deletion record at 94,942,212, `ref` `AAGAAATGGAA` and `allele` `A`: the anchor
  base followed by the ten deleted ones.
- **Source:** the same CPIC table: legacy name 3531delAGAAATGGAA, protein consequence p.K118fs,
  rs1304490498, position `NC_000010.11:g.94942213_94942222del`.
- **Checked before writing:** the seed's `*1` line carries rs1304490498 with allele `AGAAATGGAA` at
  94,942,213, one position after the anchor — ten letters, matching the `n`. Because the reference
  sequence is in our file, this is a pinned ten-base event and not a guess at a repeat length.

## Why the record sits one base before the deleted sequence

CPIC writes both as `g.<start>del`, so the *deleted sequence* starts where the `*1` line sits — but the
*record* does not. A deletion record, symbolic or literal, sits on the padding base before the event: the
symbolic form gives the span as a length, and the literal form, which is what these two lines now carry, spells
the anchor base and the deleted bases into `ref` and the anchor base alone into `allele`. Either way the anchor
is one base earlier than the deletion, which is the part that has not changed.

This was decided the other way first, on the argument that keeping the `*1` position keeps the key: the curator
confirmed that reading on 2026-12-20 and it was wrong. A shared key is tidiness; a wrong base is a wrong claim.
The module seat's own reading, that the record anchors one base earlier, was right, and the format's validator
spells what may be written without saying where the record sits — which is a gap to report to just-dna-format,
not something to settle again here.

## `*25`: held on a spelling, then settled by PharmVar's own record

`*6` is clean. Ensembl places rs9332131 at 94,949,282-94,949,283 with `AA/A`, which is the anchored form
already: the anchor base at 94,949,282 is `A` and the deleted base is the A at 94,949,283, the same event CPIC
writes as `g.94949283del`. Its `ref` is authored as `A` from Ensembl (the module seat, 653328908).

**What that check is worth, said exactly.** The enricher's `reference_allele` check is witnessed by a FASTA and
by seqrepo, never by Ensembl (the lead read `verification.py`, 653329391), so authoring from Ensembl and
checking against the sequence really is two artifacts and not one talking to itself. The limit is provenance
rather than plumbing: Ensembl's reference allele at a position *is* the GRCh38 base, so agreement cannot tell
us the assembly is right there — it tells us **we transcribed the right base at the right position**, which is
where our mistakes actually live. A wrong anchor or a mistyped letter fails it. That is why the cell is filled
rather than blank, and the file claims that much and not more.

`*25` is not clean. Ensembl places rs1304490498 at **94,942,206-94,942,222**, `AATGGAAAGAAATGGAA/AATGGAA`:
the same ten-base deletion, left-aligned inside a repeat, where CPIC writes `g.94942213_94942222del`. Both
spellings describe one event; they disagree on where it starts, and on which ten letters are the deleted ones.

**The panel's own `*1` line does not settle it.** That line puts `AGAAATGGAA` at 94,942,213 because that is
where the panel chose to write the sequence, which is a convention of the panel and not evidence about what a
caller will see. A genome file is left-aligned by convention, so a consumer could meet the same deletion at
94,942,205 with different letters. Neither CPIC's table nor PharmVar's page says which spelling a caller must
match.

So `*25` waited on the condition the model-reviewer set for both of these (653235999): the normalised genomic
representation is confirmed before either is used in a call.

### `*25` is written, 2026-12-22, and what settled it

PharmVar publishes the allele as a genomic record of its own, which nobody here had read. Release 6.2.30's
GRCh38 file for this allele (`CYP2C9_25.vcf`, cached under `manual/pharmvar/`) reads
`chr10  94942212  rs1304490498  AAGAAATGGAA  A`. That is the anchored form: the record sits at 94,942,212,
the anchor base is `A`, and ten letters go. It is the same frame CPIC writes in words, from a second authority
that states the anchor and the anchor base outright, so the line is written as
`<DEL:10>` at 94,942,212 with `ref` `A`, and `ref` comes from PharmVar rather than from the genome that
checks it. PharmVar's record for `*6` agrees with the line already here, `chr10  94949282  rs9332131  AA  A`.

**The ambiguity has not gone away, and the line does not pretend it has.** Both authorities place the event in
one frame; a caller that normalises a genome the usual way, by sliding a deletion as far left as the sequence
allows, spells the same ten bases from 94,942,205. A file spelled that way will not match this line. That is
the normaliser's question, exactly as the paragraphs above say, and whoever answers it should read this line
as the authorities' frame rather than as a claim about every caller. Flagged to the lead and the
model-reviewer when the line went in.

## `ref` is left empty where it cannot be authored

The lead asked for `ref` authored from CPIC so the enricher could check it against the genome. **CPIC does not
name it**, and where no other independent source does either, the field is left empty rather than filled from
the checker. (For `*6` Ensembl does name it, independently of the FASTA the enricher reads, so that one line
carries `ref` `A`.) Its table gives the deleted sequence and its position — `g.94949283del`, and `A` as what `*1` carries
there — and nothing at all about the base one position earlier, which is where the record now sits. I checked
every column of the table for a position of 94,949,282 or 94,942,212: there is none (2026-12-20).

So the only place that base could come from is the genome, which is the thing that would then check it — the
one pattern this repository forbids outright, a value filled from the source that checks it, moving from
honestly unverified to apparently verified.

**Both lines now carry `ref` after all, and from neither CPIC nor the genome.** `*6` takes `A` from Ensembl, as
the paragraph above says, and `*25` takes `A` from PharmVar's own GRCh38 record, read 2026-12-22. Where no such
source states the anchor base, the cell stays empty as all 184 of the panel's own CYP2C9 lines do, and the enricher resolves it as it resolves the rest. That makes the check the
enricher's own placement rather than a comparison against our typing, which is the weaker of the two, and the
weaker true check is worth more than the stronger-looking false one (the module seat, 653328571).

## SLCO1B1 `*48` and `*49`: not added, and why

Both are **structural deletions**, not variant definitions: `*48` is a full gene deletion and `*49` a
partial one. CPIC's API returns `structuralvariation: true` and `matchesreferencesequence: false` for
both (read 2026-12-20, no key needed), which is why its allele definition table marks no variant in
any of its 36 columns — an allele with no SNP marked is not an undefined allele.

**PharmVar's own files agree, checked 2026-12-22.** Its release 6.2.30 archive for this gene carries a GRCh38
record for each allele it defines by sequence, and there is none for `*48` or `*49` — as there is none for
CYP2D6 `*5`, the whole-gene deletion, which is the same kind of event. Two authorities now say the same thing,
from different directions: these are not alleles anyone forgot to define.

**No SNP and no single span may be invented to stand for them.** They are two different events, and a
made-up marker would turn an honest unknown into a confident wrong call. The panel cannot distinguish
a deleted copy from an absent observation, which is a copy-number limitation of the test and is
answered as one, in the reader's report, rather than here.

## The symbolic form does not rescue `*48` and `*49`, checked 2026-12-23

The lead asked whether a symbolic structural allele, the `<DEL:1500>` the format's own description gives as an
example, lets these two be written after all. It does not, and here is what was read before saying so.

- **CPIC holds no coordinates for either.** Its definition records say `structuralvariation: true`,
  `matchesreferencesequence: false`, `pharmvarid: null`, and its table of positions for an allele definition is
  empty for both (`allele_location_value`, read 2026-12-23). There is nothing to anchor a line on.
- **PharmVar holds no record for either**, as release 6.2.30's files show, the same as for CYP2D6 `*5`.
- **The one paper behind them gives uncertain breakpoints on an old assembly.** CPIC cites a single study of
  eight families with Rotor syndrome (PMID 22232210, evidence strength "Limited"). Its own table footnote writes
  the larger event as `g.(20898911)_(21303509)del(CA)ins` and the smaller as `g.(20927077)_(20934292)del(N205)ins`
  on NCBI36/hg18. The brackets are the standard way of saying the breakpoints are not known exactly, the text
  calls the first "approximately 405-kb", and both are deletions *with an insertion at the join*, which a
  `<DEL:n>` cannot say.
- **The larger event is wider than the gene.** The paper describes it as removing SLCO1B3 and the LST-3TM12
  pseudogene as well as SLCO1B1, so a line on an SLCO1B1 haplotype would be describing something bigger than the
  gene it sits under.
- **Which allele is which is not stated cleanly.** CPIC's record for `*49` reads "SLCO1B1*48 is assigned no
  function due to evidence supporting a partial gene deletion": its own text names the other allele. Mapping the
  two names onto the paper's haplotypes would be our inference, not either source's statement.

So writing a span would mean lifting uncertain 2012 coordinates to the current assembly ourselves and rounding
away the insertion, which is inventing precision to make an export pass. The two stay declared rather than
written, and the limitation keeps its place in the reader's report: this panel cannot tell a deleted copy from
an unobserved one.

What would change the answer: a published record that gives exact breakpoints on GRCh38 for either allele, from
CPIC, PharmVar or a study large enough to replace a single family series.

## CYP2C9 reference bases, filled into `fills/haplotypes.csv` (2026-12-21)

**184 fill lines over 88 sites**, one per CYP2C9 line the panel wrote, each carrying only `ref` — a cell the
panel left empty on every one of its own lines. A fill never restates or overrides a value the panel gave; the
export refuses one whose target cell is non-empty, and these were all verified empty before the file was
written.

- **Where the value comes from:** CPIC's own reference-allele line for that gene at that site. The reference
  allele is defined as the one carrying no variants, so the base it holds at a defining site *is* the reference
  base. CPIC states it; we did not derive it.
- **Independently checked, 88 of 88, no disagreement:** a fresh `draft_from_cpic` for CYP2C9 on just-dna-format
  and just-dna-compiler 0.12.1, drafted 2026-12-21 into a scratch directory outside this repository, writes a
  reference-allele line at all 88 sites, and its bases agree with the panel's at every one. No site carries a
  second allele sharing that base, so there is no ambiguity about which base is reference.
- **Why this is two sources and not one talking to itself:** CPIC states the base; `enrich_module` checks the
  filled column against GRCh38, witnessed by a FASTA and by seqrepo, never by the table it came from. Filling
  `ref` from the genome would have been the forbidden shape — a value filled from the source that checks it.
  Filling it from CPIC and letting the genome disagree is the permitted one, and a disagreement anywhere is a
  finding that stops a publish rather than a cell to correct.
- **What is deliberately not filled:** the two deletion anchors of `*6` and `*25`, at 94,949,282 and
  94,942,212. No reference-allele line sits at either position — the anchor is one base before the event — so
  CPIC names no base there and the section above still holds: those stay empty rather than filled from the
  checker.
- **One site to read with care:** 94,942,213 carries a ten-base value, `AGAAATGGAA`, and it is the contested
  `*25` site. The fill restates the panel's own line there and decides nothing about `*25`, whose
  left-alignment against Ensembl's 94,942,206–94,942,222 spelling is still open and still held.

**What this does not claim.** It does not claim that filling the column makes the panel placeable. The placeable
count — `1 of 92 alleles, reaching 1 pair` on the committed spec — depends on the caller as well as the column,
and the number will be read from a real run rather than predicted here.

## SLCO1B1 reference bases, filled into `fills/haplotypes.csv` (2026-12-22)

**118 fill lines over 35 sites**, one per SLCO1B1 line the panel wrote, each carrying only `ref`. The column was
empty on every one of them, which is why a whole genome came back as unknown for this gene: a plain VCF lists
only the places where a person differs from the reference, so a person ordinary at all 35 sites has none of them
in their file, and without a reference base in our table a caller cannot tell "matches the reference" from
"nothing is known".

- **Where the value comes from:** the panel's own reference haplotype. `*1` is the allele defined as carrying no
  variants, so the base its line holds at a defining site is the reference base, and the panel states it at all
  35. Nothing is derived by us.
- **What checks it:** the genome, through the enricher and `curate check alleles`, which read GRCh38 and never
  the table the value came from. A disagreement there is a finding that stops a publish, not a cell to correct.
- **One thing said plainly, because it bears on the rule above.** Before writing these lines, the GRCh38
  assembly sequence was read at all 35 positions through Ensembl's REST service, and it agrees with the panel at
  every one. That read is not the source of any value written here: each `ref` is the panel's own `*1` base, and
  the file would carry it unchanged had the assembly disagreed. A disagreement would have been reported rather
  than resolved in favour of either side.
- **Nothing else is filled.** No SLCO1B1 line carries a deletion anchor, so the empty-anchor case of the CYP2C9
  section above does not arise here.

**What this does not claim.** A reference base makes absence readable; it does not make absence safe. A position
missing from a VCF is also what a stretch that was never callable looks like, and only coverage tells the two
apart. Whatever a report says about this gene has to say which of the two it is assuming.

## SLCO1B1 callability, filled into `fills/haplotypes.csv` (2026-12-22)

**118 fill lines, all 35 sites, `requires_callable` set to False**, which records the claim that a position with
no call is read as the reference base. The column was empty on every SLCO1B1 line, and empty says nothing either
way: a consumer told nothing can only withhold the result, which is why a whole genome came back with this gene's
function unknown.

- **Where the claim comes from:** CPIC's own allele definition table for SLCO1B1, the authority the statin
  guideline cites. Its caveat for the whole table states the assumption plainly: a "wild-type" call rests on a
  test that interrogates only the known sites of functional variation, and a new, previously undiscovered site
  "may confer loss-of-function in an individual, and thus lead to the rare possibility of a non-functional allele
  being erroneously called as wild-type". That is the star-allele system reading an uninterrogated position as
  reference, with its own warning attached, and False is how our format records it.
- **Why all 35 and not a subset:** the caveat is stated once for the table rather than per position, and every
  one of the 35 sites is a single-base substitution whose reference base is the assembly's. No site here is a
  deletion, an insertion or a repeat, which are the shapes where absence and no coverage are genuinely different
  questions. Had one been, it would have stayed empty and been named here.
- **CYP2C9 is untouched.** Its 184 lines carry True, a stronger claim that a position must be proven callable,
  and two of its sites are deletions, where that claim is the right one. Nothing in this section weakens it.

**What a reader must be told.** False does not make absence safe. A position missing from a file is also what a
stretch that was never sequenced looks like. The report says which it is assuming, in these words: your file
lists no difference here, so we read this as the ordinary result.

## CYP2C9 callability: a value of ours that the freeze made look like the panel's (2026-12-23)

**What was wrong.** From 20 December to tonight, all 184 CYP2C9 haplotype lines in `seed/haplotypes.csv` carried
`requires_callable: True`, the claim that a position must be proven callable before an absent call may be read as
the reference base. That claim locked 92 of the gene's 93 alleles: the module placed one.

**Where it came from, and it was not CPIC.** The pull that brought this module in, commit `7627050e`, carries the
column **empty on all 302 lines**, CYP2C9 included. The True arrives in `0a6b765f`, where a seat of ours restored
CYP2C9's tables and froze them into the seed. Its changelog line states the True as a fact and names no source
for it. Nobody downstream could tell that claim from the panel's own, because the freeze gave it the panel's
authority.

**What was done, under D29.** The seed's CYP2C9 lines are restored to exactly what `7627050e` shipped, verified
by comparing the whole file against that commit: it is now identical to the pull, byte for byte. The claim then
goes back where our claims belong, in `fills/haplotypes.csv`:

- **False at the 87 single-base sites**, because CPIC's own CYP2C9 allele definition table carries the same
  caveat as its SLCO1B1 one: a "wild-type" call rests on a test that interrogates only the known sites of
  functional variation, and an undiscovered site may make a non-functional allele look wild-type. That is the
  star-allele system reading an uninterrogated position as reference.
- **True at 94942213**, the one site carrying a ten-base value and the contested `*25` site. Absence of a call
  and absence of a deletion are not the same question, which is what the flag exists to say.
- The two deletion anchors in `panel_additions/haplotypes.csv` keep their own True and are untouched.

**The rule this followed.** Each value is False because CPIC's caveat holds at that position, never because it
unlocks an allele. Where the caveat and the gain ever point different ways, the caveat wins and the allele stays
locked.

## SLCO1B1 `*48` and `*49`: the other side of this file

These two are not additions and never will be. They are recorded in `UNDEFINABLE.csv` beside this file, which
answers the opposite question: `SOURCES.md` says where a definition we added came from, and that file says why a
definition can never be added. The reason word for both is `structural_variant`, and the module's rows for the
pairs that name them are kept rather than dropped.

**What was read, and by whom.** The module seat reached PharmVar's pages through a browser and reported both as
gene deletions (654276831). The curator then checked it from two directions on 2026-12-23, without a key and
without that report in hand:

- **The panel's own authority.** CPIC's allele definition records for both carry `structuralvariation: true` and
  `matchesreferencesequence: false`, and its allele records give the finding sentence in each case. Both responses
  are cached under the curation cache at `manual/pharmvar-slco1b1/`.
- **PharmVar's own distribution.** The current SLCO1B1 download, version 6.2.30, holds sequence files for 45
  alleles. It jumps from `*47` to `*50`: neither of these two is in it, on either genome build. An allele PharmVar
  does not ship a sequence for is an allele nobody can define by position, which is the claim we need and is
  stronger than a sentence on a page.

**One honest wrinkle.** CPIC's record for `*49` states "SLCO1B1\*48 is assigned no function due to evidence
supporting a partial gene deletion (22232210)". The sentence opens with the `*48` name although the record's own
name field reads `*49`. That is a slip in CPIC's text, not a second record for `*48`: the two records carry
different identifiers and different definitions, and the partial deletion belongs to `*49` in the guideline. It is
quoted as it stands in `UNDEFINABLE.csv`, with the slip named, because correcting a source quietly is how a quote
stops being one.

**Why this is not a hole in our work.** A copy-number event has no base to list, so no line added here could define
either allele, and a marker invented to stand for one would turn an honest unknown into a confident wrong call. The
answer is the reader sentence in this module's `REQUIREMENTS.md`, which says the result is undetermined rather than
normal.


## Why these two stopped being symbolic records (2026-12-23)

Both were first written as symbolic records, `<DEL:1>` and `<DEL:10>`, on the reading of VCF 4.4 that the lead
and the curator settled in 653328462. That reading is not wrong, and it made the rows unreachable: a symbolic
record cannot be confirmed from an ordinary genome file, so a reader carrying `*6` would never have been told
so. just-dna-lite's lead pointed out that a caller writes a one-base deletion as an ordinary record, and the
module seat brought the choice back here rather than changing a convention that was written down (654342981).

**The call: both lines go literal, so the table keeps one convention rather than two.** A ten-base deletion is
written the same ordinary way as a one-base one, so there is no reason to split them.

**The anchor bases were verified before they were written, from a source our checks do not read.** `curate
check alleles` reads Ensembl, so filling these from Ensembl would fill a value from the source that checks it.
The UCSC sequence service, on GRCh38, answers `AA` for chromosome 10 at 94,949,282 to 94,949,283 and
`AAGAAATGGAAG` at 94,942,212 to 94,942,223, read 2026-12-23. The ten bases after the second anchor are
`AGAAATGGAA`, which is CPIC's own deleted string for `*25`, letter for letter, so the position and the sequence
confirm each other.

**The check that needs no genome and no network still holds**, in a new form: the length of `ref` minus one
equals the length of the `*1` line's allele at the position after the anchor. One for `*6`, ten for `*25`. A
wrong anchor or a wrong length fails it, as before.

## The ambiguity sweep, 2026-12-24: two of this module's haplotypes drop a position CPIC leaves open

The sweep itself, its method and its whole table are recorded once, in `modules/drug_response/panel_additions/SOURCES.md`,
because the fault spans both panel modules and was found in the other one. This module's share of it:

| Gene | Allele | Ambiguous positions in CPIC's definition | Absent from our copy | The positions |
|---|---|---|---|---|
| SLCO1B1 | `*45` | 2 | 2 | rs2306283, rs4149056 |
| CYP2C9 | `*36` | 1 | 1 | rs28371686 |

`*45` is the one to watch: one of its two open sites is rs4149056, the SLCO1B1 variant this module reports in
production and the one the guideline turns on. CPIC writes an ambiguity code there for `*45`, meaning either base
is consistent with that haplotype, while our copy carries no line for it — and a consumer that reads a missing
line as "the reference base is required" will refuse `*45` to some people who have it. Whether it does read it
that way is the toolchain question the lead is filing; nothing in this module's own rows is wrong.

## SLCO1B1 `*45`: the two open sites written out, 2026-12-24

The sweep above found that CPIC defines `*45` with an ambiguity code at two positions our copy did not carry, and
that our table has no way to write "either base here". The lead then found that it does, by a route the table
already allows: the key is the haplotype, the position and the allele together, so **two lines for one haplotype
at one position, one per base, are distinct lines rather than duplicates**, and that is "either" spelled in
letters the format accepts (RM45; `just-dna-format` 0.13 refuses the ambiguity codes themselves, and
just-dna-lite's caller folds the pair back into "either" as of its 41688ae).

Appended here, from CPIC's allele definition tables read 2026-12-24
(`allele_definition`, `allele_location_value` and `sequence_location`, joined on the location id):

| Site | CPIC's code | Means | Lines written |
|---|---|---|---|
| rs2306283, 12:21176804 (35230A>G) | `R` | A or G | one for A, one for G |
| rs4149056, 12:21178615 (37041T>C) | `Y` | C or T | one for T, one for C |

rs4149056 is the variant this module reports in production and the one the guideline turns on, which is why
`*45` was taken first of the eight. `curate export statin_response` appends the four lines and names them,
`check rows` exits 0, and each line is parsed by just-dna-format 0.13.0. The two rule failures `check alleles`
still reports are the frozen seed's own reverse-strand spellings for CYP2C9 `*23` and `*38`, which predate this
and are not touched by it.

## CYP2C9 `*36`: either letter at rs28371686, 2026-12-25

- **Why:** CPIC's definition of `*36` leaves rs28371686 open (C or G), and our copy carried no line for it, so the
  site was read as C. Measured with just-dna-lite's caller on this module's tables: two copies of G at rs114071557
  with one G at rs28371686 gave no result at all.
- **Written as:** two lines for `*36` at rs28371686, one with C and one with G, as drug_response's additions
  already have them and as SLCO1B1 `*45` is written above.
- **Source:** CPIC's allele definition table for CYP2C9, read 2026-12-24 (the sweep recorded in drug_response's
  `panel_additions/SOURCES.md`).

## The reference letter on the six open-site lines, 2026-12-26

The four `*45` lines and the two `*36` lines above were appended with `ref` and `requires_callable` empty, while every
other line of the panel at the same three places has both. They now carry the same values as those lines.

| Site | `ref` | Read from |
|---|---|---|
| rs2306283, 12:21176804 | A | the panel's own `*1` line for SLCO1B1 |
| rs4149056, 12:21178615 | T | the panel's own `*1` line for SLCO1B1 |
| rs28371686, 10:94981301 | C | the panel's own `*1` line for CYP2C9 |

`requires_callable` is `False`, as on the `*1` line at each place. The panel states the letter and the enrichment checks
it against the genome, which is a different source.
