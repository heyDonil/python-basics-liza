"""Тесты задачи PYB-W1-08 — Списки: срезы и сортировка. Не изменять."""
from exercises.w1.pyb_w1_08 import (
    first_five,
    every_second,
    reversed_copy,
    sorted_ascending,
    top_three,
    cheapest_and_priciest,
)


def test_first_five():
    assert first_five([1, 2, 3, 4, 5, 6, 7]) == [1, 2, 3, 4, 5]
    assert first_five([1, 2]) == [1, 2]


def test_every_second():
    assert every_second([1, 2, 3, 4, 5]) == [1, 3, 5]
    assert every_second(["a", "b"]) == ["a"]


def test_reversed_copy():
    src = [1, 2, 3]
    assert reversed_copy(src) == [3, 2, 1]
    assert src == [1, 2, 3], "исходный список не должен меняться"


def test_sorted_ascending():
    src = [3, 1, 2]
    assert sorted_ascending(src) == [1, 2, 3]
    assert src == [3, 1, 2], "исходный список не должен меняться"


def test_top_three():
    assert top_three([4, 9, 7, 5]) == [9, 7, 5]
    assert top_three([1, 2, 3]) == [3, 2, 1]


def test_cheapest_and_priciest():
    assert cheapest_and_priciest([2500, 1200, 9900]) == (1200, 9900)
    assert cheapest_and_priciest([500]) == (500, 500)
