"""PYB-W5-09 — classmethod и staticmethod.

@classmethod получает класс (cls) — удобен для альтернативных конструкторов;
@staticmethod — обычная функция, живущая в классе.
Шпаргалка:
    class Booking:
        @classmethod
        def from_string(cls, text):   # альтернативный конструктор
            ...
            return cls(city, nights)  # cls — это сам класс
        @staticmethod
        def is_valid(n):              # просто функция в классе, без self
            return 1 <= n <= 30
    Booking.from_string("Сочи:3"); Booking.is_valid(5)

Проверка: pytest tests/w5/test_pyb_w5_09.py
"""


class Booking:
    """Бронирование.

    __init__(city, nights).

    @classmethod from_string(cls, text): разбирает "Сочи:3" -> Booking("Сочи", 3).

    @staticmethod is_valid_nights(nights): True, если 1 <= nights <= 30.
    """

    def __init__(self, city, nights):
        raise NotImplementedError

    @classmethod
    def from_string(cls, text):
        raise NotImplementedError

    @staticmethod
    def is_valid_nights(nights):
        raise NotImplementedError


class Price:
    """Цена с фабриками.

    __init__(rub) — сумма в рублях.

    @classmethod from_kopecks(cls, kopecks): создать из копеек (поделить на 100).

    @staticmethod with_vat(amount): сумма с НДС 20%, округлённая до 2 знаков.
    """

    def __init__(self, rub):
        raise NotImplementedError

    @classmethod
    def from_kopecks(cls, kopecks):
        raise NotImplementedError

    @staticmethod
    def with_vat(amount):
        raise NotImplementedError
