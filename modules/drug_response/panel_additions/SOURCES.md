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
