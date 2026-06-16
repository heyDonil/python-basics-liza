"""Тесты задачи PYB-W1-09 — Обработка списков. Не изменять."""
from exercises.w1.pyb_w1_09 import (
    total_price,
    average_rating,
    with_discount,
    names_upper,
    only_positive,
    affordable,
)


def test_total_price():
    assert total_price([100, 200, 300]) == 600
    assert total_price([]) == 0


def test_average_rating():
    assert average_rating([4, 5, 5]) == 4.7
    assert average_rating([3]) == 3.0


def test_with_discount():
    assert with_discount([100, 200], 10) == [90.0, 180.0]
    assert with_discount([99.98], 50) == [49.99]
    assert with_discount([], 10) == []


def test_names_upper():
    assert names_upper(["Анна", "boris"]) == ["АННА", "BORIS"]
    assert names_upper([]) == []


def test_only_positive():
    assert only_positive([-1, 0, 3, -5, 7]) == [3, 7]
    assert only_positive([-1, 0]) == []


def test_affordable():
    assert affordable([2500, 1200, 9900], 3000) == [2500, 1200]
    assert affordable([5000], 3000) == []
