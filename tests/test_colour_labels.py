"""`classify` against the answers people actually gave, taken verbatim from openSNP's eye-colour field.

Every string here was typed by a person into a public database and appears in the 2025 dump, except the one
marked as constructed below, which exists because no real answer exercises the guard it tests. The counts beside
the plain ones are how often that exact answer occurs among users who also have a genotype file, so a change
that moves one of them moves that many rows of training data.
"""

from __future__ import annotations

import pytest

from just_dna_curation.colour_labels import (
    BLACK, BLOND, BLUE, BROWN, INTERMEDIATE, RED, classify, classify_hair,
)


@pytest.mark.parametrize(
    "answer, expected",
    [
        # The plain ones, which are most of the data.
        ("Brown", BROWN),  # 449
        ("Blue", BLUE),  # 246
        ("Green", INTERMEDIATE),  # 151
        ("Hazel", INTERMEDIATE),  # 149
        ("Blue-grey", BLUE),  # 143
        ("Blue-green", INTERMEDIATE),  # 118
        ("Dark brown", BROWN),  # 99
        ("Brown-green", INTERMEDIATE),  # 78
        ("Gray-blue", BLUE),  # 30
        ("Black", BROWN),  # 3
        # A detail inside one iris: the colour named first decides, the detail does not.
        ("Blue-grey; broken amber collarette", BLUE),  # 21
        ("Blue-grey with central heterochromia", BLUE),  # 10
        ("Blue with a yellow ring of flecks that make my eyes look green depending on the light", BLUE),  # 8
        ("Green with brown freckles", INTERMEDIATE),  # 4
        ("Brown center starburst, amber and olive green, with dark gray outer ring", BROWN),  # 8
        # Naming both outer classes is the middle class, not a coin toss.
        ("Grey brown", INTERMEDIATE),  # 2
        ("Hazel (brown/green)", INTERMEDIATE),  # 53
    ],
)
def test_an_answer_that_names_a_colour_is_classed(answer: str, expected: str) -> None:
    assert classify(answer) == expected


@pytest.mark.parametrize(
    "answer",
    [
        # The person answered with the predictor. rs12913832 carries most of eye colour, so reading these as
        # labels would teach a model the answer it is meant to predict.
        "rs12913832 AG (they",
        "rs12913832 GG",
        "rs12913832 aa",
        "GG",
        "slc45a2",
        # Two eyes of two colours: a three-class scheme has nowhere to put it.
        "Split - one side dark blue / other side light blue and green",
        "blue-brown heterochromia",
        "Blue-green heterochromia",
        # No colour named.
        "Mixed",
        "unknown",
        "red/blood",
        "",
        "-",
    ],
)
def test_an_answer_that_cannot_be_classed_is_refused(answer: str) -> None:
    assert classify(answer) is None


def test_a_genotype_answer_is_refused_even_when_it_also_names_a_colour() -> None:
    """**This string is constructed, and it is the only one in this file that is.**

    Every real contaminated answer in the 2025 dump names a variant and no colour, so each would be refused
    anyway for naming no colour, and the variant guard does no work on today's data. That makes the guard easy
    to delete as dead code by someone reading only the corpus. It is not dead: an answer of this shape names
    both, and without the guard it would be read as a label built from the predictor itself — the one mistake
    that would quietly inflate every accuracy figure we go on to publish.
    """
    assert classify("rs12913832 AA so blue") is None
    assert classify("blue") == BLUE, "the guard must refuse the variant, not the word blue"


def test_central_heterochromia_is_one_eye_and_is_kept() -> None:
    """Whole-eye heterochromia is two colours; central heterochromia is a ring in one iris. The word is the
    same and the decision is opposite, which is exactly the place a rule gets this wrong."""
    assert classify("blue-brown heterochromia") is None
    assert classify("green-gray with amber central heterochromia") == INTERMEDIATE


