"""PYB-W1-03 — Числа: практические расчёты.

Сценарии из жизни сервиса бронирования отелей.
Шпаргалка:
    total = price * nights          # умножение
    points = int(total // 100)      # сколько ПОЛНЫХ сотен
    vat = round(price * 20 / 100, 2)  # процент от суммы

Проверка: pytest tests/w1/test_pyb_w1_03.py
"""


def booking_total(price_per_night, nights):
    """Верни полную стоимость проживания: цена за ночь * количество ночей."""
    raise NotImplementedError


def change_amount(paid, cost):
    """Гость оплатил наличными. Верни сдачу: paid - cost."""
    raise NotImplementedError


def vat_amount(price, vat_percent):
    """Верни размер НДС в цене, округлённый до 2 знаков.

    НДС = price * vat_percent / 100.
    Например: vat_amount(1200, 20) -> 240.0
    """
    raise NotImplementedError


def convert_currency(amount, rate):
    """Переведи сумму в другую валюту по курсу rate, округли до 2 знаков.

    Например: convert_currency(100, 91.5) -> 9150.0
    """
    raise NotImplementedError


def loyalty_points(total):
    """Начисли бонусные баллы: 1 балл за каждые полные 100 рублей чека.

    Верни целое число. Например: loyalty_points(450) -> 4
    """
    raise NotImplementedError


def is_enough_balance(balance, price):
    """Верни True, если на балансе хватает средств на покупку (balance >= price)."""
    raise NotImplementedError
