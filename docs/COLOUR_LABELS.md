# Turning what people wrote about their own eyes into classes

The training labels for RM38's colour model are free text. openSNP's eye-colour field holds **53 distinct
answers** over the people who also have a genotype file, from `Brown` to
`blue-grey; broken amber collarette` to `Brown center starburst, amber and olive green, with dark gray outer
ring`. Nothing parses that; it is curated, and the rule is
`src/just_dna_curation/colour_labels.py` with its tests in `tests/test_colour_labels.py`.

This file says why the rule is what it is. **It is written before any model exists on purpose**: a labelling
rule chosen after seeing which split gives the better accuracy is not a labelling rule, it is a hyperparameter,
and it would make every accuracy figure we publish meaningless.

## What the rule produces

Run over the 2025 dump, counting each person once:

| class | people | share |
|---|---|---|
| intermediate | 610 | 38.7 % |
| brown | 505 | 32.0 % |
| blue | 461 | 29.3 % |
| **classed** | **1,576** | |

Forty answers are refused, and no person's answers disagree with each other.

## The three classes

Blue, intermediate and brown, the scheme the published systems use, so that an accuracy of ours can be set
beside an accuracy of theirs at all. **Intermediate means neither plainly blue nor plainly brown**, which is
what the word has to mean when a person is describing their own eyes rather than choosing from a card.

## What is refused, and why refusing beats guessing

A refusal drops a person from the training data. That is a real cost and it is still right in three cases.

**An answer that names a variant instead of a colour.** Twenty-seven answers give the person's own genotype
where a colour belongs: `rs12913832 GG`, `Rs12913832 aa`, `SLC45A2`, a bare `GG`. That variant carries most of
eye colour in Europeans. Reading those as labels would train the model on its own predictor and inflate every
figure we then publish. Every such answer in today's data names no colour and so would be refused anyway, which
makes the guard look like dead code; it is not, and the test that proves it uses the one constructed string in
the suite, of the shape `rs12913832 AA so blue`.

**Two eyes of two colours.** `Split - one side dark blue / other side light blue and green` is three people's
answers' worth of information about an iris and none about *the* iris. A three-class scheme has nowhere to put
it, and picking the left eye would invent a fact.

**An answer naming no colour.** `Mixed`, `unknown`, `red/blood`. "Mixed" is not a colour; it says only that one
word was not enough.

## A detail inside one iris does not decide the class

`Blue-grey; broken amber collarette` is a blue-grey iris with a brown inner ring. Read as a list of colours it
is blue and brown, and a naive rule makes it intermediate. Read as a person describing their eye, it is blue.
The rule takes the colour named before the first `;`, `,`, `(` or ` with `, so a collarette, a ring, flecks or
a starburst are described and not counted.

**The word "heterochromia" decides opposite things in two phrases**, which is the place a rule like this goes
wrong. *Central* heterochromia is a ring inside one iris and the answer is kept. Whole-eye heterochromia is two
differently coloured eyes and the answer is refused. The tests pin both.

## Where green wins

Green or hazel anywhere in the leading phrase makes an answer intermediate, whatever else it names, and so does
naming both blue and brown. `Grey brown` is intermediate, not a coin toss.

## What this makes the intermediate class, said plainly

**Broader than the published systems' middle class, and that must be stated wherever our accuracy is.** Those
systems classed people from photographs or from a card with a fixed set of choices; ours lets a person write
`Light-mixed green` or `indeterminate brown-green with a subtle grey caste`, and every one of those lands in
the middle. At 38.7 % our intermediate class is larger than the middle class of a typical European sample. So
our intermediate accuracy and theirs are not the same quantity, and a comparison that puts them in one table
without saying this is a comparison of two different things.

## And who these people are

They bought consumer genotyping and typed their eye colour into a public database. That is not a sample of
anybody: it is self-selected twice over. Ancestry is recorded for about one person in thirteen and is
overwhelmingly European. Any accuracy we publish from this data says what the model does for people like these,
and must say so in those words.
