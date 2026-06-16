"""Тесты задачи PYB-W1-12 — Словари: подсчёт и группировка. Не изменять."""
from exercises.w1.pyb_w1_12 import (
    char_frequency,
    word_frequency,
    group_by_first_letter,
    most_frequent,
    bookings_per_city,
)


def test_char_frequency():
    assert char_frequency("aba") == {"a": 2, "b": 1}
    assert char_frequency("") == {}


def test_word_frequency():
    assert word_frequency(["спа", "wifi", "спа"]) == {"спа": 2, "wifi": 1}
    assert word_frequency([]) == {}


def test_group_by_first_letter():
    assert group_by_first_letter(["Анна", "Борис", "Алиса"]) == {
        "А": ["Анна", "Алиса"],
        "Б": ["Борис"],
    }
    assert group_by_first_letter([]) == {}


def test_most_frequent():
    assert most_frequent(["a", "b", "a", "c", "a"]) == "a"
    assert most_frequent(["один"]) == "один"


def test_bookings_per_city():
    bookings = [
        {"city": "Сочи", "nights": 3},
        {"city": "Казань", "nights": 1},
        {"city": "Сочи", "nights": 2},
    ]
    assert bookings_per_city(bookings) == {"Сочи": 2, "Казань": 1}
    assert bookings_per_city([]) == {}
