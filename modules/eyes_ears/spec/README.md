# Eyes and ears (version 0.3.14)

This module reads places in your DNA linked to three eye conditions, to the thickness of the cornea (the clear front of the
eye) and how it springs back under a puff of air, and to two ear and balance conditions: otosclerosis and vertigo.

Nothing here is a diagnosis. An eye specialist finds each of these conditions by looking, and an eye pressure and optic nerve
check finds glaucoma early whatever your DNA says.

## What is in it

| Trait | Variants | Tiers | Source |
|---|---|---|---|
| Open-angle glaucoma | 121 | S 1, A 113, B 7 | Gharahkhani 2021 (PMID 33627673) |
| Corneal thickness | 86 | A 36, B 50 | Choquet 2020 (PMID 32528159) |
| Keratoconus | 35 | A 6, B 29 | Hardcastle 2021 (PMID 33649486) |
| Fuchs corneal dystrophy | 12 | S 1, A 6, B 5 | Gorman 2024 (PMID 38582945) |
| Open-angle glaucoma in studies across several continents | 2 | B 2 | Lo Faro 2024 (PMID 38382466) |
| Otosclerosis | 27 | B 27 | Ramo 2023 (PMID 36653343) |
| Vertigo | 6 | B 6 | Skuladottir 2021 (PMID 34620984) |
| How the cornea responds to an air puff | 354 | A 135, B 219 | Simcoe 2020 (PMID 32716492) |

Every variant is a genome-wide significant lead of its study, or, for 16 corneal thickness spots, a second signal its
conditional analysis found near a lead. S: the odds at least double, and other samples confirm it. A:
confirmed in an independent sample. B: not confirmed that way, and the text says so.

## What each trait is

Each entry says what the trait is, what the study measured, and the main limit. The report lists one section per trait.

- **Glaucoma (open-angle):** slow damage to the optic nerve, often with raised pressure in the eye, that narrows side vision
  without pain until late. The study combined 21 studies, 34,179 people with glaucoma and 349,321 without, of European,
  Asian and African ancestry. A regular eye pressure and optic nerve check finds it early, whatever your DNA says.
- **Open-angle glaucoma in studies across several continents:** open-angle glaucoma slowly damages the nerve that carries sight from
  the eye. These spots come from a second study, which pooled health collections on several continents, up to 26,848 people with glaucoma and 1,460,599 without. It found two spots the first
  study did not. Both held when more studies were added, but those shared the same biobanks, so neither is confirmed in a
  separate group: tier B. The paper gives each effect on its own scale, not as odds, so no figure per copy is shown. The
  RPL37A spot was seen almost only in people of African or Hispanic American ancestry and may not apply to others.
- **Corneal thickness:** how thick the cornea, the clear front window of the eye, is; about half a millimetre. The study
  measured it in 44,039 people of several ancestries. A thin cornea is not a disease, but it goes with keratoconus and
  affects eye pressure readings.
- **Corneal thickness after accounting for a nearby DNA change:** corneal thickness is how thick the clear front window of the eye is.
  These spots come from the same study of 44,039 people as the section on corneal thickness. Each of these 16 spots lies close to a spot listed under corneal thickness. The study first allowed for that
  nearby spot, then found a further link here. So each figure is the extra effect on top of its neighbour's, measured with
  the neighbour held fixed; it is not a separate effect to add to the neighbour's figure, and the spots here are not added
  up. They were found only with all the groups of people combined and not confirmed in another sample, so all are tier B.
- **Keratoconus:** the cornea thins and bulges into a cone, blurring sight, usually from the teens. The study compared
  4,669 people with it with 116,547 without, of European, South Asian and African ancestry. An eye specialist diagnoses
  it from a scan of the cornea.
- **How the cornea responds to an air puff:** an eye test blows a brief puff of air at the cornea, the clear front of the
  eye, which flattens and springs back. Two things are measured from that: corneal hysteresis, how much of the
  puff's energy the cornea soaks up, and corneal resistance factor, how much it resists being flattened at all.
  Both are read in millimetres of mercury, the same unit as an eye pressure reading. They are measurements of the eye
  itself, not a disease: a low reading is linked to glaucoma in other studies, but nothing here says anyone has or will
  get it. The study measured both in UK Biobank and re-tested each spot in two other groups of people, EPIC-Norfolk and
  TwinsUK; each row says whether its result held up there, for each of the two measurements separately. Some spots in
  this section also lead another trait in this module, and those keep their own section and say so.
