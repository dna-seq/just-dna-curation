# README text the reviewer's findings 2 and 5 ask for

The curator's wording for `spec/README.md`, which is the module seat's file. Nothing here is a suggestion of
style: each line answers a fault a reader met in the rendered reports (the substitute review, 654293167), and the
three section names are already changed in `vocab.yaml`, so `curate check rows` fails until the table's labels
match them.

## 1. The three section names (finding 2)

`vocab.yaml` now names them so that a section says what the trait is, rather than leaving a reader to carry the
meaning over from an earlier section whose position changes between reports.

| old label | new label |
|---|---|
| Osteoarthritis in any joint | Osteoarthritis in any joint: joint wear that brings pain and stiffness |
| Osteoarthritis of the hip | Osteoarthritis of the hip: joint wear that brings pain and stiffness |
| Osteoarthritis of the knee | Osteoarthritis of the knee: joint wear that brings pain and stiffness |

Both places need it: the bullet list of sections and the heritability table's first column.

## 2. The two bullets that point at a neighbour (finding 2)

A reader meets one section at a time, and the order changes with the genome, so "the same disease" and "the one
above" point nowhere.

- **Osteoarthritis of the hip:** replace "the same disease, counted only at the hip, in the same study." with
  "osteoarthritis counted only at the hip, in the same study of about a million people."
- **Osteoarthritis of the knee:** replace "the same disease, counted only at the knee, in the same study." with
  "osteoarthritis counted only at the knee, in the same study of about a million people."
- **Breaking a bone in the forearm:** replace "A spot that leads both this section and the one above is kept here"
  with "A spot that leads both this section and the section on breaking any bone is kept here".
- **Breaking a hip:** replace "Three further signals of that study already had a row in this module under another
  condition, so each carries the hip finding instead" with "Three further spots from that study were already rows
  here under another condition, so the hip finding was added to those rows instead of repeating them".

## 3. The heritability table (finding 5, and the should-fix list)

Two changes to the header, then the cells.

- Column two, "Genes overall (twin or family studies)", stays.
- Column three, now "Common DNA spots", becomes **"Share explained by common DNA spots"**, because "Common DNA
  spots: not yet found" reads as though no spots were found, when what is missing is an estimate.
- Every cell reading "not yet found" in that column becomes **"no estimate published"**. In column two it becomes
  "no twin or family estimate published".

The cells that carry words a reader must decode, with the replacement in full:

| section | replace with |
|---|---|
| hip, column two | 15 to 40 % (992 female twins, hips read from X-rays; the best estimate is 28 %, and the study's range of uncertainty runs from 15 % to 40 %) |
| knee, column two | 28 to 48 % (the same twins, knees read from X-rays; the best estimate is 37 %, and the range of uncertainty runs from 28 % to 48 %) |
| back pain, column three | 6.6 to 9.3 % (9.3 % in European, 7.5 % in African and 6.6 % in Hispanic participants of the source study; a share of the underlying risk of having the condition, which is how such shares are compared between conditions of different rarity) |
| migraine, column three | 10.8 to 11.6 % (a share of the underlying risk of having migraine, worked out on the assumption that migraine affects 16 % of people) |
| carpal tunnel, column three | 16 to 34 % (measured apart in each country: 19 % Iceland, 34 % United Kingdom, 16 % Denmark; a share of the underlying risk of having the condition) |
| pain in several places, column three | 10.2 % (from common spots in 387,649 people of the UK Biobank) |
| frailty, column three | 11 % (from common spots in 175,226 people, give or take about half a percentage point) |
| weak grip, column three | 4.4 % (from common spots in 256,523 people aged 60 and over, give or take about three tenths of a percentage point) |
| trigger finger, column three | 0.8 % (from common spots in 2,908 people treated for the condition and 436,579 without it, give or take about a tenth of a percentage point) |
| hip fracture, column two | 48 % (33,432 Swedish twins followed after the age of 50; the range of uncertainty runs from 28 % to 57 %, and it falls steeply with age, from 68 % before 69 to 3 % after 79) |
| Dupuytren's, column three | 67 % of everything inherited is accounted for by common spots (quoted the same way); the 85 spots the source study reports account for up to 38.1 % of the variation |

**The same share described two ways, and one of them is wrong.** Migraine's last column says common spots see
"about a tenth" of the inherited share and frailty's says "about a third", from 11 % in both cases. The reviewer
read that as an inconsistency; it is worse than that. Migraine's inherited share is 40 to 60 %, so 11 % of it is
about a fifth to a quarter, not a tenth. Frailty's is 30 to 45 %, so "about a third" is near enough. Say the
comparison instead of the fraction, so a reader can see where it comes from and nobody has to divide: "Moderate overall, and common spots see 11 % of the 40 to 60 %
that twin studies find" for migraine, and "Moderate overall, and common spots see 11 % of the 30 to 45 % that
family and twin work finds" for frailty.

## What the curator already changed, so you do not change it twice

In `vocab.yaml`: the three category strings and every heritability note that carried "liability scale", a
"standard error" or a "confidence interval". In the rows: the p-value removed from 2,295 conclusions a reader
meets, the dangling ", more." on the frailty rows, "in or beside the an unnamed long RNA gene gene", the weak-grip
headlines that printed a multiplier without saying it was odds, and the frailty headlines, which now print the
source study's own untransformed figure in health problems rather than the word "higher".
