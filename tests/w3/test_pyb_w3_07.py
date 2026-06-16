"""Тесты задачи PYB-W3-07 — try/except: разные типы ошибок. Не изменять."""
from exercises.w3.pyb_w3_07 import describe_failure, price_per_guest, read_field, safe_chain


def test_describe_failure():
    assert describe_failure(lambda: 42) == "ok: 42"
    assert describe_failure(lambda: int("x")) == "ошибка значения"
    assert describe_failure(lambda: 1 / 0) == "деление на ноль"
    assert describe_failure(lambda: {}["x"]) == "нет ключа"


def test_price_per_guest():
    assert price_per_guest("1000", "4") == 250.0
    assert price_per_guest("abc", "4") == "некорректные данные"
    assert price_per_guest("1000", "0") == "нет гостей"


def test_read_field():
    assert read_field({"city": "  Сочи "}, "city") == "Сочи"
    assert read_field({}, "city") == ""
    assert read_field({"stars": 5}, "stars") == "5"


def test_safe_chain():
    assert safe_chain({"user": {"age": 30}}) == 31
    assert safe_chain({}) == "нет данных"
    assert safe_chain({"user": None}) == "битые данные"
