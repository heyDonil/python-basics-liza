"""Тесты задачи PYB-W5-01 — Класс и __init__. Не изменять."""
from exercises.w5.pyb_w5_01 import Guest, Room, Point


def test_guest():
    g = Guest("Анна", "anna@mail.ru")
    assert g.name == "Анна"
    assert g.email == "anna@mail.ru"
    assert g.bookings_count == 0


def test_room():
    r = Room(101, 2500.0)
    assert r.number == 101
    assert r.price_per_night == 2500.0
    assert r.capacity == 2
    r4 = Room(201, 5000.0, 4)
    assert r4.capacity == 4


def test_point():
    p = Point()
    assert p.x == 0 and p.y == 0
    p2 = Point(3, -1)
    assert p2.x == 3 and p2.y == -1


def test_independent_instances():
    a = Guest("А", "a@m.ru")
    b = Guest("Б", "b@m.ru")
    a.bookings_count = 5
    assert b.bookings_count == 0, "атрибуты экземпляров не должны делиться"
