"""Тесты задачи PYB-W3-01 — Функции: параметры и возврат. Не изменять."""
from exercises.w3.pyb_w3_01 import square, full_name, circle_area, is_long_stay, repeat_word


def test_square():
    assert square(4) == 16
    assert square(-3) == 9
    assert square(0) == 0


def test_full_name():
    assert full_name("Иван", "Петров") == "Иван Петров"
    assert full_name("Anna", "Lee") == "Anna Lee"


def test_circle_area():
    assert circle_area(1) == 3.14
    assert circle_area(2) == 12.57
    assert circle_area(0) == 0.0


def test_is_long_stay():
    assert is_long_stay(7) is True
    assert is_long_stay(6) is False
    assert is_long_stay(30) is True


def test_repeat_word():
    assert repeat_word("эй", 3) == "эй-эй-эй"
    assert repeat_word("раз", 1) == "раз"