- **Otosclerosis: a stiffened ear bone that dulls hearing:** one of the three tiny bones that carry sound through the
  middle ear grows stiff where it should move freely, so sound reaches the inner ear poorly and hearing dulls, usually
  from the twenties onward. An ear specialist diagnoses it, and an operation can restore much of the hearing. The study
  pooled three biobanks, 3,504 people with it against 861,198 without. Every spot here is tier B for one reason: those
  three groups are where the finding was made, so nothing confirms it in a separate sample yet. Two spots were led by
  Finnish data in particular, and their rows say so.
- **Vertigo: the spinning feeling that comes from the balance organs:** the sense that you or the room is spinning,
  coming from the balance organs of the inner ear rather than from the eyes. The study pooled people from Iceland, the
  United Kingdom, the United States and Finland. At two of the six spots the four groups differ on how
  large the effect is, and at a third the Finnish group alone went the other way; their rows say so.
  Two further spots that would pass a flat significance line are left out, because the study's own threshold
  weighs a spot by its predicted effect on a gene and does not count them: this module does not overrule a study with a
  number it deliberately did not use.
- **Fuchs corneal dystrophy:** the inner cell layer of the cornea slowly fails, so the cornea swells and sight clouds, mostly
  after middle age. The study compared 3,970 people with it with 333,794 without, mostly in the Million Veteran Program.
  The TCF4 spot here marks, but does not measure, the DNA repeat thought to cause most cases.

## The large effects

- **MYOC rs74315329, glaucoma:** 5.47 times the odds per copy of the rare version. What two copies do is not known.
- **TCF4 rs11659764, Fuchs dystrophy:** 7.15 times the odds per copy of the less common version. This spot is a marker. It does not show the length of the
  DNA repeat thought to cause the disease.

Three more spots at least double the odds, and each rests on one study, so they are less certain:

- **MEPE rs181831514, otosclerosis:** 12.3 times the odds per copy, the largest figure in this module. The version is very
  rare outside Finland.
- **rs190157577, glaucoma:** 2.56 times the odds per copy of a version on about 0.1 % of European chromosomes.
- **rs142493024, keratoconus:** 2.14 times the odds per copy of a version on about 2 % of European chromosomes.

All other effects are smaller. The spots listed here are not added up. The glaucoma score is a separate, published one.

## How to read the evidence letter

- **Tiers.** The letter says how well a spot's link to the trait is supported, never how large its effect is. **S**: it
  at least doubles the odds, and was found again in a separate group of people; two spots here have it. **A**: found in a
  large study and found again in a separate group. **B**: found in one large study, and either not tested in a separate
  group or not confirmed there; the row says which.

## How common is it

How many people have or get each condition, so that "higher odds" means something. Each figure is for the people named beside it, and it may
differ where you live. "Have it now" and "get it in their lifetime" are different questions. Do not multiply a percentage here by the odds of a
DNA spot: the answer would be wrong. A section with no line has no figure we could use, or measures something that everyone has.

| Report section | How common | Population | Source |
|---|---|---|---|
| Fuchs corneal dystrophy | about 7 in 100 over 30 show signs on examination; 1 in 100 over 65 have the diagnosis | four studies worldwide; health records in the United States | PMID 35462618, PMID 37906001 |
| Glaucoma (open-angle) | after age 70: 6 in 100 white, 16 in 100 black and 3 in 100 Asian people | 46 studies worldwide | PMID 17003413 |
| Open-angle glaucoma in studies across several continents | after age 70: 6 in 100 white, 16 in 100 black and 3 in 100 Asian people | 46 studies worldwide | PMID 17003413 |
| Keratoconus | about 5 in 1,000 at ages 20 to 29, the age with the most | worldwide; very uncertain, from 1 to 28 in 1,000 | PMID 40833011 |
| Otosclerosis: a stiffened ear bone that dulls hearing | at least 10 in 1,000 women and 5 in 1,000 men at ages 50 to 59 | South Australia, 1984, counting only people who were operated on | PMID 6333941 |
| Vertigo: the spinning feeling that comes from the balance organs | about 7 in 100 have had it | adults in Germany, by interview | PMID 16186531 |

## How heritable is it

One row per report section. **Genes overall** (twin or family studies) says how much of the differences between people
comes from genes at all. **Common DNA spots** says how much of it spots like the ones in this module can see. When that
share is low, most of what genes do for that trait lies outside spots like these. Both figures describe differences across a
population: neither says how much one spot, or this module, tells about one person. "Not yet found" means no published
figure has been read yet for that exact measure; a figure for a related measure is labelled "related:" and never stands in for it. Each figure is for the section's own trait. A few spots in a section also carry a study of another trait,
because they lead two traits at once; that other trait's figure is in its own section or module, never this one. Where a
section holds rows of more than one trait, its row names each.

