"""PYB-W5-06 — Наследование: основы.

class Child(Parent) — потомок получает атрибуты и методы родителя
и может добавлять свои.
Шпаргалка:
    class Manager(Employee):     # наследник получает ВСЁ от родителя
        def bonus(self):         # + свои методы
            ...
    class Developer(Employee):
        def __init__(self, name, salary, language):
            super().__init__(name, salary)   # вызвать конструктор родителя
            self.language = language

Проверка: pytest tests/w5/test_pyb_w5_06.py
"""


class Employee:
    """Сотрудник: __init__(name, salary); метод info() -> "<name>: <salary>"."""

    def __init__(self, name, salary):
        raise NotImplementedError

    def info(self):
        raise NotImplementedError


class Manager(Employee):
    """Менеджер — наследник Employee.

    Дополнительный метод bonus() -> 10% от зарплаты.
    info() НЕ переопределяй — наследуй как есть.
    """

    def bonus(self):
        raise NotImplementedError


class Developer(Employee):
    """Разработчик — наследник Employee.

    __init__(name, salary, language): вызови конструктор родителя через
    super().__init__(...) и добавь атрибут language.
    Дополнительный метод stack() -> "пишет на <language>".
    """

    def __init__(self, name, salary, language):
        raise NotImplementedError

    def stack(self):
        raise NotImplementedError
