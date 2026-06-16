"""Тесты задачи PYB-W2-02 — Условия: цепочки elif. Не изменять."""
from exercises.w2.pyb_w2_02 import grade_letter, water_state, hotel_class, season, discount_percent


def test_grade_letter():
    assert grade_letter(95) == "A"
    assert grade_letter(90) == "A"
    assert grade_letter(80) == "B"
    assert grade_letter(60) == "C"
    assert grade_letter(59) == "F"


def test_water_state():
    assert water_state(-5) == "лёд"
    assert water_state(0) == "вода"
    assert water_state(100) == "вода"
    assert water_state(101) == "пар"


def test_hotel_class():
    assert hotel_class(5) == "люкс"
    assert hotel_class(4) == "комфорт"
    assert hotel_class(3) == "стандарт"
    assert hotel_class(2) == "эконом"
    assert hotel_class(1) == "эконом"
    assert hotel_class(0) == "не определён"
    assert hotel_class(7) == "не определён"


def test_season():
    assert season(1) == "зима"
    assert season(12) == "зима"
    assert season(4) == "весна"
    assert season(7) == "лето"
    assert season(10) == "осень"


def test_discount_percent():
    assert discount_percent(14) == 20
    assert discount_percent(7) == 10
    assert discount_percent(3) == 5
    assert discount_percent(2) == 0
