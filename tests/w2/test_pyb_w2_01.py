"""Тесты задачи PYB-W2-01 — Условия: if и else. Не изменять."""
from exercises.w2.pyb_w2_01 import abs_value, bigger, ticket_price, delivery_cost, parity_word


def test_abs_value():
    assert abs_value(-5) == 5
    assert abs_value(5) == 5
    assert abs_value(0) == 0


def test_bigger():
    assert bigger(3, 7) == 7
    assert bigger(7, 3) == 7
    assert bigger(4, 4) == 4


def test_ticket_price():
    assert ticket_price(10) == 0
    assert ticket_price(17) == 0
    assert ticket_price(18) == 500
    assert ticket_price(60) == 500


def test_delivery_cost():
    assert delivery_cost(3000) == 0
    assert delivery_cost(5000) == 0
    assert delivery_cost(2999) == 299


def test_parity_word():
    assert parity_word(4) == "чётное"
    assert parity_word(7) == "нечётное"
    assert parity_word(0) == "чётное"
