"""Тесты задачи PYB-W2-07 — Цикл while: основы. Не изменять."""
from exercises.w2.pyb_w2_07 import digits_count, halvings_to_one, grow_to_target, digit_sum


def test_digits_count():
    assert digits_count(4207) == 4
    assert digits_count(7) == 1
    assert digits_count(10) == 2


def test_halvings_to_one():
    assert halvings_to_one(8) == 3
    assert halvings_to_one(1) == 0
    assert halvings_to_one(7) == 2


def test_grow_to_target():
    assert grow_to_target(1000, 100, 4000) == 2
    assert grow_to_target(1000, 10, 1000) == 0
    assert grow_to_target(100, 50, 150) == 1


def test_digit_sum():
    assert digit_sum(427) == 13
    assert digit_sum(5) == 5
    assert digit_sum(1000) == 1
