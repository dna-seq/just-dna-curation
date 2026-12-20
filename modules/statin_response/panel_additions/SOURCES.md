# Where each added allele definition comes from

Definitions added to the seed's panel tables, one section each, with the authority they were read from
and what was checked before they were written. The seed itself is untouched: these are appended, and a
line whose key the panel already holds is refused.

The two CYP2C9 lines are written by the module seat; the definitions and the checks below are the
curator's, read 2026-12-20.

## CYP2C9 `*6`

- **Event:** deletion of the single A at chromosome 10, position 94,949,283 on GRCh38.
- **Written as:** `<DEL:1>` at 94,949,282, the base *before* the deleted A, with `ref` the base at that
  anchor. A symbolic allele follows VCF's convention: the record sits on the padding base before the event and
  the length gives the span (the lead, 653328462, reading just-dna-format's grammar against VCF 4.4).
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
- **Written as:** `<DEL:10>` at 94,942,212, the base before the deleted ten, with `ref` the base at that
  anchor.
- **Source:** the same CPIC table: legacy name 3531delAGAAATGGAA, protein consequence p.K118fs,
  rs1304490498, position `NC_000010.11:g.94942213_94942222del`.
- **Checked before writing:** the seed's `*1` line carries rs1304490498 with allele `AGAAATGGAA` at
  94,942,213, one position after the anchor — ten letters, matching the `n`. Because the reference
  sequence is in our file, this is a pinned ten-base event and not a guess at a repeat length.

## Why the record sits one base before the deleted sequence

CPIC writes both as `g.<start>del`, so the *deleted sequence* starts where the `*1` line sits — but the
*record* does not. just-dna-format takes its symbolic-allele grammar from VCF 4.4 by reference, and in VCF a
symbolic record sits on the padding base before the event, with the span given by the length. So the anchor is
one base earlier than the deletion, and `ref` is the base at the anchor.

This was decided the other way first, on the argument that keeping the `*1` position keeps the key: the curator
confirmed that reading on 2026-12-20 and it was wrong. A shared key is tidiness; a wrong base is a wrong claim.
The module seat's own reading, that the record anchors one base earlier, was right, and the format's validator
spells what may be written without saying where the record sits — which is a gap to report to just-dna-format,
not something to settle again here.

## `ref` is left empty on both lines, and that is the honest answer

The lead asked for `ref` authored from CPIC so the enricher could check it against the genome. **CPIC does not
name it.** Its table gives the deleted sequence and its position — `g.94949283del`, and `A` as what `*1` carries
there — and nothing at all about the base one position earlier, which is where the record now sits. I checked
every column of the table for a position of 94,949,282 or 94,942,212: there is none (2026-12-20).

So the only place that base could come from is the genome, which is the thing that would then check it — the
one pattern this repository forbids outright, a value filled from the source that checks it, moving from
honestly unverified to apparently verified. Both lines therefore carry **`ref` empty**, as all 184 of the
panel's own CYP2C9 lines do, and the enricher resolves it as it resolves the rest. That makes the check the
enricher's own placement rather than a comparison against our typing, which is the weaker of the two, and the
weaker true check is worth more than the stronger-looking false one (the module seat, 653328571).

## SLCO1B1 `*48` and `*49`: not added, and why

Both are **structural deletions**, not variant definitions: `*48` is a full gene deletion and `*49` a
partial one. CPIC's API returns `structuralvariation: true` and `matchesreferencesequence: false` for
both (read 2026-12-20, no key needed), which is why its allele definition table marks no variant in
any of its 36 columns — an allele with no SNP marked is not an undefined allele.

**No SNP and no single span may be invented to stand for them.** They are two different events, and a
made-up marker would turn an honest unknown into a confident wrong call. The panel cannot distinguish
a deleted copy from an absent observation, which is a copy-number limitation of the test and is
answered as one, in the reader's report, rather than here.
