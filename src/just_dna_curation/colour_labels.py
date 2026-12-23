"""Turn a person's own words about their eye colour into one of three classes, or into nothing.

The labels we train a colour model on are free text that people typed about themselves: openSNP's eye-colour
field holds 53 distinct answers over about 1,700 people, from "brown" to "blue-grey; broken amber collarette".
Classing them is curation rather than parsing, so the rule lives here where it can be read, tested and argued
with, and `docs/COLOUR_LABELS.md` carries why each part of it is the way it is.

Three rules matter more than the rest, and each exists because of something in the actual data:

* **An answer naming a variant is thrown away, never parsed.** Twenty-seven answers in openSNP give the person's
  own genotype at `rs12913832` where a colour belongs. That variant carries most of eye colour, so reading those
  as labels would teach a model the answer it is supposed to predict.
* **Two eyes of two colours are thrown away.** A three-class scheme has nowhere to put "one side dark blue, other
  side light blue and green", and forcing it into one class invents a fact.
* **A detail inside one iris does not decide the class.** A collarette, a ring, flecks or a starburst describe
  something within an iris whose colour is named before them, so the rule reads the colour and drops the detail.
"""

from __future__ import annotations

import re

__all__ = ["BLACK", "BLOND", "BLUE", "BROWN", "INTERMEDIATE", "RED", "classify", "classify_hair"]

BLUE, INTERMEDIATE, BROWN = "blue", "intermediate", "brown"
BLOND, RED, BLACK = "blond", "red", "black"

# A variant name, or a bare genotype, where a colour belongs: the person answered with the predictor.
_GENOTYPE = re.compile(r"\brs\d{3,}|\bslc45a2\b|\bherc2\b|\boca2\b|^\s*[acgt]{2}\s*$", re.I)
# Two eyes of two colours. "Central heterochromia" is one eye with a ring, which is a different thing.
_HETEROCHROMIA = re.compile(r"heterochromia", re.I)
_WITHIN_ONE_IRIS = re.compile(r"central heterochromia|collarette|ring|fleck|freckle|starburst", re.I)
_TWO_EYES = re.compile(r"\bsplit\b|one side", re.I)
# Answers that name no colour at all. "Mixed" is not a colour: it says only that one word was not enough.
_NO_COLOUR = frozenset({"unknown", "mixed", "indeterminate", "red/blood", "n/a", "none", "varies"})

_BROWN_WORD = re.compile(r"\b(brown|black|amber|umber|ocre|ochre)\b", re.I)
_BLUE_WORD = re.compile(r"\b(blue|grey|gray)\b", re.I)
_GREEN_WORD = re.compile(r"\b(green|hazel|olive)\b", re.I)


def classify(answer: str) -> str | None:
    """One of `BLUE`, `INTERMEDIATE`, `BROWN`, or `None` where the answer cannot honestly be classed.

    `None` is a refusal and not a default: an answer that names no colour, names a variant instead of a colour,
    or describes two differently coloured eyes is dropped from the training data rather than guessed at.
    """
    value = answer.strip().lower()
    if not value or value == "-":
        return None
    if _GENOTYPE.search(value) or value in _NO_COLOUR:
        return None
    if _TWO_EYES.search(value):
        return None
    if _HETEROCHROMIA.search(value) and not _WITHIN_ONE_IRIS.search(value):
        return None

    # Read the colour named before any detail within the iris, so "blue-grey; broken amber collarette" is blue
    # rather than a blue-and-brown mixture.
    head = re.split(r"[;,(]| with ", value)[0]
    brown, blue, green = (
        bool(_BROWN_WORD.search(head)),
        bool(_BLUE_WORD.search(head)),
        bool(_GREEN_WORD.search(head)),
    )
    if not (brown or blue or green):
        return None
    # The middle class is "neither plainly blue nor plainly brown", so green or hazel anywhere puts an answer
    # there whatever else it names, and so does an answer naming both of the outer classes.
    if green or (brown and blue):
        return INTERMEDIATE
    return BROWN if brown else BLUE


# ── hair ──────────────────────────────────────────────────────────────────────────────────────────────────
#
# Hair is harder than eyes for one reason that would corrupt about ninety labels if it went unnoticed: **hair
# colour changes with age**, and openSNP's answers say so out loud. "Blond as a child, dark brown as an adult"
# occurs again and again. The published systems predict natural *adult* colour before greying, and the reader of
# a report is an adult, so the adult colour is the label and the childhood colour is dropped. The darkening
# itself is a real trait those systems predict poorly; it is not this rule's business, and `docs/COLOUR_LABELS.md`
# notes it as something our data could support later.
#
# **No separate rule is needed for it, and that was measured rather than assumed.** Hair darkens with age and
# never lightens, in every one of the ninety-odd answers that give both colours, so the adult colour is always
# the darker one — and preferring brown over blond below already yields it. A rule written for the age phrasing
# was built first, then deleted: disabling it changed not one label. The assumption it rests on is pinned by
# `test_the_adult_colour_is_the_darker_one_in_every_answer_that_gives_both`, so if that ever stops being true
# of the data, a test says so instead of a wrong label passing quietly.

# Not the natural colour: added, bleached, or the loss of colour with age.
_NOT_NATURAL = re.compile(r"highlight|dyed?\b|bleach|grey|gray|silver|white\b", re.I)
# Red pigment. It is the one hair class with a distinct and well-understood genetic cause, so a word naming it
# decides the class whatever else the answer says.
_RED_WORD = re.compile(r"\b(red|auburn|ginger|copper|strawberry)\b", re.I)
_BLOND_WORD = re.compile(r"\bblonde?\b", re.I)
_BLACK_WORD = re.compile(r"\bblack\b", re.I)
_BROWN_HAIR = re.compile(r"\b(brown|chestnut|brunette)\b", re.I)


def classify_hair(answer: str) -> str | None:
    """One of `BLOND`, `BROWN`, `RED`, `BLACK`, or `None` where the answer cannot honestly be classed.

    The four classes are the published systems', so an accuracy of ours can be set beside one of theirs.
    """
    value = answer.strip().lower()
    if not value or value == "-":
        return None
    if _GENOTYPE.search(value) or value in _NO_COLOUR:
        return None

    # Drop what is not the natural colour: highlights, dye, and greying. Whatever is left is the colour.
    value = re.split(r"[;(]", value)[0]
    value = " ".join(w for w in re.split(r"\s+", value) if not _NOT_NATURAL.search(w))

    if _RED_WORD.search(value):
        return RED
    black, brown, blond = (
        bool(_BLACK_WORD.search(value)),
        bool(_BROWN_HAIR.search(value)),
        bool(_BLOND_WORD.search(value)),
    )
    if not (black or brown or blond):
        return None
    # Brown and black both named: the four-class scheme has no step between them, and an answer reaching for
    # both ("brown-black", "blackish brown", "darkest brown to black") is describing a dark brown rather than a
    # black. Brown. This is a judgement, it moves about ninety people, and COLOUR_LABELS.md says so by name.
    if brown:
        return BROWN
    if black:
        return BLACK
    return BLOND
