"""Тесты задачи PYB-W4-09 — Практика: всё вместе. Не изменять."""
import pytest

from exercises.w4.pyb_w4_09 import top_hotels, pipeline, make_validator, retry


HOTELS = [
    {"name": "А", "rating": 4.2, "price": 3000},
    {"name": "Б", "rating": 4.9, "price": 1000},
    {"name": "В", "rating": 3.1, "price": 9000},
]


def test_top_hotels():
    assert top_hotels(HOTELS, 2, "rating") == ["Б", "А"]
    assert top_hotels(HOTELS, 1, "price") == ["В"]
    assert top_hotels(HOTELS, 10, "rating") == ["Б", "А", "В"]


def test_pipeline():
    assert pipeline(" 42 ", str.strip, int) == 42
    assert pipeline(3, lambda x: x + 1, lambda x: x * 2) == 8
    assert pipeline("x") == "x"


def test_make_validator():
    v = make_validator(age=lambda x: x >= 18, name=lambda s: len(s) >= 2)
    assert v({"age": 20, "name": "Ян"}) == []
    assert v({"age": 15, "name": "Ян"}) == ["age"]
    assert v({}) == ["age", "name"]


def test_retry():
    attempts = []

    @retry(3)
    def flaky():
        attempts.append(1)
        if len(attempts) < 3:
            raise ValueError("ещё рано")
        return "ок"

    assert flaky() == "ок"
    assert len(attempts) == 3

    @retry(2)
    def always_fails():
        raise ValueError("всегда")

    with pytest.raises(ValueError):
        always_fails()
