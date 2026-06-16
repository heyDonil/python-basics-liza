"""Тесты задачи PYB-W3-11 — Практика: валидатор бронирования. Не изменять."""
import pytest

from exercises.w3.pyb_w3_11 import ValidationError, check_guests, check_nights, check_name, validate_booking


def test_check_guests():
    assert check_guests(1) == 1
    assert check_guests(6) == 6
    with pytest.raises(ValidationError):
        check_guests(0)
    with pytest.raises(ValidationError):
        check_guests(7)


def test_check_nights():
    assert check_nights(1) == 1
    assert check_nights(30) == 30
    with pytest.raises(ValidationError):
        check_nights(0)
    with pytest.raises(ValidationError):
        check_nights(31)


def test_check_name():
    assert check_name("  Анна ") == "Анна"
    with pytest.raises(ValidationError):
        check_name(" a ")
    with pytest.raises(ValidationError):
        check_name("12345")


def test_validate_booking():
    ok = validate_booking({"name": " Анна ", "guests": 2, "nights": 3})
    assert ok == {"name": "Анна", "guests": 2, "nights": 3}
    bad = validate_booking({"name": "Анна", "guests": 9, "nights": 3})
    assert bad == {"error": "гостей должно быть от 1 до 6"}
    bad2 = validate_booking({"name": "1", "guests": 2, "nights": 3})
    assert bad2 == {"error": "некорректное имя"}
