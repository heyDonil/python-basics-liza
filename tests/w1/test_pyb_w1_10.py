"""Тесты задачи PYB-W1-10 — Словари: основы. Не изменять."""
from exercises.w1.pyb_w1_10 import (
    get_price,
    has_room_type,
    items_count,
    with_item,
    without_item,
    rating_or_unrated,
)


def test_get_price():
    catalog = {"стандарт": 2500, "люкс": 7000}
    assert get_price(catalog, "люкс") == 7000
    assert get_price(catalog, "президентский") == 0


def test_has_room_type():
    prices = {"стандарт": 2500}
    assert has_room_type(prices, "стандарт") is True
    assert has_room_type(prices, "люкс") is False


def test_items_count():
    assert items_count({"a": 1, "b": 2}) == 2
    assert items_count({}) == 0


def test_with_item():
    src = {"a": 1}
    result = with_item(src, "b", 2)
    assert result == {"a": 1, "b": 2}
    assert src == {"a": 1}, "исходный словарь не должен меняться"


def test_without_item():
    src = {"a": 1, "b": 2}
    result = without_item(src, "a")
    assert result == {"b": 2}
    assert src == {"a": 1, "b": 2}, "исходный словарь не должен меняться"
    assert without_item({"a": 1}, "zzz") == {"a": 1}


def test_rating_or_unrated():
    ratings = {"Атлантика": 4.6}
    assert rating_or_unrated(ratings, "Атлантика") == 4.6
    assert rating_or_unrated(ratings, "Новый") == "нет оценок"
