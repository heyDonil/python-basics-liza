"""Тесты задачи PYB-W3-03 — Ранний return. Не изменять."""
from exercises.w3.pyb_w3_03 import safe_share, first_word, login_message, classify_triangle


def test_safe_share():
    assert safe_share(100, 4) == 25.0
    assert safe_share(100, 0) is None
    assert safe_share(100, -1) is None


def test_first_word():
    assert first_word("добро пожаловать") == "добро"
    assert first_word("") == ""
    assert first_word("   ") == ""
    assert first_word("одно") == "одно"


def test_login_message():
    assert login_message(None) == "гость не найден"
    assert login_message({"name": "Анна", "is_blocked": True}) == "доступ запрещён"
    assert login_message({"name": "Анна", "is_blocked": False}) == "добро пожаловать, Анна"


def test_classify_triangle():
    assert classify_triangle(3, 3, 3) == "равносторонний"
    assert classify_triangle(3, 3, 5) == "равнобедренный"
    assert classify_triangle(3, 4, 5) == "разносторонний"
    assert classify_triangle(1, 1, 10) == "не треугольник"
    assert classify_triangle(0, 1, 1) == "не треугольник"
