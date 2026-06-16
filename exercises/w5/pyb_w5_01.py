"""PYB-W5-01 — Класс и __init__.

class, конструктор __init__, атрибуты экземпляра через self.
Шпаргалка:
    class Guest:
        def __init__(self, name):   # конструктор: вызывается при Guest(...)
            self.name = name        # атрибут ЭКЗЕМПЛЯРА
    g = Guest("Анна")
    g.name    # "Анна"
    # self — сам объект; первый параметр каждого метода

Проверка: pytest tests/w5/test_pyb_w5_01.py
"""


class Guest:
    """Гость отеля.

    Конструктор принимает name и email, сохраняет их в одноимённые атрибуты.
    Третий атрибут bookings_count создаётся равным 0.
    """

    def __init__(self, name, email):
        raise NotImplementedError


class Room:
    """Номер отеля.

    Конструктор: number (int), price_per_night (float), capacity (int,
    по умолчанию 2). Все три сохраняются в одноимённые атрибуты.
    """

    def __init__(self, number, price_per_night, capacity=2):
        raise NotImplementedError


class Point:
    """Точка на плоскости: конструктор принимает x и y (по умолчанию оба 0)."""

    def __init__(self, x=0, y=0):
        raise NotImplementedError
