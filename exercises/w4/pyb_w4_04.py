"""PYB-W4-04 — *args: переменное число аргументов.

def f(*args) — внутри args это кортеж всех позиционных аргументов.
Шпаргалка:
    def f(*args):       # любое число позиционных аргументов
        ...             # args внутри — КОРТЕЖ
    f(1, 2, 3)   # args == (1, 2, 3)
    sum(args), len(args)
    def g(title, *prices):   # обычный параметр + хвост

Проверка: pytest tests/w4/test_pyb_w4_04.py
"""


def total_of(*amounts):
    """Верни сумму всех переданных чисел. Без аргументов -> 0."""
    raise NotImplementedError


def longest(*words):
    """Верни самое длинное из переданных слов. При равенстве — первое из таких."""
    raise NotImplementedError


def average(*numbers):
    """Верни среднее переданных чисел, округлённое до 2 знаков.

    Без аргументов -> 0.
    """
    raise NotImplementedError


def count_truthy(*values):
    """Посчитай, сколько из переданных значений «истинны» (bool(v) == True)."""
    raise NotImplementedError


def receipt_line(title, *prices):
    """Первый аргумент — название, дальше любое число цен.

    Верни строку "<title>: <сумма цен>".
    Например: receipt_line("Номер", 2500, 500) -> "Номер: 3000"
    """
    raise NotImplementedError
