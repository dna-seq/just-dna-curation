# Where each added allele definition comes from

Definitions added to the seed's panel tables, one section each, with the authority they were read from
and what was checked before they were written. The seed itself is untouched: these are appended, and a
line whose key the panel already holds is refused.

The two CYP2C9 lines are written by the module seat; the definitions and the checks below are the
curator's, read 2026-12-20.

## CYP2C9 `*6`

- **Event:** deletion of the single A at chromosome 10, position 94,949,283 on GRCh38.
- **Written as:** `<DEL:1>` at that position, keeping the key the `*1` line already uses there.
- **Source:** CPIC's own CYP2C9 allele definition table, the authority the statin guideline cites
  (`CYP2C9_allele_definition_table.xlsx`, cached under the curation cache at `manual/cpic-alleles/`).
  It gives the legacy name 10601delA, the protein consequence p.K273fs, rs9332131, and the position as
  `NC_000010.11:g.94949283del` — GRCh38.p2, the same build the module's tables use.
- **Checked before writing:** the seed's `*1` line carries rs9332131 with allele `A` at exactly
  94,949,283, so the anchor is in our own file and the deleted base is one letter long. The `n` in
  `<DEL:1>` equals the length of that `*1` allele, which is the check that needs no genome and no
  network: a wrong length or a wrong position fails it, because no `*1` line would sit there.

## CYP2C9 `*25`

- **Event:** deletion of AGAAATGGAA at chromosome 10, positions 94,942,213 to 94,942,222 on GRCh38.
- **Written as:** `<DEL:10>` at 94,942,213, the position the `*1` line already uses.
- **Source:** the same CPIC table: legacy name 3531delAGAAATGGAA, protein consequence p.K118fs,
  rs1304490498, position `NC_000010.11:g.94942213_94942222del`.
- **Checked before writing:** the seed's `*1` line carries rs1304490498 with allele `AGAAATGGAA` at
  94,942,213 — ten letters, matching the `n`. Because the reference sequence is in our file, this is a
  pinned ten-base event and not a guess at a repeat length.

## Why the deletion begins at the `*1` position and not one base before it

CPIC writes both as `g.<start>del`, so the deleted sequence starts where the `*1` line sits. A
VCF-style anchor one base earlier would move each site off the `*1` key, and a consumer matching per
site would see two sites where the gene has one. The symbolic form keeps the key.

## SLCO1B1 `*48` and `*49`: not added, and why

Both are **structural deletions**, not variant definitions: `*48` is a full gene deletion and `*49` a
partial one. CPIC's API returns `structuralvariation: true` and `matchesreferencesequence: false` for
both (read 2026-12-20, no key needed), which is why its allele definition table marks no variant in
any of its 36 columns — an allele with no SNP marked is not an undefined allele.

**No SNP and no single span may be invented to stand for them.** They are two different events, and a
made-up marker would turn an honest unknown into a confident wrong call. The panel cannot distinguish
a deleted copy from an absent observation, which is a copy-number limitation of the test and is
answered as one, in the reader's report, rather than here.
