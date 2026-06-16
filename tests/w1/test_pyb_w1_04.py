"""Тесты задачи PYB-W1-04 — Строки: индексы и срезы. Не изменять."""
from exercises.w1.pyb_w1_04 import (
    first_char,
    last_char,
    first_three,
    drop_first_and_last,
    reverse_text,
    middle_char,
)


def test_first_char():
    assert first_char("python") == "p"
    assert first_char("я") == "я"


def test_last_char():
    assert last_char("python") == "n"
    assert last_char("отель") == "ь"


def test_first_three():
    assert first_three("python") == "pyt"
    assert first_three("abc") == "abc"


def test_drop_first_and_last():
    assert drop_first_and_last("python") == "ytho"
    assert drop_first_and_last("ab") == ""


def test_reverse_text():
    assert reverse_text("python") == "nohtyp"
    assert reverse_text("а роза упала") == "алапу азор а"


def test_middle_char():
    assert middle_char("отель") == "е"
    assert middle_char("a") == "a"
    assert middle_char("python!") == "h"