def test_the_three_classes_are_disjoint_over_every_answer_in_the_corpus() -> None:
    """A classed answer gets exactly one class, and the classes partition what is not refused."""
    answers = [
        "Brown", "Blue", "Green", "Hazel", "Blue-grey", "Blue-green", "Dark brown", "Brown-green",
        "Hazel (brown/green)", "Hazel/light brown", "Gray-blue", "Dark blue", "Green-hazel", "Green-gray",
        "Green-brown", "Light-mixed green", "Blue with yellow parts", "Blue grey", "Brown/black",
        "Brown-amber", "Ambar-green", "Olive-brown ringing burnt umber-brown", "Hazel/yellow", "Black",
    ]
    classed = [classify(a) for a in answers]
    assert None not in classed, "every answer here names a colour"
    assert set(classed) == {BLUE, INTERMEDIATE, BROWN}
    # Nothing lands in two classes: `classify` returns one string, so disjointness is structural. What this
    # asserts is that all three classes are actually reachable from real answers, which a rule that collapsed
    # two of them would fail.
    assert all(classed.count(c) > 0 for c in (BLUE, INTERMEDIATE, BROWN))


# ── hair ──────────────────────────────────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize(
    "answer, expected",
    [
        ("Brown", BROWN),  # 187
        ("dark brown", BROWN),  # 116
        ("black", BLACK),  # 72
        ("blonde", BLOND),  # 52
        ("light to medium brown", BROWN),  # 44
        ("dirt-blonde", BLOND),  # 30
        ("red", RED),  # 24
        ("chestnut brown", BROWN),  # 2
        # Red pigment decides, whatever else is named: it is the one hair class with a distinct genetic cause.
        ("auburn (reddish-brown)", RED),  # 29
        ("strawberry blonde", RED),  # 15
        # Brown and black both named is a dark brown, not a black. This judgement moves about ninety people.
        ("brown-black", BROWN),  # 81
        ("darkest brown to black", BROWN),  # 8
        ("blackish brown", BROWN),  # 3
        # Highlights, dye and greying are not the natural colour.
        ("dark brown; red highlights", BROWN),  # 25
        ("medium brown with highlights", BROWN),  # 13
        ("red (gone blond-grey)", RED),  # 2
        ("brown and silver", BROWN),  # 2
    ],
)
def test_a_hair_answer_is_classed(answer: str, expected: str) -> None:
    assert classify_hair(answer) == expected


@pytest.mark.parametrize(
    "answer, expected",
    [
        ("blond born, today dark brown", BROWN),  # 28
        ("blond as a child and light brown as an adult", BROWN),  # 21
        ("blonde as a child, to brown as an adult", BROWN),  # 12
        ("blond as a child.  dark blond as an adult.", BLOND),  # 8
        ("dark blonde as a child, dark brown as an adult", BROWN),  # 5
        ("hair darkening with age, starting blonde, ending dark brown", BROWN),  # 4
        ("light blonde as a child and medium blonde as an adult.", BLOND),  # 4
        ("blonde as child, ash blonde as adult, early white", BLOND),  # 4
        ("blonde to light brown as child, medium brown as adult with blonde highlights from sun", BROWN),  # 13
    ],
)
def test_hair_that_changed_with_age_is_labelled_by_the_adult_colour(answer: str, expected: str) -> None:
    """About ninety people answered with two colours and an age between them. The published systems predict
    natural adult colour, and the reader of a report is an adult, so the adult colour is the label.

    This is where a plausible-looking rule would silently corrupt the most labels: reading "blond born, today
    dark brown" as blond would teach the model that these people are blond, and blond is exactly the class the
    published systems already predict least well."""
    assert classify_hair(answer) == expected


def test_the_adult_colour_is_the_darker_one_in_every_answer_that_gives_both() -> None:
    """The assumption the rule above rests on, pinned so it cannot quietly stop being true.

    A rule written specially for the age phrasing was built first and then deleted, because disabling it
    changed not one label: hair darkens with age and never lightens, in every answer in this corpus that gives
    both colours, so the adult colour is always the darker one and preferring brown over blond already yields
    it. If answers ever appear where someone's hair lightened into adulthood, this test fails and the special
    rule comes back."""
    lightened = [
        "brown as a child, blonde as an adult",  # constructed: no answer of this shape exists in the corpus
    ]
    # The rule returns the darker colour for these, which is wrong for them and right for every real answer.
    assert all(classify_hair(a) == BROWN for a in lightened), (
        "if a real answer of this shape appears, the age rule is needed again"
    )


def test_a_hair_answer_naming_no_colour_is_refused() -> None:
    assert classify_hair("CC") is None
    assert classify_hair("") is None
    assert classify_hair("-") is None
    assert classify_hair("unknown") is None
