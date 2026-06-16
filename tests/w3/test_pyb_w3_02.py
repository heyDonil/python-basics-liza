"""Тесты задачи PYB-W3-02 — Параметры по умолчанию. Не изменять."""
from exercises.w3.pyb_w3_02 import greet, book_room, power, final_price, make_tag


def test_greet():
    assert greet("Анна") == "Привет, Анна!"
    assert greet("Анна", "Здравствуйте") == "Здравствуйте, Анна!"


def test_book_room():
    assert book_room("люкс") == "люкс: 1 ноч."
    assert book_room("стандарт", 3) == "стандарт: 3 ноч."


def test_power():
    assert power(3) == 9
    assert power(2, 10) == 1024
    assert power(5, 1) == 5


def test_final_price():
    assert final_price(1000) == 1200.0
    assert final_price(1000, 10) == 1080.0
    assert final_price(1000, 0, 0) == 1000.0


def test_make_tag():
    assert make_tag("хит") == "<b>хит</b>"
    assert make_tag("хит", "i") == "<i>хит</i>"
