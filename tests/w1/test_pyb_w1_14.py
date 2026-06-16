"""Тесты задачи PYB-W1-14 — Кортежи: применение. Не изменять."""
from exercises.w1.pyb_w1_14 import (
    div_and_mod,
    parse_date,
    midpoint,
    min_and_max,
    stats,
)


def test_div_and_mod():
    assert div_and_mod(17, 5) == (3, 2)
    assert div_and_mod(10, 2) == (5, 0)


def test_parse_date():
    assert parse_date("2026-06-03") == (2026, 6, 3)
    assert parse_date("1999-12-31") == (1999, 12, 31)


def test_midpoint():
    assert midpoint((0, 0), (4, 2)) == (2.0, 1.0)
    assert midpoint((1, 1), (1, 1)) == (1.0, 1.0)


def test_min_and_max():
    assert min_and_max([3, 1, 4, 1, 5]) == (1, 5)
    assert min_and_max([7]) == (7, 7)


def test_stats():
    assert stats([100, 200, 250]) == (100, 250, 183.33)
    assert stats([50]) == (50, 50, 50.0)
