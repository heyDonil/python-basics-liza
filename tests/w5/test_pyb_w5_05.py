"""Тесты задачи PYB-W5-05 — Инкапсуляция. Не изменять."""
import pytest

from exercises.w5.pyb_w5_05 import BankAccount, Temperature


def test_bank_account():
    acc = BankAccount()
    assert acc.balance() == 0
    acc.deposit(1000)
    acc.withdraw(300)
    assert acc.balance() == 700


def test_bank_account_errors():
    acc = BankAccount()
    with pytest.raises(ValueError, match="некорректная"):
        acc.deposit(-5)
    with pytest.raises(ValueError, match="некорректная"):
        acc.withdraw(0)
    with pytest.raises(ValueError, match="недостаточно"):
        acc.withdraw(1)
    assert acc.balance() == 0


def test_temperature():
    t = Temperature(25)
    assert t.celsius == 25
    assert t.fahrenheit == 77.0
    t.celsius = 0
    assert t.fahrenheit == 32.0


def test_temperature_absolute_zero():
    with pytest.raises(ValueError):
        Temperature(-300)
    t = Temperature(0)
    with pytest.raises(ValueError):
        t.celsius = -273.16
    assert t.celsius == 0
