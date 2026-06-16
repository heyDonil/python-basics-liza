"""PYB-W1-04 — Строки: индексы и срезы.

Решай через индексы и срезы (s[i], s[a:b], s[::-1]), без циклов.
Шпаргалка:
    s = "python"
    s[0]      # "p" — первый символ (индексы с нуля)
    s[-1]     # "n" — последний
    s[:3]     # "pyt" — первые три
    s[1:-1]   # "ytho" — без первого и последнего
    s[::-1]   # "nohtyp" — разворот
    s[len(s) // 2]   # средний символ

Проверка: pytest tests/w1/test_pyb_w1_04.py
"""


def first_char(text):
    """Верни первый символ строки."""
    raise NotImplementedError


def last_char(text):
    """Верни последний символ строки. Используй отрицательный индекс."""
    raise NotImplementedError


def first_three(text):
    """Верни первые три символа строки."""
    raise NotImplementedError


def drop_first_and_last(text):
    """Верни строку без первого и последнего символа."""
    raise NotImplementedError


def reverse_text(text):
    """Верни строку задом наперёд. Используй срез с шагом."""
    raise NotImplementedError


def middle_char(text):
    """Верни средний символ строки нечётной длины.

    Например: middle_char("отель") -> "е"
    """
    raise NotImplementedError
