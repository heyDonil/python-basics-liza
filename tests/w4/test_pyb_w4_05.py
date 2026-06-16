"""Тесты задачи PYB-W4-05 — **kwargs. Не изменять."""
from exercises.w4.pyb_w4_05 import build_profile, filled_fields_count, booking_request, format_settings, override_defaults


def test_build_profile():
    assert build_profile(name="Анна", age=30) == {"name": "Анна", "age": 30}
    assert build_profile() == {}


def test_filled_fields_count():
    assert filled_fields_count(a=1, b="", c=None, d="x") == 2
    assert filled_fields_count() == 0
    assert filled_fields_count(a=0, b=False) == 2


def test_booking_request():
    assert booking_request("Сочи", nights=3) == {"city": "Сочи", "nights": 3}
    assert booking_request("Казань") == {"city": "Казань"}


def test_format_settings():
    assert format_settings(b=2, a=1) == "a=1, b=2"
    assert format_settings() == ""
    assert format_settings(debug=True) == "debug=True"


def test_override_defaults():
    defaults = {"lang": "ru", "page": 1}
    result = override_defaults(defaults, page=5)
    assert result == {"lang": "ru", "page": 5}
    assert defaults == {"lang": "ru", "page": 1}, "исходный словарь не должен меняться"
