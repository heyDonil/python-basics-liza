"""Тесты задачи PYB-W2-09 — break и continue. Не изменять."""
from exercises.w2.pyb_w2_09 import find_room, sum_until_zero, skip_negatives, first_valid_email, has_pair_summing_to


ROOMS = [
    {"number": 101, "status": "busy"},
    {"number": 102, "status": "free"},
    {"number": 103, "status": "free"},
]


def test_find_room():
    assert find_room(ROOMS, "free") == 102
    assert find_room(ROOMS, "busy") == 101
    assert find_room(ROOMS, "repair") is None
    assert find_room([], "free") is None


def test_sum_until_zero():
    assert sum_until_zero([3, 5, 0, 100]) == 8
    assert sum_until_zero([0, 1]) == 0
    assert sum_until_zero([1, 2]) == 3


def test_skip_negatives():
    assert skip_negatives([1, -2, 3]) == 4
    assert skip_negatives([-1, -2]) == 0
    assert skip_negatives([]) == 0


def test_first_valid_email():
    assert first_valid_email(["приве", "a@b.ru"]) == "a@b.ru"
    assert first_valid_email(["нет", "тоже@нет"]) is None
    assert first_valid_email([]) is None


def test_has_pair_summing_to():
    assert has_pair_summing_to([1, 2, 3], 5) is True
    assert has_pair_summing_to([1, 2, 3], 7) is False
    assert has_pair_summing_to([5], 10) is False
    assert has_pair_summing_to([5, 5], 10) is True
