"""PYB-W3-09 — Свои классы исключений.

Свой класс ошибки = class MyError(Exception). Ловить его можно отдельно
от встроенных — код становится самодокументируемым.
Шпаргалка:
    class PaymentError(Exception):    # свой тип ошибки
        pass

    raise PaymentError("недостаточно средств")
    try:
        ...
    except PaymentError:    # ловится отдельно от встроенных
        ...

Проверка: pytest tests/w3/test_pyb_w3_09.py
"""


class RoomUnavailableError(Exception):
    """Номер недоступен для бронирования."""


class PaymentError(Exception):
    """Ошибка оплаты."""


def reserve_room(room):
    """room — словарь {"number": int, "status": str}.

    Если status != "free" — брось RoomUnavailableError с сообщением
    "номер <number> занят". Иначе верни словарь с status="reserved"
    (НОВЫЙ словарь, исходный не меняй).
    """
    raise NotImplementedError


def charge(balance, amount):
    """Спиши amount с баланса и верни остаток.

    Если средств не хватает — брось PaymentError("недостаточно средств").
    """
    raise NotImplementedError


def book_and_pay(room, balance, price):
    """Забронируй номер и спиши оплату: верни кортеж (новый_room, новый_баланс).

    Используй reserve_room и charge — их исключения должны «пролетать» наружу
    как есть (не лови их здесь).
    """
    raise NotImplementedError


def try_book(room, balance, price):
    """Как book_and_pay, но с обработкой: верни строку-итог.

    Успех -> "забронировано"; RoomUnavailableError -> "выберите другой номер";
    PaymentError -> "пополните счёт".
    """
    raise NotImplementedError
