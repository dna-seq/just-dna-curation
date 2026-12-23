"""`classify` against the answers people actually gave, taken verbatim from openSNP's eye-colour field.

Every string here was typed by a person into a public database and appears in the 2025 dump, except the one
marked as constructed below, which exists because no real answer exercises the guard it tests. The counts beside
the plain ones are how often that exact answer occurs among users who also have a genotype file, so a change
that moves one of them moves that many rows of training data.
"""

from __future__ import annotations

import pytest

from just_dna_curation.colour_labels import BLUE, BROWN, INTERMEDIATE, classify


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
