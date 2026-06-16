"""Тесты задачи PYB-W5-03 — Атрибут класса против атрибута экземпляра. Не изменять."""
from exercises.w5.pyb_w5_03 import Hotel, Booking, Settings


def test_hotel_counter():
    start = Hotel.total_created
    Hotel("А")
    Hotel("Б")
    assert Hotel.total_created == start + 2


def test_booking_ids():
    first = Booking("Анна")
    second = Booking("Борис")
    assert second.booking_id == first.booking_id + 1
    assert first.guest == "Анна"


def test_settings():
    a = Settings()
    b = Settings()
    assert a.get_currency() == "RUB"
    a.set_currency("USD")
    assert a.get_currency() == "USD"
    assert b.get_currency() == "RUB", "настройка экземпляра не должна влиять на другие"
    assert Settings.currency == "RUB", "атрибут класса не должен меняться"
