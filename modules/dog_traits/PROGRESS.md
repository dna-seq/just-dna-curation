# Dog: curation progress

The curator's order of work for this module, and why that order.

## Next

- **A dog that should read two copies.** E419, the dog on this machine, carries none of these changes, and so
  does the one Collie with an aligned file in the public set. Until a dog that truly carries one reads as
  carrying one, nothing has been shown to work. The raw reads for such dogs exist and need aligning, which is
  not this seat's work; the scout named them.
- **Read the coat rows on a real dog.** The scout found carriers of all five changes in public genomes, so unlike the
  blindness rows these can be tested on dogs that truly carry them. That run is the module seat's and just-dna-lite's.
- **Two more brown changes in TYRP1 wait for their papers**, Y185ter (pmid-30109695) and F342C (pmid-31468558), and so
  does a third in Siberian Huskies (pmid-33421162), which has no position yet. Only the titles have been seen. Tried
  2026-12-25: `curate fetch` (no text), the literature tools (no open copy), a headless browser (the publisher's
  robot check, not passed). A person with library access is asked in the dog_traits topic.
- **The rest of the survey's list.** `scout/leads/rm48-dog-candidates.tsv` names 87 changes for which the survey found a dog
  with two copies. Thirteen have rows now. Next by the number of such dogs: PNPLA1 (scaly skin; three letters exchanged for
  eight, so its spelling needs care), VWF (bleeding; the paper listed is about a test method, so the paper that found the change
  is wanted first), KLKB1, CAT and AMHR2.
- **NIPAL4 (scaly skin of American Bulldogs) is one change listed at two places, and one of them is wrong.** The paper
  (pmid-28122049) prints the deletion at 4:52737379 in its abstract and at 4:52737279 in its text. The deleted letter is a C of
  the gene, a G on the forward strand: CanFam3.1 has a G at 52737279 and a T at 52737379. So the text is right, and the row is
  4:52737277 TG>T, the leftmost spelling. The survey and one line of the scout's table (`AT>A`) follow the abstract. All 40
  sick Bulldogs had two copies, which makes it the strongest of the next batch.
- **Places read on CanFam3.1 for the next batch, 2026-12-29:** VWF, KLKB1, CAT, TUBB1, COL11A2 and ENAM's P239L give the change
  their paper prints. AMHR2 falls on an arginine that a T turns into a stop, 21 letters later than the paper counts.
  CUBN, SLC4A3, PNPLA1, NIPAL4 and ENAM's deletion were translated and stop the protein where their papers say; CUBN and SLC4A3
  only count from another first letter. SLC37A2 is a splice change, silent in the protein, and falls in exon 15 as printed.
- **SOD1 is written; ASIP and MLPH, the other two genes once above the chromosome limit, are not.** The installed library
  names all 38 dog chromosomes, so nothing blocks them. They are coat colours and come after the illnesses.
- **The README needs a heritability line for each of the eight new sections** (the module seat's; wording sent).

## Done

- **Ten illness rows, 2026-12-29**, which makes twenty rows. Tier F: ABCA4, ADAMTS17, ARSG, F7. Tier S: SOD1, PRCD, BEST1.
  Tier A: DNM1, NECAP1, MTBP. Each count of dogs was read from the survey's own table, and each place gives the change its
  paper prints when the gene is translated on CanFam3.1. Four first papers that `curate fetch` served as abstracts were read
  whole on PMC through the headless browser. DNM1, ADAMTS17 and F7 rest on abstracts.
  - SOD1 is a risk and not a diagnosis: 148 of 437 dogs without the illness had two copies too.
  - MTBP marks one copy as a risk as well, and travels in step with a duplication that may be the real cause.
  - NECAP1 rests on one litter.
  - None of the ten has been run on a real dog.

- **Five coat rows, 2026-12-25**, which makes ten rows across six genes. Brown is three changes in TYRP1 (tier A),
  solid black is CBD103 (tier F) and red to yellow is MC1R (tier S). Each position was checked by translating the
  gene on CanFam3.1, and each gives the change its paper prints. The indel rows are all in the spelling a caller
  writes (`check indels`, exit 0). The three primary papers are held as abstracts only, so no breed is named for
  the brown rows and no number of dogs for the solid-black row; the rows say so to the reader.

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
