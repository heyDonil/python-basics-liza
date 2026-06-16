"""Тесты задачи PYB-W3-09 — Свои классы исключений. Не изменять."""
import pytest

from exercises.w3.pyb_w3_09 import (
    RoomUnavailableError,
    PaymentError,
    reserve_room,
    charge,
    book_and_pay,
    try_book,
)


def test_exception_classes():
    assert issubclass(RoomUnavailableError, Exception)
    assert issubclass(PaymentError, Exception)


def test_reserve_room():
    room = {"number": 101, "status": "free"}
    reserved = reserve_room(room)
    assert reserved["status"] == "reserved"
    assert room["status"] == "free", "исходный словарь не должен меняться"
    with pytest.raises(RoomUnavailableError, match="101"):
        reserve_room({"number": 101, "status": "busy"})


def test_charge():
    assert charge(1000, 300) == 700
    with pytest.raises(PaymentError):
        charge(100, 200)


def test_book_and_pay():
    room, rest = book_and_pay({"number": 5, "status": "free"}, 5000, 2000)
    assert room["status"] == "reserved"
    assert rest == 3000
    with pytest.raises(RoomUnavailableError):
        book_and_pay({"number": 5, "status": "busy"}, 5000, 2000)
    with pytest.raises(PaymentError):
        book_and_pay({"number": 5, "status": "free"}, 100, 2000)


def test_try_book():
    assert try_book({"number": 5, "status": "free"}, 5000, 2000) == "забронировано"
    assert try_book({"number": 5, "status": "busy"}, 5000, 2000) == "выберите другой номер"
    assert try_book({"number": 5, "status": "free"}, 100, 2000) == "пополните счёт"
