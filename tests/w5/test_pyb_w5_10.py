"""Тесты задачи PYB-W5-10 — Композиция. Не изменять."""
from exercises.w5.pyb_w5_10 import Engine, Car, Address, HotelCard, Team


def test_engine():
    assert Engine(150).describe() == "150 л.с."


def test_car():
    car = Car("Lada", 90)
    assert isinstance(car.engine, Engine)
    assert car.describe() == "Lada, 90 л.с."


def test_address():
    assert Address("Сочи", "Морская 1").full() == "Сочи, Морская 1"


def test_hotel_card():
    card = HotelCard("Атлантика", "Сочи", "Морская 1")
    assert isinstance(card.address, Address)
    assert card.line() == "Атлантика (Сочи, Морская 1)"


def test_team():
    team = Team("QA")
    assert team.size() == 0
    team.hire("Анна")
    team.hire("Борис")
    assert team.size() == 2
    assert team.roster() == "QA: Анна, Борис"
