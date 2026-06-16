"""Тесты задачи PYB-W1-02 — Булева логика. Не изменять."""
from exercises.w1.pyb_w1_02 import (
    is_even,
    is_adult,
    is_valid_login,
    is_in_range,
    can_book,
    needs_warning,
)


def test_is_even():
    assert is_even(2) is True
    assert is_even(7) is False
    assert is_even(0) is True
    assert is_even(-4) is True


def test_is_adult():
    assert is_adult(18) is True
    assert is_adult(17) is False
    assert is_adult(99) is True


def test_is_valid_login():
    assert is_valid_login("abc") is True
    assert is_valid_login("ab") is False
    assert is_valid_login("a" * 20) is True
    assert is_valid_login("a" * 21) is False


def test_is_in_range():
    assert is_in_range(5, 1, 10) is True
    assert is_in_range(1, 1, 10) is True
    assert is_in_range(10, 1, 10) is True
    assert is_in_range(0, 1, 10) is False
    assert is_in_range(11, 1, 10) is False


def test_can_book():
    assert can_book(True, True, False) is True
    assert can_book(False, True, False) is False
    assert can_book(True, False, False) is False
    assert can_book(True, True, True) is False


def test_needs_warning():
    assert needs_warning(2.9, 100) is True
    assert needs_warning(4.5, 3) is True
    assert needs_warning(4.5, 100) is False
    assert needs_warning(3, 5) is False
