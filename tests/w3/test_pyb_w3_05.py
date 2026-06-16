"""Тесты задачи PYB-W3-05 — Функции вызывают функции. Не изменять."""
from exercises.w3.pyb_w3_05 import nights_price, discounted, booking_price, is_vip, personal_discount, checkout


def test_nights_price():
    assert nights_price(2500, 3) == 7500
    assert nights_price(1000, 1) == 1000


def test_discounted():
    assert discounted(1000, 15) == 850.0
    assert discounted(1000, 0) == 1000.0


def test_booking_price():
    assert booking_price(2500, 3, 10) == 6750.0
    assert booking_price(1000, 2, 0) == 2000.0


def test_is_vip():
    assert is_vip(100000) is True
    assert is_vip(99999) is False


def test_personal_discount():
    assert personal_discount(150000) == 15
    assert personal_discount(500) == 5


def test_checkout():
    assert checkout(1000, 2, 150000) == 1700.0
    assert checkout(1000, 2, 0) == 1900.0
