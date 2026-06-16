"""PYB-W5-11 — Финал: мини-модель отеля.

Капстоун трека: классы, наследование, инкапсуляция и исключения вместе.
Шпаргалка:
    self.rooms = []                 # объект хранит список объектов
    for room in self.rooms:         # поиск по списку
        if room.number == number:
            return room
    raise BookingError("...")       # бизнес-ошибки — исключениями
    sum(r.price for r in self.rooms if not r.is_free())

Проверка: pytest tests/w5/test_pyb_w5_11.py
"""


class BookingError(Exception):
    """Ошибка бронирования."""


class Room:
    """Номер: __init__(number, price); атрибут guest (None = свободен).

    is_free() -> bool.
    """

    def __init__(self, number, price):
        raise NotImplementedError

    def is_free(self):
        raise NotImplementedError


class Hotel:
    """Отель управляет номерами.

    __init__(name) — пустой список rooms.
    add_room(number, price) — создать Room, добавить, вернуть его.
    free_rooms() — список свободных Room.
    check_in(guest, number) — поселить гостя в номер number:
        нет такого номера -> BookingError("нет такого номера");
        номер занят -> BookingError("номер занят");
        успех -> вернуть Room.
    check_out(number) — выселить: номер снова свободен, вернуть имя гостя;
        если номер не найден или пуст -> BookingError("некого выселять").
    revenue() — сумма цен ЗАНЯТЫХ номеров.
    """

    def __init__(self, name):
        raise NotImplementedError

    def add_room(self, number, price):
        raise NotImplementedError

    def _find(self, number):
        raise NotImplementedError

    def free_rooms(self):
        raise NotImplementedError

    def check_in(self, guest, number):
        raise NotImplementedError

    def check_out(self, number):
        raise NotImplementedError

    def revenue(self):
        raise NotImplementedError
