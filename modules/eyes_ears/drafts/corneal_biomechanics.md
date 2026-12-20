# Drafted section text: corneal biomechanics

The curator's wording for the cornea-biomechanics section of eyes_ears, written 2026-12-20 before any
row, so Anton and the model-reviewer read it before it ships. Anton approved the section on
2026-12-20 ("Yes, corneal reporting is fine", desk 230) and sent the supplement it rests on.

Source: Choquet 2020 (PMID 32716492), Supplementary Tables S1 and S2 for the independent spots, S7
and S8 for their replication in EPIC-Norfolk and TwinsUK. Both measures are read by one instrument,
the ocular response analyser, and both are reported in millimetres of mercury, the same unit as eye
pressure. In UK Biobank the average is about 10.8 mmHg for each, with a spread of roughly 1.7–1.9.

## The section's opening, the part Anton asked to see

> **How springy the front of your eye is**
>
> When an eye test puffs air at the eye, the clear front window — the cornea — flattens for an
> instant and springs back. Two numbers describe how it does that. **Corneal hysteresis** is how
> much of the puff's energy the cornea soaks up rather than passing straight on, which is a measure
> of how well it cushions. **Corneal resistance factor** is how stiffly the cornea resists being
> pushed out of shape at all. Both are measured in the same units as eye pressure, and in most
> adults both sit near 11.
>
> These are not conditions and nobody is treated for them. They matter because they sit behind
> things that are treated: a cornea that cushions less goes with a greater chance of glaucoma
> getting worse, and with keratoconus, where the cornea thins and bulges. They also change the eye
> pressure reading itself, which is why an eye clinic measures them.
>
> Each spot below moves these numbers by a hundredth of a unit or so — far less than people differ
> from each other, and far less than age does. One spot is not a diagnosis, and an eye clinic
> measures both directly in a few seconds.

## The headlines

At most six words, the measure and the study's value per copy, no acronyms:

| What the spot does | Headline |
|---|---|
| Raises corneal hysteresis | `More cushioning: 2 C (+0.06/copy)` |
| Lowers corneal hysteresis | `Less cushioning: 1 T (−0.06/copy)` |
| Raises corneal resistance factor | `Stiffer cornea: 2 A (+0.07/copy)` |
| Lowers corneal resistance factor | `Less stiff cornea: 1 G (−0.07/copy)` |
| No copies | `Corneal cushioning: 0 C copies` |

The numbers are millimetres of mercury per copy, as the tables print them. "Cushioning" and
"stiffness" carry the two measures in words a reader can hold; the technical names appear once, in
the section's opening, and in the row's details.

## What each conclusion must carry

1. **Which measure it is about, in the plain words above**, and the technical name once so a reader
   who has seen a clinic printout can match it.
2. **The direction and the size per copy**, in millimetres of mercury, with the study's size
   (UK Biobank, about 76,000 people for these analyses).
3. **Whether it replicated**, and where: EPIC-Norfolk and TwinsUK are independent of UK Biobank, so
   a spot that reaches P < 0.05 there with the same allele and direction is tier A and says so;
   one that does not is tier B and says that instead.
4. **How small it is.** A hundredth of a unit per copy against a spread of nearly two units is the
   honest frame, and every conclusion gives it.
5. **That it is not a diagnosis**, and that the measurement itself is quick and direct.

## Three things no row may say

**That the reader's cornea is stiff, or soft.** A spot shifts an average; it does not describe the
person. The rows say which way the version went in the study, never what the reader's cornea is.

**That this predicts glaucoma or keratoconus.** The link between these measures and those conditions
is a finding about the measures, not about this spot, and the section's opening is where it belongs.
A row that repeats it attaches a disease to a hundredth of a unit.

**The acronyms.** `CH` and `CRF` appear nowhere a reader sees, nor in a section or table name.

## Still open

- Whether the shared spots read better as the measure they were written for, or as the one with the
  larger effect: 81 of the 380 are leads for both. The current call is the measure the row was
  written for, with the other's study attached and the overlap flagged, as keratoconus and Fuchs
  already do.
- The heritability line the scout queued (1e927d77) goes in the section's opening once the group
  exists.
