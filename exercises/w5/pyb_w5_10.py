"""PYB-W5-10 — Композиция: объект внутри объекта.

Не всё — наследование: чаще объект просто СОДЕРЖИТ другие объекты.
Шпаргалка:
    class Car:
        def __init__(self, model, power):
            self.engine = Engine(power)    # объект ВНУТРИ объекта
        def describe(self):
            return f"{self.model}, {self.engine.describe()}"
    # Композиция: «у машины ЕСТЬ двигатель» (а не «машина — двигатель»)

Проверка: pytest tests/w5/test_pyb_w5_10.py
"""


class Engine:
    """Двигатель: __init__(power); описание describe() -> "<power> л.с."."""

    def __init__(self, power):
        raise NotImplementedError

    def describe(self):
        raise NotImplementedError


class Car:
    """Машина СОДЕРЖИТ двигатель.

    __init__(model, power) — создай self.engine = Engine(power).
    describe() -> "<model>, <описание двигателя>".
    """

    def __init__(self, model, power):
        raise NotImplementedError

    def describe(self):
        raise NotImplementedError


class Address:
    """Адрес: __init__(city, street); full() -> "<city>, <street>"."""

    def __init__(self, city, street):
        raise NotImplementedError

    def full(self):
        raise NotImplementedError


class HotelCard:
    """Карточка отеля.

    __init__(name, city, street) — сохрани name и создай self.address.
    Метод line() -> "<name> (<полный адрес>)".
    """

    def __init__(self, name, city, street):
        raise NotImplementedError

    def line(self):
        raise NotImplementedError


class Team:
    """Команда из сотрудников (композиция со списком).

    __init__(title) — пустой список members.
    hire(name) — добавить имя.
    size() — размер команды.
    roster() -> "<title>: <имена через запятую с пробелом>".
    """

    def __init__(self, title):
        raise NotImplementedError

    def hire(self, name):
        raise NotImplementedError

    def size(self):
        raise NotImplementedError

    def roster(self):
        raise NotImplementedError
