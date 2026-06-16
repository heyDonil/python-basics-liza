"""PYB-W4-07 — Декораторы: основы.

Декоратор — функция, принимающая функцию и возвращающая обёртку:

    def deco(func):
        def wrapper(*args, **kwargs):
            ...
            return func(*args, **kwargs)
        return wrapper

Шпаргалка:
    def deco(func):                      # декоратор получает функцию...
        def wrapper(*args, **kwargs):    # ...и возвращает обёртку
            ...                          # до вызова
            result = func(*args, **kwargs)
            ...                          # после вызова
            return result
        return wrapper

Проверка: pytest tests/w4/test_pyb_w4_07.py
"""


def twice(func):
    """Декоратор: вызывает функцию ДВАЖДЫ с теми же аргументами
    и возвращает результат второго вызова."""
    raise NotImplementedError


def stringify(func):
    """Декоратор: превращает результат функции в строку (str)."""
    raise NotImplementedError


def non_negative(func):
    """Декоратор: если функция вернула отрицательное число — верни 0 вместо него."""
    raise NotImplementedError


def with_greeting(func):
    """Декоратор для функций, возвращающих имя: оборачивает результат
    в "Привет, <имя>!"."""
    raise NotImplementedError
