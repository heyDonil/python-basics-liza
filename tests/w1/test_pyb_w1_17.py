"""Тесты задачи PYB-W1-17 — Приведение типов. Не изменять."""
from exercises.w1.pyb_w1_17 import (
    str_to_int,
    str_to_float,
    number_to_str,
    truncate,
    is_truthy,
    digits_to_number,
)


def test_str_to_int():
    assert str_to_int("42") == 42
    assert str_to_int("-7") == -7
    assert isinstance(str_to_int("0"), int)


def test_str_to_float():
    assert str_to_float("199.99") == 199.99
    assert str_to_float("3") == 3.0
    assert isinstance(str_to_float("1"), float)


def test_number_to_str():
    assert number_to_str(42) == "42"
    assert number_to_str(3.5) == "3.5"


def test_truncate():
    assert truncate(3.99) == 3
    assert truncate(3.01) == 3
    assert truncate(-2.7) == -2
    assert isinstance(truncate(1.5), int)


def test_is_truthy():
    assert is_truthy(0) is False
    assert is_truthy("") is False
    assert is_truthy([]) is False
    assert is_truthy(None) is False
    assert is_truthy(7) is True
    assert is_truthy("текст") is True
    assert is_truthy([0]) is True


def test_digits_to_number():
    assert digits_to_number(["1", "0", "5"]) == 105
    assert digits_to_number(["7"]) == 7
    assert isinstance(digits_to_number(["1", "2"]), int)
