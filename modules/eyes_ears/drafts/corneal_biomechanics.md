# Drafted section text: corneal biomechanics

The curator's wording for the cornea-biomechanics section of eyes_ears, written 2026-12-20 before any
row, so Anton and the model-reviewer read it before it ships. Revised 2026-12-20 on the model-reviewer's reading (653243847). Anton approved the section on
2026-12-20 ("Yes, corneal reporting is fine", desk 230) and sent the supplement it rests on.

Source: Simcoe 2020 (PMID 32716492), Supplementary Tables S1 and S2 for the independent spots, S7
and S8 for their replication in EPIC-Norfolk and TwinsUK. Both measures are read by one instrument,
the ocular response analyser, and both are reported in millimetres of mercury, the same unit as eye
pressure. In UK Biobank the average is about 10.8 mmHg for each, with a spread of roughly 1.7–1.9.

## The section's opening, the part Anton asked to see

> **How the cornea responds to an air puff**
>
> The cornea is the clear front of your eye. A brief puff of air flattens it, then it springs back.
> One reading reflects how it absorbs energy (corneal hysteresis). The other reflects how strongly
> it resists changing shape (corneal resistance factor). Both can help explain an eye pressure
> reading.
>
> These DNA results describe average differences between groups. They cannot tell you your own
> measurements or diagnose an eye condition. Most differences were small, typically about
> 0.06–0.07 mmHg per copy.

The model-reviewer's wording, taken whole. What it drops and why, checked against the tables rather
than argued: the blanket "a hundredth of a unit" was wrong — the median absolute effect is 0.06056
mmHg for hysteresis and 0.07101 for resistance factor, and the largest reaches 1.042 and 1.142, so
"typically about 0.06–0.07" is the true frame and a blanket claim would have understated the big
ones by a hundredfold. The comparison with age and the list of diseases are gone too: neither is
this study's finding, and a disease named beside a spot attaches itself to the spot.

## The headlines

At most six words, the measure and the study's value per copy, no acronyms:

| What the spot does | Headline |
|---|---|
| Raises corneal hysteresis | `Corneal cushioning · 2 C (+0.055 mmHg/copy)` |
| Lowers corneal hysteresis | `Corneal cushioning · 1 T (−0.062 mmHg/copy)` |
| Raises corneal resistance factor | `Corneal stiffness · 2 A (+0.071 mmHg/copy)` |
| Lowers corneal resistance factor | `Corneal stiffness · 1 G (−0.071 mmHg/copy)` |
| No copies | `Corneal cushioning · 0 C copies` |

The unit is named in the headline, millimetres of mercury per copy, as the tables print it. The
worked example is the model-reviewer's: rs786914 with one C reads `Corneal cushioning · 1 C
(+0.055 mmHg/copy)`.

## What each conclusion must carry

1. **Which measure it is about, in the plain words above**, and the technical name once so a reader
   who has seen a clinic printout can match it.
2. **The direction and the size per copy**, in millimetres of mercury, with the study's size
   (UK Biobank, about 76,000 people for these analyses).
3. **Whether it replicated, in which of three states** — and the three are never collapsed into
   two. EPIC-Norfolk and TwinsUK are pooled in Tables S7 and S8 and are independent of UK Biobank.
   Counted from the tables: of 203 hysteresis spots, 200 were tested there and **84 reach P < 0.05
   with the same allele and direction**, of which **17 survive the paper's own correction**
   (0.05/200); of 258 resistance-factor spots, 253 were tested, **106** reach nominal support and
   **26** survive correction (0.05/253). So a row says one of: replicated and corrected,
   nominally supported only, tested and not supported, or **not tested there at all** — three
   hysteresis spots and five resistance-factor spots were never tested, and an untested spot is
   not a failed one.
4. **How small it is, from the figures and not from a slogan.** Most spots move the measure by
   about 0.06–0.07 mmHg per copy against a spread of nearly two; a few move it by more than a
   whole unit. Each conclusion gives its own number rather than a blanket one.
5. **That it is not a diagnosis**, and that the measurement itself is quick and direct.

## Three things no row may say

**That the reader's cornea is stiff, or soft.** A spot shifts an average; it does not describe the
person. The rows say which way the version went in the study, never what the reader's cornea is.

**That this predicts glaucoma or keratoconus.** The link between these measures and those conditions
is a finding about the measures, not about this spot. It is not in the section's opening either, on
the model-reviewer's reading: a disease named anywhere near a spot attaches itself to that spot.

**The acronyms.** `CH` and `CRF` appear nowhere a reader sees, nor in a section or table name.

## Still open

- The 81 shared spots **keep both measurements and are counted once** (the model-reviewer): one row
  carrying both numbers, not two rows and not one number dropped.
- **On a shared row the replication label belongs to each measurement, not to the row.** 17 of the
  81 differ between the two measures, reproduced here: rs11594610 is unsupported for cushioning and
  nominally supported for stiffness, rs121908120 the other way round, and rs12493217 is nominal for
  cushioning and survives correction for stiffness. A single label on such a row would be wrong for
  one of its two numbers, so each number carries its own.
- The eight untested associations are **seven sites**, because rs2980046 is untested for both
  measures. Counting associations and counting sites gives different answers here, and the section
  says which it means wherever it gives a number.
- The heritability line the scout queued (1e927d77) goes in the section's opening once the group
  exists.
