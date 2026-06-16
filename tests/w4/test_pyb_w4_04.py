"""Тесты задачи PYB-W4-04 — *args. Не изменять."""
from exercises.w4.pyb_w4_04 import total_of, longest, average, count_truthy, receipt_line


def test_total_of():
    assert total_of(1, 2, 3) == 6
    assert total_of() == 0
    assert total_of(5) == 5


def test_longest():
    assert longest("бар", "ресепшн", "спа") == "ресепшн"
    assert longest("аа", "бб") == "аа"


def test_average():
    assert average(1, 2, 3) == 2.0
    assert average() == 0
    assert average(1, 2) == 1.5


def test_count_truthy():
    assert count_truthy(1, 0, "a", "", None, True) == 3
    assert count_truthy() == 0


def test_receipt_line():
    assert receipt_line("Номер", 2500, 500) == "Номер: 3000"
    assert receipt_line("Пусто") == "Пусто: 0"
