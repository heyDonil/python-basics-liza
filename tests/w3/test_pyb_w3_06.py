"""Тесты задачи PYB-W3-06 — try/except: основы. Не изменять."""
from exercises.w3.pyb_w3_06 import safe_divide, parse_int, get_element, get_setting, average_or_zero


def test_safe_divide():
    assert safe_divide(10, 4) == 2.5
    assert safe_divide(10, 0) is None


def test_parse_int():
    assert parse_int("42") == 42
    assert parse_int("abc") is None
    assert parse_int("-7") == -7


def test_get_element():
    assert get_element([10, 20], 1) == 20
    assert get_element([10], 5) == "нет такого"
    assert get_element([], 0) == "нет такого"


def test_get_setting():
    assert get_setting({"debug": True}, "debug") is True
    assert get_setting({}, "debug") == "не задано"


def test_average_or_zero():
    assert average_or_zero([2, 4]) == 3.0
    assert average_or_zero([]) == 0
