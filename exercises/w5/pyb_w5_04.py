"""PYB-W5-04 — __str__ и __repr__.

__str__ — «красивый» вид для людей (print), __repr__ — однозначный
вид для отладки.
Шпаргалка:
    class Money:
        def __str__(self):       # str(obj), print(obj)
            return f"{self.amount:.2f}"
        def __repr__(self):      # repr(obj) — для отладки
            return f"Money({self.amount})"
    f"{7:02d}"    # "07" — две цифры с ведущим нулём

Проверка: pytest tests/w5/test_pyb_w5_04.py
"""


class Money:
    """Денежная сумма.

    __init__(amount, currency="RUB").
    __str__ -> "1500.00 RUB" (сумма с 2 знаками, пробел, валюта).
    __repr__ -> 'Money(1500.0, "RUB")'.
    """

    def __init__(self, amount, currency="RUB"):
        raise NotImplementedError

    def __str__(self):
        raise NotImplementedError

    def __repr__(self):
        raise NotImplementedError


class RoomNumber:
    """Номер комнаты: этаж и номер на этаже.

    __init__(floor, door).
    __str__ -> "3-07" (этаж, дефис, номер двумя цифрами с ведущим нулём).
    """

    def __init__(self, floor, door):
        raise NotImplementedError

    def __str__(self):
        raise NotImplementedError


class Period:
    """Интервал ночей.

    __init__(start, end) — строки дат "2026-06-01".
    nights() -> количество ночей: разница ДНЕЙ при одинаковом месяце
    (упрощение: месяц и год совпадают, день парсится из строки).
    __str__ -> "2026-06-01 → 2026-06-04 (3 ноч.)".
    """

    def __init__(self, start, end):
        raise NotImplementedError

    def nights(self):
        raise NotImplementedError

    def __str__(self):
        raise NotImplementedError
