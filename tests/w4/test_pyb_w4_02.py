"""Тесты задачи PYB-W4-02 — Лямбда как key: сортировки. Не изменять."""
from exercises.w4.pyb_w4_02 import sort_by_price, sort_by_name_length, best_rated, sort_bookings, closest_to


def test_sort_by_price():
    hotels = [{"name": "Б", "price": 3000}, {"name": "А", "price": 1000}]
    result = sort_by_price(hotels)
    assert [h["name"] for h in result] == ["А", "Б"]
    assert hotels[0]["name"] == "Б", "исходный список не должен меняться"


def test_sort_by_name_length():
    assert sort_by_name_length(["спааа", "бар", "сауна"]) == ["бар", "спааа", "сауна"]
    assert sort_by_name_length([]) == []


def test_best_rated():
    hotels = [{"name": "А", "rating": 4.1}, {"name": "Б", "rating": 4.9}]
    assert best_rated(hotels) == "Б"


def test_sort_bookings():
    bookings = [("Сочи", 3, 7500), ("Казань", 1, 2000), ("Москва", 2, 9000)]
    assert sort_bookings(bookings)[0] == ("Москва", 2, 9000)
    assert sort_bookings(bookings)[-1] == ("Казань", 1, 2000)


def test_closest_to():
    assert closest_to([100, 200, 300], 240) == 200
    assert closest_to([5], 100) == 5