| Report section | Genes overall (twin or family studies) | Common DNA spots | What it means |
|---|---|---|---|
| Otosclerosis: a stiffened ear bone that dulls hearing | not yet found | 15 to 27 % (the span across the three methods the study used, which disagree on where in the range it falls) | Moderate |
| Glaucoma (open-angle) | 17 to 81 % (family studies, range across the studies in a systematic review; no pooled figure in its abstract) | not yet found | Uncertain: studies disagree |
| How the cornea responds to an air puff | about 77 % (twins, corneal hysteresis only; no figure was found for corneal resistance factor, so this one does not stand for both) | not yet found | High (genes overall; common spots not yet found) |
| Corneal thickness | 68 to 95 % (twins, broad-sense) | about 43 % | Moderate |
| Corneal thickness after accounting for a nearby DNA change | 68 to 95 % (twins, broad-sense) | about 43 % | Moderate |
| Vertigo: the spinning feeling that comes from the balance organs | not yet found | 12 to 23 % (0.12 in Iceland and 0.23 in the UK, the two cohorts the study estimated it in) | Low to moderate |
| Keratoconus | not yet found | not yet found | Unknown: no twin, family or common-variant estimate found for keratoconus |
| Fuchs corneal dystrophy | 30 to 39 % (322 families picked for having it: 30 % for severe disease, 37 to 39 % for how far it has gone) | about 43 % (very uncertain: the true share could be far lower or higher; partly one gene, TCF4) | Moderate, and uncertain: the figure for common spots is higher than the one from families, and it could be far off |
| Open-angle glaucoma in studies across several continents | 17 to 81 % (family studies, range across the studies in a systematic review; no pooled figure in its abstract) | not yet found | Uncertain: studies disagree |

## What changed in 0.3.14

- **One keratoconus spot is new: rs76747345.** Each copy of its G version, found on about 1.5 % of European chromosomes, went with 1.72 times the odds. Separate groups
  of people did not clearly show it, so it is less certain. The study's main table prints the wrong chromosome band beside this spot; its text and its other
  tables place it on chromosome 21. The module now has 643 spots.
- **Two results now have their next step marked.** The report can list each with the step beside it. For people with the version that raises the odds of Fuchs corneal
  dystrophy at rs11659764: mention it at the next eye check, so that the specialist looks at the cornea. For people with the rare version at rs74315329 in the MYOC
  gene: book an eye examination with pressure and optic nerve checks, and show the eye doctor the result.
- **The glaucoma result at rs74315329 (MYOC) now says why an eye examination is worth booking early.** Of 177 people in UK Biobank with one copy whose eye photographs
  could be assessed, about one in four showed signs of probable or definite glaucoma, and about seven in ten of those had never been diagnosed (PMID 33713785). It also
  says that close relatives may carry the change.
- **Two copies no longer get a figure that no study counted.** At rs74315329 the headline for two copies now says that the risk is uncertain. The headlines of twelve
  Fuchs dystrophy spots now say that their figure is for each copy.
- No other spot, figure or direction of a result changed since 0.3.11.

Version 0.3.13 was only on the test registry. The public version 0.3.12 is 0.3.11, rebuilt by the registry with the same content.

## What changed in 0.3.11

- **Five air-puff results at spots on the X chromosome no longer count copies wrongly for men.** Two equal letters in a person's file mean two copies with two X chromosomes and one copy with
  one X, as most men have. Earlier versions told everyone "two copies". The spots are
  rs185413393, rs2980046, rs4827893, rs6527987 and rs7886690.
- **The Fuchs corneal dystrophy result at rs11659764 now says what a surgeon checks before a cataract operation,** if the condition is ever diagnosed.
- **Five rare versions now show how rare they are.** Their texts said "about 0 % of chromosomes" and now give the figure, 0.1 to 0.5 %.
- No spot, figure or direction of a result changed.

Version 0.3.10 was a test build and was never released.

## What changed in 0.3.9

- **Two air-puff spots name the right letter.** At rs249768 and rs116998555 the changed letter is T, where earlier versions said A. People
  with a T at these spots got no result before, and now they get one. At rs249768 about 21 % of European chromosomes carry the T.
- **One air-puff spot is left out, rs544072714.** Its study counted the less common version on about 8 % of chromosomes, while sequenced
  genomes show it on about 0.14 %, and no other group of people tested it. So the result could not be matched to a person's file.
- No other result changed.

## What changed in 0.3.8

