"""Тесты задачи PYB-W1-03 — Числа: практические расчёты. Не изменять."""
from exercises.w1.pyb_w1_03 import (
    booking_total,
    change_amount,
    vat_amount,
    convert_currency,
    loyalty_points,
    is_enough_balance,
)


def test_booking_total():
    assert booking_total(2500, 3) == 7500
    assert booking_total(1999.5, 2) == 3999.0


def test_change_amount():
    assert change_amount(5000, 4200) == 800
    assert change_amount(100, 100) == 0


def test_vat_amount():
    assert vat_amount(1200, 20) == 240.0
    assert vat_amount(999, 20) == 199.8
    assert vat_amount(100, 0) == 0.0


def test_convert_currency():
    assert convert_currency(100, 91.5) == 9150.0
    assert convert_currency(0, 91.5) == 0.0
    assert convert_currency(1.5, 91.5) == 137.25


def test_loyalty_points():
    assert loyalty_points(450) == 4
    assert loyalty_points(99) == 0
    assert loyalty_points(100) == 1
    assert isinstance(loyalty_points(450.0), int)


def test_is_enough_balance():
    assert is_enough_balance(1000, 999) is True
    assert is_enough_balance(1000, 1000) is True
    assert is_enough_balance(999, 1000) is False
