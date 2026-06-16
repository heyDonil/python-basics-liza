"""Тесты задачи PYB-W1-16 — Множества: применение. Не изменять."""
from exercises.w1.pyb_w1_16 import (
    has_duplicates,
    free_rooms,
    common_amenities,
    new_guests,
    contains_forbidden,
)


def test_has_duplicates():
    assert has_duplicates(["a@b.ru", "c@d.ru", "a@b.ru"]) is True
    assert has_duplicates(["a@b.ru", "c@d.ru"]) is False
    assert has_duplicates([]) is False


def test_free_rooms():
    assert free_rooms([101, 102, 103], [102]) == [101, 103]
    assert free_rooms([101], [101]) == []


def test_common_amenities():
    assert common_amenities(["wifi", "spa", "bar"], ["wifi", "pool", "bar"]) == ["bar", "wifi"]
    assert common_amenities(["wifi"], ["spa"]) == []


def test_new_guests():
    assert new_guests(["анна", "борис"], ["борис"]) == ["анна"]
    assert new_guests(["анна"], ["анна"]) == []


def test_contains_forbidden():
    assert contains_forbidden(["хороший", "спам"], ["спам", "реклама"]) is True
    assert contains_forbidden(["хороший", "отель"], ["спам"]) is False
    assert contains_forbidden([], ["спам"]) is False
