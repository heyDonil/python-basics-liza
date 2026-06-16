"""PYB-W5-03 — Атрибут класса против атрибута экземпляра.

Атрибут класса один на всех, атрибут экземпляра — у каждого свой.
Шпаргалка:
    class Hotel:
        total = 0                # атрибут КЛАССА — один на всех
        def __init__(self):
            Hotel.total += 1     # менять через ИМЯ КЛАССА
            self.x = 1           # а это — у каждого свой
    # self.attr = ... создаёт атрибут экземпляра, класс не трогает

Проверка: pytest tests/w5/test_pyb_w5_03.py
"""


class Hotel:
    """Отель со счётчиком созданных объектов.

    Атрибут КЛАССА total_created: сколько отелей создано за всё время.
    __init__(name) сохраняет name и увеличивает total_created.
    """

    total_created = 0

    def __init__(self, name):
        raise NotImplementedError


class Booking:
    """Бронирование с автонумерацией.

    Атрибут КЛАССА next_id (начинается с 1). __init__(guest) сохраняет guest,
    присваивает экземпляру booking_id = текущий next_id и увеличивает next_id.
    """

    next_id = 1

    def __init__(self, guest):
        raise NotImplementedError


class Settings:
    """Настройки с умолчанием на уровне класса.

    Атрибут КЛАССА currency = "RUB". Метод set_currency(value) задаёт
    валюту ЭКЗЕМПЛЯРУ (self), не трогая класс. get_currency() возвращает
    действующую валюту (экземплярную, если задана, иначе классовую —
    обычный поиск атрибута это уже умеет).
    """

    currency = "RUB"

    def set_currency(self, value):
        raise NotImplementedError

    def get_currency(self):
        raise NotImplementedError
