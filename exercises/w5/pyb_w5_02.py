"""PYB-W5-02 — Методы экземпляра.

Методы работают с данными своего объекта через self и могут менять их.
Шпаргалка:
    class Wallet:
        def __init__(self):
            self.balance = 0
        def deposit(self, amount):   # метод читает и МЕНЯЕТ self
            self.balance += amount
            return self.balance
    w = Wallet(); w.deposit(100)

Проверка: pytest tests/w5/test_pyb_w5_02.py
"""


class Wallet:
    """Кошелёк.

    __init__(balance=0) — стартовый баланс.
    deposit(amount) — пополнить и вернуть новый баланс.
    withdraw(amount) — снять и вернуть новый баланс; если средств
    не хватает — баланс не менять и вернуть None.
    """

    def __init__(self, balance=0):
        raise NotImplementedError

    def deposit(self, amount):
        raise NotImplementedError

    def withdraw(self, amount):
        raise NotImplementedError


class Counter:
    """Счётчик посетителей.

    __init__() — счёт с нуля.
    hit() — +1, вернуть новое значение.
    reset() — обнулить, вернуть прежнее значение (сколько было до сброса).
    """

    def __init__(self):
        raise NotImplementedError

    def hit(self):
        raise NotImplementedError

    def reset(self):
        raise NotImplementedError


class ShoppingCart:
    """Корзина.

    __init__() — пустой список items.
    add(name, price) — добавить позицию (словарь {"name":…, "price":…}).
    total() — сумма цен всех позиций.
    count() — количество позиций.
    """

    def __init__(self):
        raise NotImplementedError

    def add(self, name, price):
        raise NotImplementedError

    def total(self):
        raise NotImplementedError

    def count(self):
        raise NotImplementedError
