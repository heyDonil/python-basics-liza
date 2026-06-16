"""Тесты задачи PYB-W4-03 — map и filter. Не изменять."""
from exercises.w4.pyb_w4_03 import doubled_all, stripped_all, adults_only, non_empty, prices_with_vat


def test_doubled_all():
    assert doubled_all([1, 2, 3]) == [2, 4, 6]
    assert doubled_all([]) == []


def test_stripped_all():
    assert stripped_all(["  а ", "б  "]) == ["а", "б"]
    assert stripped_all([]) == []


def test_adults_only():
    assert adults_only([15, 18, 40]) == [18, 40]
    assert adults_only([10]) == []


def test_non_empty():
    assert non_empty(["а", "", "  ", "б"]) == ["а", "б"]
    assert non_empty([]) == []


def test_prices_with_vat():
    assert prices_with_vat([100, 250]) == [120.0, 300.0]
    assert prices_with_vat([]) == []
