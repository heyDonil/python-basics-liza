"""Тесты задачи PYB-W1-18 — Разбор пользовательского ввода. Не изменять."""
from exercises.w1.pyb_w1_18 import (
    parse_age,
    parse_yes_no,
    is_valid_price,
    percent_to_fraction,
    clean_int,
)


def test_parse_age():
    assert parse_age("25") == 25
    assert parse_age(" 25 ") == 25
    assert parse_age("25 лет") is None
    assert parse_age("abc") is None
    assert parse_age("") is None


def test_parse_yes_no():
    assert parse_yes_no("да") is True
    assert parse_yes_no(" ДА ") is True
    assert parse_yes_no("нет") is False
    assert parse_yes_no("Нет") is False
    assert parse_yes_no("может быть") is None


def test_is_valid_price():
    assert is_valid_price("250") is True
    assert is_valid_price("99.90") is True
    assert is_valid_price("1.2.3") is False
    assert is_valid_price("") is False
    assert is_valid_price("abc") is False


def test_percent_to_fraction():
    assert percent_to_fraction("15%") == 0.15
    assert percent_to_fraction("100%") == 1.0
    assert percent_to_fraction("7.5%") == 0.075


def test_clean_int():
    assert clean_int("  42  ") == 42
    assert clean_int("7") == 7
