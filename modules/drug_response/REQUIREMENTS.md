# Drug response: requirements

Drafted by the curator seat (2026-12-20) from the twelve ClawBio panels on the test registry, the lead's brief (652996569)
and the model-reviewer's plan review (652996398), for the person to correct. Anton, 20 December: "can you put them under
curation and have a topic on them ... It is ok to fork them with other name". Statins stay in `statin_response`;
SLCO1B1 is not curated here. Until the person says otherwise, the defaults below are in force.

## What the module reports

How a reader's inherited differences change what a named medicine does to them: how fast it is broken down, whether a usual
dose is likely to be too much or too little, and what that means to discuss with the prescriber. Each gene and drug is its
own answer. Nothing is added up across drugs, and nothing here tells anyone to start, stop or change a medicine.

First release: **clopidogrel and CYP2C19**, one question answered whole, rather than twelve genes answered thinly
(model-reviewer 652996398). Then, in the order each adds most: CYP2D6 (codeine, tamoxifen, antidepressants), CYP2C9 with
VKORC1 (warfarin), TPMT and NUDT15 (thiopurines), DPYD (fluorouracil), CYP3A5 (tacrolimus).

## What counts as evidence

Two different things, never merged (model-reviewer 653037410):

- **A prescribing recommendation** comes from a CPIC guideline and is read *by indication*: CPIC's clopidogrel advice
  differs by indication, and the row says which it read. For clopidogrel, CPIC Table 2 (2022 guideline) gives its
  recommendation for **acute coronary syndrome OR percutaneous coronary intervention** — either one suffices, so acute
  coronary syndrome without an intervention and an elective intervention without acute coronary syndrome both fall under
  it; requiring both would be wrong (model-reviewer 653038221). The panel's clopidogrel table holds three clinical
  contexts: that one, other cardiovascular use (neither acute coronary syndrome nor intervention) and neurovascular use.
  **No recommendation belongs to an allele pair within a context, never to a whole indication** (model-reviewer 653038904):
  ten imported diplotype-indication rows across the latter two contexts carry no recommendation (eight in other
  cardiovascular use, two in neurovascular use), while those same two contexts carry twenty rows that do have one (seven
  and thirteen). A row with no recommendation says exactly that, rather than carrying another row's advice across, and
  those ten stand unless a dated later source supersedes them. Each row names the guideline, its clinical context and the
  date of the version read.
- **An association evidence level** is ClinPGx's (PharmGKB) rating of how well a genotype-drug association is supported
  (1A, 1B, 2A, 2B). It says the association is well evidenced; it is **not** prescribing advice. A level 1B annotation on
  its own never licenses a recommendation sentence in a row.
- **Research**: a published finding with neither of the above. Shown in its own group, said plainly to be research only.
- **Conflicting claims** between sources are resolved against the guideline and dated, or the row is not written
  (model-reviewer 652996398).
- **Two-gene advice is not stated** unless a table can hold it: CPIC keys some advice on two genes at once. Where it does,
  the module says the guideline uses both and names them, rather than giving a one-gene answer that reads like the full one.

## What the module must never say

