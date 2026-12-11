"""PYB-W1-14 — Кортежи: применение.

Кортежи удобны, когда функция возвращает несколько значений сразу.
Шпаргалка:
    def f():
        return 1, 2        # функция возвращает кортеж
    divmod(17, 5)          # (3, 2) — частное и остаток разом
    y, m, d = "2026-06-03".split("-")   # распаковка после split
    int(y)                 # строки -> числа

Проверка: pytest tests/w1/test_pyb_w1_14.py
"""
from shlex import split


def div_and_mod(a, b):
    """Верни кортеж (частное, остаток) от целочисленного деления a на b.

    Подсказка: есть встроенная функция divmod.
    """
    return divmod(a, b)


def parse_date(date_str):
    """Разбери дату формата "2026-06-03" и верни кортеж целых чисел (год, месяц, день).

    Например: parse_date("2026-06-03") -> (2026, 6, 3)
    """
    return tuple(map(int, date_str.split('-')))
def midpoint(point_a, point_b):
    """Верни середину отрезка между двумя точками-кортежами (x, y).

    Например: midpoint((0, 0), (4, 2)) -> (2.0, 1.0)
    """
    x1, y1 = point_a
    x2, y2 = point_b
    return ((x1 + x2) / 2, (y1 + y2) / 2)

def min_and_max(numbers):
    """Верни кортеж (минимум, максимум) из списка чисел."""
    return min(numbers), max(numbers)

def stats(prices):
    """Верни сводку по списку цен — кортеж (минимум, максимум, среднее).

    Среднее округли до 2 знаков.
    """
    return min(prices), max(prices), round(sum(prices) / len(prices), 2)