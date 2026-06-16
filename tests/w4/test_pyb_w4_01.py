"""Тесты задачи PYB-W4-01 — Лямбда: основы. Не изменять."""
from exercises.w4.pyb_w4_01 import make_doubler, make_adder, make_full_name, make_in_range


def test_make_doubler():
    double = make_doubler()
    assert double(4) == 8
    assert double(0) == 0


def test_make_adder():
    add5 = make_adder(5)
    assert add5(3) == 8
    add0 = make_adder(0)
    assert add0(7) == 7


def test_make_full_name():
    join = make_full_name()
    assert join("Иван", "Петров") == "Иван Петров"


def test_make_in_range():
    check = make_in_range(1, 10)
    assert check(5) is True
    assert check(1) is True
    assert check(10) is True
    assert check(11) is False
