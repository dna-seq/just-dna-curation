# Dog: curation progress

The curator's order of work for this module, and why that order.

## Next

- **A dog that should read two copies.** E419, the dog on this machine, carries none of these changes, and so
  does the one Collie with an aligned file in the public set. Until a dog that truly carries one reads as
  carrying one, nothing has been shown to work. The raw reads for such dogs exist and need aligning, which is
  not this seat's work; the scout named them.
- **The other two indel rows may have the same alignment fault as the drug row did**: the lead is writing the
  check that finds mis-aligned rows across every module, and its findings for rows of mine come to me.
- **TYRP1 and CBD103** when a position on a build exists for them. The scout has exhausted the routes; the
  module ships as four genes.
- **The three genes above the chromosome limit** (ASIP, MLPH, SOD1) are the first rows added when the wider
  contig set lands upstream. Nothing is drafted for them meanwhile: a row that cannot be checked is not a draft,
  it is a guess.

## Done

- **The requirements are written, 2026-12-24**, against the ladder of `docs/NON_HUMAN_MODULES.md` rather than
  copied from a human module. They say what the module reports, that the breed and the number of dogs go in
  every row, that no frequency word and no score can be supported for this species, that positions come from the
  paper on CanFam3.1, and that the chromosome limit is a limit of the tool rather than a judgement about the
  evidence.
- **The module folder exists** with an empty seed, which is correct here: no dog module has been published by
  anyone, so there is no spec to pull and no panel to freeze.

- **Five rows across four genes, 2026-12-24.** Urate stones (SLC2A9, tier S), the drug-sensitivity deletion
  (ABCB1, tier F), and three changes in PDE6B: the Irish Setter blindness (tier F) and two more at tier B. Every
  position stands on bases the lead read from CanFam3.1, and every row names two papers, one for the evidence
  and one for the position.

  **The drug row is the one to read twice.** Its dose depends on the drug: one copy behaved like none for the
  wormer and the sedative, and one copy was already enough for the cancer drug, so the row says that rather than
  calling one copy a carrier. It was also keyed three bases wrong until the scout checked it against a real
  file; an indel row now takes the spelling a caller writes.

  **Two defaults in this module were human and are not any more:** the build it was scaffolded with, and the
  significance bars. A third, the European-ancestry check answering "unknown" for a dog, is the lead's to fix
  upstream.

- **Test genomes, and how to read them without downloading them (scout, 2026-12-24).**
  - **Dogs, CanFam3.1:** the public variant file of 219 dogs is EVA project PRJEB24066, analysis ERZ483497. It is
    53 GB with a tabix index. Its carriers at our sites: one copy at SLC2A9 in a Black Russian Terrier, a Weimaraner
    and a Chinese indigenous dog. None carries two copies, none carries ABCB1, none carries the PDE6B changes.
  - **Readers:** `tbi_range.py` reads chosen positions from that file by HTTP byte range, because a tabix seek
    fails through the cluster proxy. `bai_range.py` does the same for an indexed BAM, such as the Collie CL013
    (ERR2759436, no copies at ABCB1 or SLC2A9). Both scripts are in the scout's tools folder, outside the clone.
  - **Dogs that should test positive exist only as raw reads:** Dalmatians SRR5161902 and SRR7120157, and Collies
    SRR5190659 to SRR5190663.
  - **Cats, F.catus_Fca126_mat1.0 (the build D44 picks):** one VCF per Russian Blue cat in ENA project PRJEB87525,
    analysis ERZ25073591.
