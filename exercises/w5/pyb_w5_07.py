"""PYB-W5-07 — Переопределение методов и super().

Потомок может заменить метод родителя или расширить его, вызвав
родительскую версию через super().
Шпаргалка:
    class LuxRoom(Room):
        def price(self):               # ПЕРЕОПРЕДЕЛЕНИЕ: заменяем метод
            return self.base_price * 2
    class SeaViewRoom(Room):
        def price(self):
            return super().price() + 1500   # РАСШИРЕНИЕ: родитель + своё

Проверка: pytest tests/w5/test_pyb_w5_07.py
"""


class Room:
    """Базовый номер: __init__(number, base_price); price() -> base_price."""

    def __init__(self, number, base_price):
        raise NotImplementedError

    def price(self):
        raise NotImplementedError


class LuxRoom(Room):
    """Люкс: ПЕРЕОПРЕДЕЛИ price() — в два раза дороже базовой цены."""

    def price(self):
        raise NotImplementedError


class SeaViewRoom(Room):
    """Номер с видом на море: РАСШИРЬ price() — родительская цена
    (через super().price()) плюс надбавка 1500."""

    def price(self):
        raise NotImplementedError


class Logger:
    """Журнал: log(msg) добавляет msg в список self.records (создаётся в __init__)."""

    def __init__(self):
        raise NotImplementedError

    def log(self, msg):
        raise NotImplementedError


class TimestampLogger(Logger):
    """Журнал с префиксом: __init__(prefix) — вызови super().__init__()
    и сохрани prefix. log(msg) — РАСШИРЬ: записывай "<prefix> <msg>"
    через родительский log."""

    def __init__(self, prefix):
        raise NotImplementedError

    def log(self, msg):
        raise NotImplementedError
