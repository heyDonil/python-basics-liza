"""Тесты задачи PYB-W5-09 — classmethod и staticmethod. Не изменять."""
from exercises.w5.pyb_w5_09 import Booking, Price


def test_booking_from_string():
    b = Booking.from_string("Сочи:3")
    assert isinstance(b, Booking)
    assert b.city == "Сочи"
    assert b.nights == 3


def test_booking_is_valid_nights():
    assert Booking.is_valid_nights(1) is True
    assert Booking.is_valid_nights(30) is True
    assert Booking.is_valid_nights(0) is False
    assert Booking.is_valid_nights(31) is False


def test_price_from_kopecks():
    p = Price.from_kopecks(159900)
    assert isinstance(p, Price)
    assert p.rub == 1599.0


def test_price_with_vat():
    assert Price.with_vat(100) == 120.0
    assert Price.with_vat(99.5) == 119.4
