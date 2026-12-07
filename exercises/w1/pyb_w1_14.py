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
    x = (point_a[0] + point_b[0]) / 2
    y = (point_a[1] + point_b[1]) / 2
    return x, y


def min_and_max(numbers):
    """Верни кортеж (минимум, максимум) из списка чисел."""
    return min(numbers), max(numbers)


def stats(prices):
    """Верни сводку по списку цен — кортеж (минимум, максимум, среднее).

    Среднее округли до 2 знаков.
    """
    return min(prices), max(prices), round(sum(prices) / len(prices), 2)
