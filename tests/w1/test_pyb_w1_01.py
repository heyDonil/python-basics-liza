"""Тесты задачи PYB-W1-01 — Числа: арифметика и округление. Не изменять."""
from exercises.w1.pyb_w1_01 import (
    rectangle_area,
    celsius_to_fahrenheit,
    apply_discount,
    split_minutes,
    average_of_three,
)


def test_rectangle_area():
    assert rectangle_area(3, 4) == 12
    assert rectangle_area(5, 5) == 25
    assert rectangle_area(2.5, 4) == 10.0


def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212
    assert celsius_to_fahrenheit(-40) == -40


def test_apply_discount():
    assert apply_discount(1000, 15) == 850.0
    assert apply_discount(100, 0) == 100.0
    assert apply_discount(99.98, 50) == 49.99
    assert apply_discount(333, 33) == 223.11


def test_split_minutes():
    assert split_minutes(125) == (2, 5)
    assert split_minutes(60) == (1, 0)
    assert split_minutes(59) == (0, 59)
    assert split_minutes(0) == (0, 0)


def test_average_of_three():
    assert average_of_three(1, 2, 3) == 2.0
    assert average_of_three(1, 1, 2) == 1.3
    assert average_of_three(10, 0, 5) == 5.0
