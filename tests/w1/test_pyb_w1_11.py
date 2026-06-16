"""Тесты задачи PYB-W1-11 — Словари: обход и преобразование. Не изменять."""
from exercises.w1.pyb_w1_11 import (
    sorted_keys,
    values_total,
    increased_prices,
    inverted,
    merged,
    expensive_only,
)


def test_sorted_keys():
    assert sorted_keys({"b": 1, "a": 2, "c": 3}) == ["a", "b", "c"]
    assert sorted_keys({}) == []


def test_values_total():
    assert values_total({"a": 100, "b": 250}) == 350
    assert values_total({}) == 0


def test_increased_prices():
    src = {"люкс": 100}
    assert increased_prices(src, 10) == {"люкс": 110.0}
    assert src == {"люкс": 100}, "исходный словарь не должен меняться"
    assert increased_prices({"a": 99.99}, 7) == {"a": 106.99}


def test_inverted():
    assert inverted({"a": 1, "b": 2}) == {1: "a", 2: "b"}
    assert inverted({}) == {}


def test_merged():
    base = {"a": 1, "b": 2}
    extra = {"b": 99, "c": 3}
    assert merged(base, extra) == {"a": 1, "b": 99, "c": 3}
    assert base == {"a": 1, "b": 2}, "исходный словарь не должен меняться"


def test_expensive_only():
    prices = {"хостел": 800, "люкс": 7000, "стандарт": 2500}
    assert expensive_only(prices, 2500) == {"люкс": 7000, "стандарт": 2500}
    assert expensive_only(prices, 10000) == {}
