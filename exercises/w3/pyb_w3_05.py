"""PYB-W3-05 — Функции вызывают функции.

Большая задача собирается из маленьких функций. Используй функции
этого же файла — не дублируй их логику.
Шпаргалка:
    def big(x):
        return small(x) + 1   # функции зовут друг друга
    # Не копируй логику соседней функции — ВЫЗОВИ её

Проверка: pytest tests/w3/test_pyb_w3_05.py
"""


def nights_price(price_per_night, nights):
    """Верни стоимость проживания: цена за ночь * ночи."""
    raise NotImplementedError


def discounted(amount, percent):
    """Верни сумму со скидкой percent %, округлённую до 2 знаков."""
    raise NotImplementedError


def booking_price(price_per_night, nights, discount_percent):
    """Верни итоговую цену бронирования: стоимость проживания со скидкой.

    Обязательно используй nights_price и discounted.
    """
    raise NotImplementedError


def is_vip(total_spent):
    """VIP — гость, потративший от 100000."""
    raise NotImplementedError


def personal_discount(total_spent):
    """Верни персональную скидку гостя: VIP — 15, иначе 5.

    Используй is_vip.
    """
    raise NotImplementedError


def checkout(price_per_night, nights, total_spent):
    """Верни итоговую цену с персональной скидкой гостя.

    Собери из booking_price и personal_discount.
    """
    raise NotImplementedError
