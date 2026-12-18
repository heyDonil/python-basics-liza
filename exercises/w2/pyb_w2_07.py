"""PYB-W2-07 — Цикл while: основы.

while крутится, пока условие истинно. Следи, чтобы условие
когда-нибудь стало ложным — иначе цикл бесконечный.
Шпаргалка:
    while условие:        # крутится, ПОКА истинно
        ...
    n //= 10     # то же, что n = n // 10
    n % 10       # последняя цифра числа
    # Внутри цикла что-то должно менять условие — иначе зависнет

Проверка: pytest tests/w2/test_pyb_w2_07.py
"""
from unittest import result


def digits_count(number):
    """Посчитай количество цифр в положительном целом числе.

    Строкой пользоваться нельзя — дели на 10 в цикле while.
    Например: digits_count(4207) -> 4
    """
    count = 0
    while number > 0:
        number //= 10
        count += 1
    return count



def halvings_to_one(number):
    """Сколько раз нужно поделить число нацело на 2, чтобы получить 1?

    Например: halvings_to_one(8) -> 3 (8 -> 4 -> 2 -> 1)
    """
    result = 0
    while number > 1:
        number //= 2
        result += 1
    return result


def grow_to_target(start, percent, target):
    """Вклад start растёт на percent процентов в год. Через сколько лет
    он достигнет target (станет >= target)?

    Например: grow_to_target(1000, 100, 4000) -> 2
    """
    years = 0
    while start < target:
        start *= (1+ percent / 100)
        years += 1
    return years


def digit_sum(number):
    """Верни сумму цифр положительного целого числа.

    Без строк: % 10 даёт последнюю цифру, // 10 отбрасывает её.
    Например: digit_sum(427) -> 13
    """
    sum = 0
    while number > 0:
        last_digit = number % 10
        sum += last_digit
        number //= 10
    return sum
