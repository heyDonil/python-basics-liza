"""Тесты задачи PYB-W2-12 — Практика: проверки списков. Не изменять."""
from exercises.w2.pyb_w2_12 import all_in_range, any_negative, is_sorted_ascending, longest_word, count_growth_days


def test_all_in_range():
    assert all_in_range([1, 5, 10], 1, 10) is True
    assert all_in_range([1, 11], 1, 10) is False
    assert all_in_range([], 1, 10) is True


def test_any_negative():
    assert any_negative([1, -2, 3]) is True
    assert any_negative([1, 2]) is False
    assert any_negative([]) is False


def test_is_sorted_ascending():
    assert is_sorted_ascending([1, 2, 2, 3]) is True
    assert is_sorted_ascending([3, 1]) is False
    assert is_sorted_ascending([]) is True
    assert is_sorted_ascending([7]) is True


def test_longest_word():
    assert longest_word(["спа", "ресепшн", "бар"]) == "ресепшн"
    assert longest_word(["aa", "bb"]) == "aa"


def test_count_growth_days():
    assert count_growth_days([100, 120, 110, 130]) == 2
    assert count_growth_days([100]) == 0
    assert count_growth_days([5, 5, 5]) == 0
