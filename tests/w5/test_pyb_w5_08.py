"""Тесты задачи PYB-W5-08 — Полиморфизм. Не изменять."""
from exercises.w5.pyb_w5_08 import CardPayment, CashPayment, BonusPayment, checkout_all, total_area, Square, Circle


def test_payments():
    assert CardPayment().pay(100) == "карта: 100 руб."
    assert CashPayment().pay(200) == "наличные: 200 руб."
    assert BonusPayment().pay(50) == "баллы: 50"


def test_checkout_all():
    result = checkout_all([CardPayment(), CashPayment(), BonusPayment()], 500)
    assert result == ["карта: 500 руб.", "наличные: 500 руб.", "баллы: 500"]
    assert checkout_all([], 500) == []


def test_shapes():
    assert Square(3).area() == 9
    assert round(Circle(1).area(), 5) == 3.14159


def test_total_area():
    assert total_area([Square(2), Square(3)]) == 13
    assert total_area([Circle(1), Square(1)]) == 4.14
    assert total_area([]) == 0
