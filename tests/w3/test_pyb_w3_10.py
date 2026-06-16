"""Тесты задачи PYB-W3-10 — Практика: надёжный разбор данных. Не изменять."""
from exercises.w3.pyb_w3_10 import parse_prices, sum_valid, parse_booking_line, parse_report


def test_parse_prices():
    assert parse_prices(["100", "abc", "99.5"]) == [100.0, 99.5]
    assert parse_prices([]) == []
    assert parse_prices(["мусор"]) == []


def test_sum_valid():
    assert sum_valid(["100", "abc", "50"]) == 150.0
    assert sum_valid(["мусор"]) == 0


def test_parse_booking_line():
    assert parse_booking_line("Сочи;3;7500") == {"city": "Сочи", "nights": 3, "price": 7500.0}
    assert parse_booking_line("Сочи;3") is None
    assert parse_booking_line("Сочи;три;100") is None
    assert parse_booking_line("") is None


def test_parse_report():
    rows, skipped = parse_report(["Сочи;3;7500", "мусор", "Казань;1;2000"])
    assert len(rows) == 2
    assert rows[1]["city"] == "Казань"
    assert skipped == 1
    assert parse_report([]) == ([], 0)
