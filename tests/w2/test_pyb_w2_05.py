"""Тесты задачи PYB-W2-05 — Цикл for: range. Не изменять."""
from exercises.w2.pyb_w2_05 import numbers_up_to, sum_up_to, even_numbers, countdown, multiplication_column


def test_numbers_up_to():
    assert numbers_up_to(4) == [1, 2, 3, 4]
    assert numbers_up_to(1) == [1]
    assert numbers_up_to(0) == []


def test_sum_up_to():
    assert sum_up_to(10) == 55
    assert sum_up_to(1) == 1
    assert sum_up_to(0) == 0


def test_even_numbers():
    assert even_numbers(3, 9) == [4, 6, 8]
    assert even_numbers(2, 2) == [2]
    assert even_numbers(3, 3) == []


def test_countdown():
    assert countdown(3) == [3, 2, 1]
    assert countdown(1) == [1]
    assert countdown(0) == []


def test_multiplication_column():
    assert multiplication_column(3) == [
        "3 x 1 = 3", "3 x 2 = 6", "3 x 3 = 9", "3 x 4 = 12", "3 x 5 = 15",
    ]
    assert multiplication_column(1)[0] == "1 x 1 = 1"
