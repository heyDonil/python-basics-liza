"""Тесты задачи PYB-W2-11 — Циклы по словарям. Не изменять."""
from exercises.w2.pyb_w2_11 import keys_with_value, cheapest_room, total_revenue, apply_price_floor, find_guest_by_room


def test_keys_with_value():
    assert keys_with_value({"a": 1, "b": 2, "c": 1}, 1) == ["a", "c"]
    assert keys_with_value({"a": 1}, 9) == []
    assert keys_with_value({}, 1) == []


def test_cheapest_room():
    assert cheapest_room({"люкс": 7000, "стандарт": 2500, "эконом": 1200}) == "эконом"
    assert cheapest_room({"один": 100}) == "один"
    assert cheapest_room({}) is None


def test_total_revenue():
    assert total_revenue({"Анна": [100, 200], "Борис": [50]}) == 350
    assert total_revenue({"Анна": []}) == 0
    assert total_revenue({}) == 0


def test_apply_price_floor():
    src = {"a": 500, "b": 1500}
    assert apply_price_floor(src, 1000) == {"a": 1000, "b": 1500}
    assert src == {"a": 500, "b": 1500}, "исходный словарь не должен меняться"


def test_find_guest_by_room():
    rooms = {"Анна": 101, "Борис": 102}
    assert find_guest_by_room(rooms, 102) == "Борис"
    assert find_guest_by_room(rooms, 999) is None
