"""Тесты задачи PYB-W5-11 — Финал: мини-модель отеля. Не изменять."""
import pytest

from exercises.w5.pyb_w5_11 import BookingError, Room, Hotel


def make_hotel():
    h = Hotel("Атлантика")
    h.add_room(101, 2000)
    h.add_room(102, 3000)
    h.add_room(201, 5000)
    return h


def test_room():
    r = Room(101, 2000)
    assert r.is_free() is True
    r.guest = "Анна"
    assert r.is_free() is False


def test_add_and_free_rooms():
    h = make_hotel()
    assert len(h.rooms) == 3
    assert len(h.free_rooms()) == 3


def test_check_in():
    h = make_hotel()
    room = h.check_in("Анна", 101)
    assert room.guest == "Анна"
    assert len(h.free_rooms()) == 2
    with pytest.raises(BookingError, match="занят"):
        h.check_in("Борис", 101)
    with pytest.raises(BookingError, match="нет такого"):
        h.check_in("Борис", 999)


def test_check_out():
    h = make_hotel()
    h.check_in("Анна", 102)
    assert h.check_out(102) == "Анна"
    assert len(h.free_rooms()) == 3
    with pytest.raises(BookingError):
        h.check_out(102)
    with pytest.raises(BookingError):
        h.check_out(999)


def test_revenue():
    h = make_hotel()
    assert h.revenue() == 0
    h.check_in("Анна", 101)
    h.check_in("Борис", 201)
    assert h.revenue() == 7000
