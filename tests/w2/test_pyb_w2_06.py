"""Тесты задачи PYB-W2-06 — Цикл for: обход строк. Не изменять."""
from exercises.w2.pyb_w2_06 import count_vowels, only_digits, hide_email_name, first_digit, is_palindrome


def test_count_vowels():
    assert count_vowels("отель") == 2
    assert count_vowels("HOTEL") == 2
    assert count_vowels("кркрк") == 0
    assert count_vowels("") == 0


def test_only_digits():
    assert only_digits("заказ №42-7") == "427"
    assert only_digits("без цифр") == ""
    assert only_digits("2026") == "2026"


def test_hide_email_name():
    assert hide_email_name("guest@mail.ru") == "*****@mail.ru"
    assert hide_email_name("a@b.ru") == "*@b.ru"


def test_first_digit():
    assert first_digit("комната 47") == "4"
    assert first_digit("нет цифр") is None
    assert first_digit("7а8") == "7"


def test_is_palindrome():
    assert is_palindrome("шалаш") is True
    assert is_palindrome("Шалаш") is True
    assert is_palindrome("отель") is False
    assert is_palindrome("") is True
