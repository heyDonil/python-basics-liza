"""PYB-W2-01 — Условия: if и else.

Базовое ветвление: одно условие — два исхода.
Шпаргалка:
    if условие:
        ...      # выполнится, если условие истинно
    else:
        ...      # иначе
    # return внутри if сразу выходит из функции

Проверка: pytest tests/w2/test_pyb_w2_01.py
"""


def abs_value(number):
    """Верни модуль числа: отрицательное превращается в положительное.

    Встроенную функцию abs использовать нельзя — напиши через if.
    """
    raise NotImplementedError


def bigger(a, b):
    """Верни большее из двух чисел. Если равны — верни любое.

    Встроенную функцию max использовать нельзя.
    """
    raise NotImplementedError


def ticket_price(age):
    """Билет в музей: до 18 лет (не включая) — 0 рублей, остальным — 500."""
    raise NotImplementedError


def delivery_cost(order_total):
    """Доставка бесплатна при заказе от 3000 рублей, иначе стоит 299."""
    raise NotImplementedError


def parity_word(number):
    """Верни строку "чётное" или "нечётное" в зависимости от числа."""
    raise NotImplementedError
