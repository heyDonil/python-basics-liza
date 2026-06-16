"""Тесты задачи PYB-W2-04 — Цикл for: счётчики и накопители. Не изменять."""
from exercises.w2.pyb_w2_04 import total, count_positive, smallest, total_string_length, count_matching


def test_total():
    assert total([1, 2, 3]) == 6
    assert total([]) == 0
    assert total([-1, 1]) == 0


def test_count_positive():
    assert count_positive([1, -2, 3, 0]) == 2
    assert count_positive([-1, -2]) == 0
    assert count_positive([]) == 0


def test_smallest():
    assert smallest([3, 1, 2]) == 1
    assert smallest([5]) == 5
    assert smallest([-1, -7, 0]) == -7


def test_total_string_length():
    assert total_string_length(["спа", "wifi"]) == 7
    assert total_string_length([]) == 0
    assert total_string_length([""]) == 0


def test_count_matching():
    assert count_matching([1, 2, 2, 3, 2], 2) == 3
    assert count_matching(["a", "b"], "c") == 0
