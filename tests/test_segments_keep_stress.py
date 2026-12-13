"""``segments(keep_stress=True)`` returns ``ˈ`` and ``ˌ`` as items where they are written.

Expected lists are the default output of the same string with the marks inserted by hand.
"""
import pytest

from phonematcher import segments


def test_primary_stress_marks_are_items_before_their_syllable():
    assert segments("ˈola, ˈbõ ˈdia", keep_stress=True) == ["ˈ", "o", "l", "a", ",", " ", "ˈ", "b", "õ", " ", "ˈ", "d", "i", "a"]


def test_secondary_stress_mark_is_an_item():
    assert segments("ˈola ˌbõ", keep_stress=True) == ["ˈ", "o", "l", "a", " ", "ˌ", "b", "õ"]


def test_tone_stays_on_its_vowel_across_a_stress_mark():
    assert segments("ˈma˥ˈta˧", keep_stress=True) == ["ˈ", "m", "a˥", "ˈ", "t", "a˧"]


def test_syllable_dot_is_dropped_with_keep_stress():
    assert segments("ˈo.la", keep_stress=True) == ["ˈ", "o", "l", "a"]


def test_default_output_has_no_stress_marks():
    assert segments("ˈola, ˈbõ ˈdia") == ["o", "l", "a", ",", " ", "b", "õ", " ", "d", "i", "a"]
    assert segments("ˈola ˌbõ") == ["o", "l", "a", " ", "b", "õ"]
    assert segments("ˈma˥ˈta˧") == ["m", "a˥", "t", "a˧"]


TRICKY = ["ˈⁿdaa", "ˈᵐba", "ˈː", "ˈ̃", "a˥ˈ", "t͡ˈʃ", "ˈt͡ʃ", "a͡ˈi", "ˈ", "ˈˌ", "ˈ˥a", "ma˥ˈta", "ᵐˈb", "ˈᵐb", "a ˈ b", "ˈ.a", "ma˥ˈ ta", "ˈa˥ː", "tam˧˧ˈ"]


def test_prenasal_stays_with_its_consonant_after_a_stress_mark():
    assert segments("ˈⁿdaa", keep_stress=True) == ["ˈ", "ⁿd", "a", "a"]
    assert segments("ˈᵐba", keep_stress=True) == ["ˈ", "ᵐb", "a"]


def test_tone_moves_back_onto_its_vowel_before_a_later_mark():
    assert segments("ma˥ˈta", keep_stress=True) == ["m", "a˥", "ˈ", "t", "a"]


@pytest.mark.parametrize("text", TRICKY)
def test_dropping_the_stress_items_gives_the_default_output(text):
    kept = segments(text, keep_stress=True)
    assert [s for s in kept if s not in ("ˈ", "ˌ")] == segments(text)
