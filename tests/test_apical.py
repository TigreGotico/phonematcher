"""The apical and laminal marks, and the guard that adding [apical] changed no earlier value."""
import json
from pathlib import Path

import pytest

from phonematcher import feature_distance, vectorize_phones
from phonematcher.features import FEATURES, WEIGHTS

APICAL = FEATURES.index("apical")
NAMES = Path(__file__).parent / "data" / "features-first40-names.json"
FROZEN = Path(__file__).parent / "data" / "features-first36.tsv"
TABLE = Path(__file__).parent.parent / "phonematcher" / "data" / "features.json"


@pytest.mark.parametrize("bare", ["s", "t", "n", "ɾ"])
def test_apical_and_laminal_differ_from_the_bare_letter_and_from_each_other(bare):
    apical, laminal = bare + "̺", bare + "̻"
    half = WEIGHTS[APICAL] / 2 / 9.5
    assert feature_distance(apical, bare) == pytest.approx(half)
    assert feature_distance(laminal, bare) == pytest.approx(half + 0.125 / 9.5)
    assert feature_distance(apical, laminal) == pytest.approx(2 * half + 0.125 / 9.5)


def test_apical_is_zero_unless_a_mark_sets_it():
    assert vectorize_phones("s")[APICAL] is None
    assert vectorize_phones("s̺")[APICAL] is True
    assert vectorize_phones("s̻")[APICAL] is False


def test_a_pair_that_apical_does_not_separate_keeps_its_distance():
    assert feature_distance("s", "z") == pytest.approx(0.125 / 9.5)


def test_the_first_40_columns_of_every_phone_equal_the_frozen_table():
    rows = [line.rstrip("\n").split("\t") for line in FROZEN.read_text(encoding="utf-8").splitlines()]
    letters = {True: "+", False: "-", None: "0"}
    assert len(rows) == 6317
    moved = [p for p, v in rows if "".join(letters[x] for x in vectorize_phones(p)[:36]) != v
             or vectorize_phones(p)[36:40] != (None,) * 4]
    assert moved == []
    assert all(len(vectorize_phones(p)) == 41 for p, _ in rows)


def test_the_first_40_names_are_the_frozen_names_and_apical_is_last():
    assert FEATURES[:40] == tuple(json.loads(NAMES.read_text(encoding="utf-8")))
    assert FEATURES[40:] == ("apical",)
    assert WEIGHTS[:36] == tuple(json.loads(TABLE.read_text(encoding="utf-8"))["weights"])


def test_a_toned_vowel_keeps_its_tone_block_and_apical_stays_zero():
    vec = vectorize_phones("a\u02e5")
    assert vec[36:40] == (True, 1.0, 1.0, 1.0) and vec[40] is None
