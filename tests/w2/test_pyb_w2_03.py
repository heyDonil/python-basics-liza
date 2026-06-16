"""Тесты задачи PYB-W2-03 — Условия: составные и вложенные. Не изменять."""
from exercises.w2.pyb_w2_03 import can_check_in, shipping_zone, room_label, password_strength, is_leap_year


def test_can_check_in():
    assert can_check_in(True, 25, False) is True
    assert can_check_in(True, 15, True) is True
    assert can_check_in(True, 15, False) is False
    assert can_check_in(False, 25, False) is False


def test_shipping_zone():
    assert shipping_zone("Москва", 1500) == "локальная"
    assert shipping_zone("Москва", 999) == "недоступна"
    assert shipping_zone("Санкт-Петербург", 1000) == "локальная"
    assert shipping_zone("Казань", 5000) == "федеральная"
    assert shipping_zone("Казань", 4999) == "недоступна"


def test_room_label():
    assert room_label(1, True) == "сад"
    assert room_label(8, True) == "вид на город"
    assert room_label(3, False) == "без окна"
    assert room_label(1, False) == "без окна"
    assert room_label(5, True) == "стандарт"


def test_password_strength():
    assert password_strength("abc") == "слабый"
    assert password_strength("abcdefgh") == "средний"
    assert password_strength("12345678") == "средний"
    assert password_strength("abc12345") == "сильный"


def test_is_leap_year():
    assert is_leap_year(2024) is True
    assert is_leap_year(2023) is False
    assert is_leap_year(1900) is False
    assert is_leap_year(2000) is True
