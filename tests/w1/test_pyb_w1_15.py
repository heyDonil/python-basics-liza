"""Тесты задачи PYB-W1-15 — Множества: операции. Не изменять."""
from exercises.w1.pyb_w1_15 import (
    unique_sorted,
    common,
    all_unique_values,
    only_in_first,
    is_subset,
    unique_count,
)


def test_unique_sorted():
    assert unique_sorted([3, 1, 3, 2, 1]) == [1, 2, 3]
    assert unique_sorted([]) == []


def test_common():
    assert common([1, 2, 3], [2, 3, 4]) == [2, 3]
    assert common([1], [2]) == []


def test_all_unique_values():
    assert all_unique_values([1, 2], [2, 3]) == [1, 2, 3]
    assert all_unique_values([], []) == []


def test_only_in_first():
    assert only_in_first([1, 2, 3], [2]) == [1, 3]
    assert only_in_first([1], [1]) == []


def test_is_subset():
    assert is_subset([1, 2], [1, 2, 3]) is True
    assert is_subset([1, 9], [1, 2, 3]) is False
    assert is_subset([], [1]) is True


def test_unique_count():
    assert unique_count(["a", "b", "a"]) == 2
    assert unique_count([]) == 0