- **Fuchs corneal dystrophy now has a figure from twins or families,** where the table said "not yet found".
- **A new table says how common each condition is,** with the people each figure comes from.
- No spot, figure or direction of a result changed.

## What changed in 0.3.7

- **Two sections have plainer names,** "Open-angle glaucoma in studies across several continents" and
  "Corneal thickness after accounting for a nearby DNA change". Their introductions now begin with what the trait is.
- No spot, figure or direction of a result changed.

## What changed in 0.3.6

- **The air-puff results say which way their re-test pointed.** Of 213 spots, 187 pointed the same way in the two smaller groups and 26
  the other way. The texts said only that the result did not hold up. They now give the size of those groups, 9,029 people.
- Seven keratoconus spots say that a neighbouring spot was found again in the study's second stage.
- The vertigo and glaucoma texts say how people were counted: by their medical records, or by their own word.
- No spot, figure or direction of a result changed.

Version 0.3.5 was made by the registry itself when its file format changed. It has the same content as 0.3.4.

## What changed in 0.3.4

- **Texts and study details are in plainer words.** Each result on the cornea's response to an air puff now says what its
  measure means, cushioning or stiffness, and spells out the unit.
- The evidence letters are explained for a reader.
- No spot was added or removed, and no result changed.

## What changed in 0.3.3

- **A small polygenic score for glaucoma,** PGS001322 (Tanigawa 2022). A polygenic score adds up many spots into one number
  and places a person within a reference group. It reads 655 spots and was tested in 67,425 people of European ancestry. It
  was built in people of European ancestry. On its own it tells people with glaucoma from people without only a little better
  than chance (0.60 on a scale where 0.50 is chance and 1.00 is perfect). In tests on people of African and of East Asian
  ancestry it did no better than chance. It is shown only when at
  least half of its spots can be read. It is for research only: an eye pressure and optic nerve check finds glaucoma.
- **At 24 spots, some results changed.** The two letters at these spots mirror each other on the two strands of DNA. People
  with two of the same letter now read "cannot be matched", because nobody can tell which version their file means; some
  of them read a direction or a count before. People with one of each carry one copy either way.
- **P values left the results' text.** They stay in the module's study table, which the report does not print. The study details
  now describe each analysis in plainer words.
- No spot was added or removed.

## What changed in 0.3.0

The cornea's response to a puff of air: 355 spots from Simcoe 2020 (PMID 32716492), for corneal hysteresis and
corneal resistance factor, in one new section with its own heritability row. Each row says, for each of the two
measurements, whether the result held up when re-tested in two other groups of people.

Twenty-five of the spots this study measured already had a row here for another trait — corneal thickness,
keratoconus, glaucoma or Fuchs dystrophy. **Those keep their own trait, section and finding, and this version does
not add their corneal measurements**: a row can carry only one unit of measurement, and theirs is already the odds
or the micrometres its own trait is measured in. Their corneal numbers wait for a version that can hold two units on
one row, rather than being shown with no unit at all.

## What changed in 0.2.0

The module's first ear and balance traits: otosclerosis (27 spots) and vertigo (6 spots), each in its own section, with
its own heritability row. Tinnitus was read and deliberately left out: its scan found one genome-wide significant spot
in a single group with nothing confirming it, which is too little to tell a reader anything useful.

## What changed in 0.1.3

- Two glaucoma spots from a worldwide biobank study (Lo Faro 2024), near RPL37A and INTU, in a section of their own, tier B.

## What changed in 0.1.2

- Corneal thickness gains 16 second signals from the study's conditional analysis (Supplementary Data 5), in a section of
  their own, "Corneal thickness, second signals near known spots". The largest, near WNT10A, goes with a cornea about 13
  micrometres thinner per copy of its less common version, about 2 % of a typical half-millimetre cornea.

## What changed in 0.1.1

- The two spots named by position (GTF2E2 and NPEPPS, both one-letter deletions) now carry their study's evidence; in 0.1.0
  their study lines had lost the spot's position.
- Four glaucoma rows say plainly that a separate group did not confirm the link; four more, where it fell just short, say it
  did not clearly show it.

## Limits

- Four glaucoma spots on the X chromosome are left out until the report can show a man's single copy.
- For Fuchs dystrophy and for MYOC the figures are per copy, and the studies give no separate figure for people with two copies. For most of the Fuchs spots, that one of the
  two pooled studies counted copies is read from its method, not from a sentence about each spot.
- Twenty-four spots have a letter pair that reads the same on both DNA strands, and are marked so.

Made with AI help; no human has reviewed the rows.