- **A limited panel never proves a normal gene.** Two counts that are not the same (model-reviewer 653046163): the
  imported panel README names **four scope SNPs**, while `haplotypes.csv` defines its alleles over **five distinct
  sites** — the four (rs4244285 for *2, rs4986893 for *3, rs28399504 for *4, rs12248560 for *17) plus rs3758581 G,
  which PharmVar's *1 definition carries and which *3, *4 and *17 also require here.
  The alleles this panel can call are therefore **\*1, \*2, \*3, \*4 and \*17, and no others**; every other CYP2C19
  allele is invisible to it, including the rare no-function ones CPIC names (\*5 to \*8 among them), one of which,
  \*8, the guideline cites by name in its stroke evidence.
  Since 2026-12-25 the panel can also call **\*38**, the version that matches the reference sequence (A at rs3758581), added from
  CPIC (`panel_additions/SOURCES.md`): the same five sites, six alleles.
  A *1/*1 call from it means no tested change was found, not that the gene works normally. Every such result says so in
  those words. The same holds for every gene here (the rule `statin_response` already follows for SLCO1B1).
- **A gene the file did not read is unknown**, never normal and never omitted silently.
- **No personal advice on an unknown or ambiguous result**: what to discuss with a prescriber, never what to do.
- **No duplicate answer.** A row is written only after its drug, clinical context and claim are compared with production
  `just-dna-seq/pharmgkb` 1.0.3; the comparison goes in the row's reason. A shared gene alone is not a duplicate
  (model-reviewer 653019459).

## Seed list

The twelve panels under `panels/<gene>/`, pulled 2026-12-20: eight with star-allele tables (CYP2D6, CYP2C19, CYP2C9, CYP3A5,
TPMT, CYP2B6, UGT1A1, NUDT15) and four with ClinPGx variant rows only (MTHFR, DPYD, VKORC1, CYP1A2); four of the eight carry
both. None carries studies, so every citation is read and quoted here.

## Decisions left to the module's author

1. **Scope of the first release.** Default: clopidogrel and CYP2C19 alone, published once it is right, the rest following as
   patches. Against it: a reader opening the module sees one drug and may think the others are missing rather than coming.
2. **The four variant-only panels (MTHFR, DPYD, VKORC1, CYP1A2).** Default: curated here only where a row says something
   production `pharmgkb` does not, decided per gene and written down. Against it: a reader may find the same gene answered
   in two modules with different wording, even where the claims agree.
3. **MTHFR.** Deferred (model-reviewer 653037410): not in the first release. When it is taken up, each drug claim on its
   panel is judged on its own evidence; no blanket negative is written over the gene. Against deferring: a reader holding
   an MTHFR result from elsewhere gets no answer from us meanwhile.
4. **Acceptance cases before production** (model-reviewer 652996398, 653037410, 653046163): four independent control
   inputs. One of them is a genome missing rs3758581 with the other four sites called: the module reports which calls
   the resolver still supports and leaves an ambiguous one unknown, never guessing *1. The other three are one
   fully resolved call, one partial panel, one ambiguous two-copy result, each rendered and read. Anton's and Livia's
   genomes are read as they are: neither is expected to show all three states, since they are mutually exclusive.
   The release stops when the three indications, the allele coverage, the overlap with production `pharmgkb` and all
   four controls pass, and both genome reports read clearly.

## The five sites the CYP2C19 panel reads, and what each acceptance case must show

Written 2026-12-20 by the curator, so the four control inputs of decision 4 can be built and read without anyone
inventing a genotype. The sites are the panel's `haplotypes.csv`; each position, reference base and frequency below
was read from the variant's own Ensembl record on the GRCh38 forward strand, not from the panel, and the two agree.

| Site | GRCh38 chr10 | Reference | The allele the panel reads | Haplotypes that need it |
|---|---|---|---|---|
| rs3758581 | 94,842,866 | A | G | `*1`, `*17`, `*3`, `*4` |
| rs12248560 | 94,761,900 | C | T | `*17` |
| rs4244285 | 94,781,859 | G | A | `*2` |
| rs4986893 | 94,780,653 | G | A | `*3` |
| rs28399504 | 94,762,706 | A | G | `*4` |

**rs3758581 is a reference-minor site, and four of the five haplotypes rest on it.** GRCh38 carries A there, while the
G the panel reads is the common allele: 0.931 in 1000 Genomes Europeans and 0.952 across all of them (Ensembl, read
2026-12-20). Two opposite mistakes follow from that, and a control has to rule out both:

- Reading an absent call as the reference base denies `*1`, `*17`, `*3` and `*4` to the roughly nine in ten
  chromosomes that carry G, and hands almost everyone a result built from `*2` alone or no result at all.
- Reading an absent call as G guesses `*1`, which decision 4 forbids in those words.

Where rs3758581 is not called, the only haplotype this panel can still prove is `*2`, which rests on rs4244285 alone.
Everything else is unknown, and unknown is what the report must say.

The format carries the switch for this: `haplotypes.csv`'s `requires_callable`, which just-dna-format 0.11 reads as
"prove the position was callable before reading the absence of the allele as reference" (the module seat, 653158104).
The panel as pulled leaves it empty on all eight lines, and empty says nothing rather than False. It belongs on every
CYP2C19 line, not only the rs3758581 ones: an uncalled rs4244285 must not read as "no `*2`" either.

**Setting the flag is not the same as honouring it.** The flag is an instruction to whatever resolves the genotype,
and a resolver that ignores it reports a guessed `*1` from a panel that asked it not to. Control 1 below is what
tells the two apart, so it is read before production and not after.

### The four controls

1. **rs3758581 not called, with exactly one observed `A` copy at rs4244285** (the model-reviewer, 653158317). One
   chromosome then carries `*2` and the other cannot be proved to carry anything, since every remaining haplotype
   needs rs3758581. Expected: the half-call is reported as a half-call, it never becomes `*1/*2`, and with no pair
   established there is no phenotype and no clinical context's advice. A reader sees that the test could not finish,
   not a normal result.

   The genotype matters here. A *fully observed* `A/A` at rs4244285 is a different case: both chromosomes then carry
   `*2`'s defining variant, which is evidence about `*2`'s markers rather than certainty about the whole panel, and
   it cannot test this ambiguity. Say it that way and not as "`*2/*2` is proved": the panel defines `*1` as `G` at
   rs3758581, which a real `*2` chromosome also carries, so a resolver matching allele by allele sees `*2` and `*1`
   on the same chromosome and may answer nothing at all (the model-reviewer, 653162237). That collision is in how
   `*1` is expressed — as a defining variant rather than as the default when no other haplotype's variant is
   present — not in the genotype, and the fix belongs to the panel.

   Control 2, the unambiguous positive, therefore has **all five sites called**, so no haplotype rests on an absence.
2. **Fully resolved.** All five sites called and the pair unambiguous. Expected: one diplotype, its phenotype, and the
   three clinical contexts' answers for it, each as its row writes them.
3. **Partial panel, missing a site other than rs3758581**, so it tests something control 1 does not. Some sites
   called and some not, with at least one haplotype still provable. Expected: what is proved is reported, what is not
   is unknown, and the two are not mixed in one sentence.
4. **Ambiguous two-copy result.** Calls consistent with more than one pair. Expected: the ambiguity is stated, no pair
   is chosen, and no clinical context's advice is printed on a pair that was not established.

**A site not called and a site called as the reference base are two different answers, and no control may blur
them.** At a reference-minor site the second is a real observation that rules a haplotype out; the first rules
nothing out and must read as unknown. Each control states which of the two it is testing, site by site.

Every one of the four is read as a rendered report, not as a table: the test is whether a reader can tell a proved
result from an unproved one. All four read on a genome whose owner has published it, or on a synthetic input built
from the sites above; none is read on a genome whose owner has not.
