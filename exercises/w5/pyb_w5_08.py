"""PYB-W5-08 — Полиморфизм.

Разные классы с одинаковым интерфейсом взаимозаменяемы: код работает
с любым объектом, у которого есть нужный метод.
Шпаргалка:
    # Полиморфизм: важен МЕТОД, а не класс («утиная типизация»)
    def checkout_all(payments, amount):
        return [p.pay(amount) for p in payments]   # у каждого свой pay
    # Никаких isinstance — просто зовём одинаковый метод

Проверка: pytest tests/w5/test_pyb_w5_08.py
"""


class CardPayment:
    """Оплата картой: pay(amount) -> "карта: <amount> руб."."""

    def pay(self, amount):
        raise NotImplementedError


class CashPayment:
    """Оплата наличными: pay(amount) -> "наличные: <amount> руб."."""

    def pay(self, amount):
        raise NotImplementedError


class BonusPayment:
    """Оплата баллами: pay(amount) -> "баллы: <amount>"."""

    def pay(self, amount):
        raise NotImplementedError


def checkout_all(payments, amount):
    """Прими СПИСОК любых объектов с методом pay и верни список результатов
    pay(amount) каждого — без проверки типов (утиная типизация)."""
    raise NotImplementedError


def total_area(shapes):
    """Прими список фигур с методом area() и верни сумму площадей,
    округлённую до 2 знаков."""
    raise NotImplementedError


class Square:
    """Квадрат: __init__(side); area() -> side ** 2."""

    def __init__(self, side):
        raise NotImplementedError

    def area(self):
        raise NotImplementedError


class Circle:
    """Круг: __init__(radius); area() -> 3.14159 * r^2."""

    def __init__(self, radius):
        raise NotImplementedError

    def area(self):
        raise NotImplementedError
