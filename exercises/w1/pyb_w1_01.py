"""PYB-W1-01 — Числа: арифметика и округление.

Реализуй функции ниже. Замени `raise NotImplementedError` на свой код.
Шпаргалка:
    x = 7 / 2        # 3.5 — обычное деление (всегда float)
    x = 7 // 2       # 3   — целочисленное деление
    x = 7 % 2        # 1   — остаток от деления
    x = 2 ** 3       # 8   — степень
    round(3.14159, 2)  # 3.14 — округление до 2 знаков

Проверка: pytest tests/w1/test_pyb_w1_01.py
"""


def rectangle_area(width, height):
    """Верни площадь прямоугольника со сторонами width и height."""
    raise NotImplementedError


def celsius_to_fahrenheit(celsius):
    """Переведи температуру из Цельсия в Фаренгейты по формуле F = C * 9/5 + 32."""
    raise NotImplementedError


def apply_discount(price, percent):
    """Верни цену со скидкой percent процентов, округлённую до 2 знаков.

    Например: apply_discount(1000, 15) -> 850.0
    """
    raise NotImplementedError


def split_minutes(total_seconds):
    """Разбей total_seconds на целые минуты и остаток секунд.

    Верни кортеж (минуты, секунды). Используй // и %.
    Например: split_minutes(125) -> (2, 5)
    """
    raise NotImplementedError


def average_of_three(a, b, c):
    """Верни среднее арифметическое трёх чисел, округлённое до 1 знака."""
    raise NotImplementedError
