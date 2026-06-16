"""Тесты задачи PYB-W5-06 — Наследование: основы. Не изменять."""
from exercises.w5.pyb_w5_06 import Employee, Manager, Developer


def test_employee():
    e = Employee("Анна", 100000)
    assert e.info() == "Анна: 100000"


def test_manager():
    m = Manager("Борис", 200000)
    assert isinstance(m, Employee)
    assert m.info() == "Борис: 200000"
    assert m.bonus() == 20000.0


def test_developer():
    d = Developer("Вера", 300000, "Python")
    assert isinstance(d, Employee)
    assert d.info() == "Вера: 300000"
    assert d.stack() == "пишет на Python"
    assert d.language == "Python"
