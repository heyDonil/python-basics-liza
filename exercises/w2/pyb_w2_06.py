"""PYB-W2-06 — Цикл for: обход строк.

Строка — тоже последовательность: по ней можно идти циклом посимвольно.
Шпаргалка:
    for ch in "abc":      # строка перебирается посимвольно
        ...
    ch.isdigit()          # символ — цифра?
    result = ""           # накапливать можно и строку
    result += ch

Проверка: pytest tests/w2/test_pyb_w2_06.py
"""

VOWELS = "аеёиоуыэюяaeiouy"


def count_vowels(text):
    """Посчитай гласные буквы в строке (русские и английские, без учёта регистра).

    Множество гласных уже задано в константе VOWELS.
    """
    raise NotImplementedError


def only_digits(text):
    """Верни строку только из цифр исходной строки.

    Например: only_digits("заказ №42-7") -> "427"
    """
    raise NotImplementedError


def hide_email_name(email):
    """Замаскируй имя в почте: всё до "@" замени звёздочками (по одной на символ).

    Например: hide_email_name("guest@mail.ru") -> "*****@mail.ru"
    """
    raise NotImplementedError


def first_digit(text):
    """Верни первую цифру в строке (как строку). Если цифр нет — верни None."""
    raise NotImplementedError


def is_palindrome(text):
    """Верни True, если строка читается одинаково в обе стороны.

    Регистр не учитывается: "Шалаш" — палиндром.
    """
    raise NotImplementedError
