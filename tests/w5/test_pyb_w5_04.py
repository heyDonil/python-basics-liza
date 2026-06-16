"""Тесты задачи PYB-W5-04 — __str__ и __repr__. Не изменять."""
from exercises.w5.pyb_w5_04 import Money, RoomNumber, Period


def test_money_str():
    assert str(Money(1500)) == "1500.00 RUB"
    assert str(Money(99.9, "USD")) == "99.90 USD"


def test_money_repr():
    assert repr(Money(1500.0)) == 'Money(1500.0, "RUB")'
    assert repr(Money(5, "EUR")) == 'Money(5, "EUR")'


def test_room_number():
    assert str(RoomNumber(3, 7)) == "3-07"
    assert str(RoomNumber(12, 30)) == "12-30"


def test_period():
    p = Period("2026-06-01", "2026-06-04")
    assert p.nights() == 3
    assert str(p) == "2026-06-01 → 2026-06-04 (3 ноч.)"
