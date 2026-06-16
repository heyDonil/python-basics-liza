"""Тесты задачи PYB-W3-08 — raise: бросаем ошибки сами. Не изменять."""
import pytest

from exercises.w3.pyb_w3_08 import validate_age, validate_email, withdraw, get_required


def test_validate_age():
    assert validate_age(25) == 25
    assert validate_age(0) == 0
    assert validate_age(120) == 120
    with pytest.raises(ValueError):
        validate_age(-1)
    with pytest.raises(ValueError):
        validate_age(121)


def test_validate_email():
    assert validate_email("a@b.ru") == "a@b.ru"
    with pytest.raises(ValueError):
        validate_email("нет-собаки")
    with pytest.raises(ValueError):
        validate_email("@mail.ru")
    with pytest.raises(ValueError):
        validate_email("user@")


def test_withdraw():
    assert withdraw(1000, 300) == 700
    with pytest.raises(ValueError, match="положительной"):
        withdraw(1000, 0)
    with pytest.raises(ValueError, match="недостаточно"):
        withdraw(100, 200)


def test_get_required():
    assert get_required({"host": "db"}, "host") == "db"
    with pytest.raises(KeyError):
        get_required({}, "host")
    with pytest.raises(KeyError):
        get_required({"host": None}, "host")
