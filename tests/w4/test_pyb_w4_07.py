"""Тесты задачи PYB-W4-07 — Декораторы: основы. Не изменять."""
from exercises.w4.pyb_w4_07 import twice, stringify, non_negative, with_greeting


def test_twice():
    calls = []
    @twice
    def record(x):
        calls.append(x)
        return len(calls)
    assert record("a") == 2
    assert calls == ["a", "a"]


def test_stringify():
    @stringify
    def add(a, b):
        return a + b
    assert add(2, 3) == "5"
    assert isinstance(add(1, 1), str)


def test_non_negative():
    @non_negative
    def balance_change(x):
        return x - 100
    assert balance_change(150) == 50
    assert balance_change(30) == 0


def test_with_greeting():
    @with_greeting
    def whoami():
        return "Анна"
    assert whoami() == "Привет, Анна!"
