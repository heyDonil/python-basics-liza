"""PYB-W5-05 — Инкапсуляция.

«Приватные» атрибуты с подчёркиванием и доступ через методы/property:
снаружи объектом пользуются только через его интерфейс.
Шпаргалка:
    self._balance      # подчёркивание: «не трогать снаружи»
    @property
    def celsius(self):           # чтение: t.celsius (без скобок)
        return self._celsius
    @celsius.setter
    def celsius(self, value):    # запись: t.celsius = 5 (с проверкой!)
        if value < -273.15: raise ValueError(...)
        self._celsius = value

Проверка: pytest tests/w5/test_pyb_w5_05.py
"""


class BankAccount:
    """Счёт с защищённым балансом.

    Баланс хранится в атрибуте _balance (стартовый 0) и меняется ТОЛЬКО
    через методы: deposit(amount) и withdraw(amount) — оба с проверкой
    amount > 0, иначе ValueError("некорректная сумма"). withdraw при
    нехватке средств бросает ValueError("недостаточно средств").
    Текущее значение отдаёт метод balance().
    """

    def __init__(self):
        raise NotImplementedError

    def balance(self):
        raise NotImplementedError

    def deposit(self, amount):
        raise NotImplementedError

    def withdraw(self, amount):
        raise NotImplementedError


class Temperature:
    """Температура с property.

    __init__(celsius). Свойство celsius — через @property: чтение возвращает
    значение, запись (setter) не пускает ниже -273.15 —
    ValueError("ниже абсолютного нуля").
    Свойство fahrenheit (только чтение): celsius * 9/5 + 32.
    """

    def __init__(self, celsius):
        raise NotImplementedError

    @property
    def celsius(self):
        raise NotImplementedError

    @celsius.setter
    def celsius(self, value):
        raise NotImplementedError

    @property
    def fahrenheit(self):
        raise NotImplementedError
