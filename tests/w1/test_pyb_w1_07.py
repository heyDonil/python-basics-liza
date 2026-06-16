"""Тесты задачи PYB-W1-07 — Списки: базовые операции. Не изменять."""
from exercises.w1.pyb_w1_07 import (
    items_count,
    contains,
    index_of,
    with_item,
    without_first,
    merged,
)


def test_items_count():
    assert items_count([1, 2, 3]) == 3
    assert items_count([]) == 0


def test_contains():
    assert contains(["wifi", "spa"], "spa") is True
    assert contains(["wifi", "spa"], "parking") is False
    assert contains([], "wifi") is False


def test_index_of():
    assert index_of([10, 20, 30], 20) == 1
    assert index_of(["a", "b", "b"], "b") == 1


def test_with_item():
    src = [1, 2]
    result = with_item(src, 3)
    assert result == [1, 2, 3]
    assert src == [1, 2], "исходный список не должен меняться"


def test_without_first():
    src = [1, 2, 1]
    result = without_first(src, 1)
    assert result == [2, 1]
    assert src == [1, 2, 1], "исходный список не должен меняться"


def test_merged():
    a, b = [1, 2], [3]
    assert merged(a, b) == [1, 2, 3]
    assert a == [1, 2] and b == [3], "исходные списки не должны меняться"
    assert merged([], []) == []
