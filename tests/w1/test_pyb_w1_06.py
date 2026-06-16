"""Тесты задачи PYB-W1-06 — Строки: форматирование и разбор. Не изменять."""
from exercises.w1.pyb_w1_06 import (
    greeting,
    price_tag,
    split_full_name,
    join_tags,
    email_domain,
    booking_summary,
)


def test_greeting():
    assert greeting("Анна") == "Привет, Анна!"
    assert greeting("Boris") == "Привет, Boris!"


def test_price_tag():
    assert price_tag("Стандарт", 2500) == "Стандарт — 2500.00 руб."
    assert price_tag("Люкс", 7999.9) == "Люкс — 7999.90 руб."


def test_split_full_name():
    assert split_full_name("Иванов Иван") == ("Иванов", "Иван")
    assert split_full_name("Петрова Анна") == ("Петрова", "Анна")


def test_join_tags():
    assert join_tags(["wifi", "parking"]) == "wifi, parking"
    assert join_tags(["spa"]) == "spa"
    assert join_tags([]) == ""


def test_email_domain():
    assert email_domain("guest@example.com") == "example.com"
    assert email_domain("a@b.ru") == "b.ru"


def test_booking_summary():
    assert booking_summary("Казань", 3, 7500) == "Казань: 3 ноч., итого 7500 руб."
    assert booking_summary("Сочи", 1, 4200) == "Сочи: 1 ноч., итого 4200 руб."
