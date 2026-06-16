"""Тесты задачи PYB-W2-08 — Цикл while: обработка очередей. Не изменять."""
from exercises.w2.pyb_w2_08 import fill_bus, spend_budget, first_over_limit, collatz_steps


def test_fill_bus():
    assert fill_bus([3, 4, 2, 5], 8) == 7
    assert fill_bus([10], 8) == 0
    assert fill_bus([2, 2, 2], 100) == 6
    assert fill_bus([], 10) == 0


def test_spend_budget():
    assert spend_budget([300, 500, 400], 900) == [300, 500]
    assert spend_budget([1000], 500) == []
    assert spend_budget([100, 100], 200) == [100, 100]


def test_first_over_limit():
    assert first_over_limit([80, 120, 90], 100) == 1
    assert first_over_limit([80, 90], 100) == -1
    assert first_over_limit([200], 100) == 0


def test_collatz_steps():
    assert collatz_steps(6) == 8
    assert collatz_steps(1) == 0
    assert collatz_steps(2) == 1
