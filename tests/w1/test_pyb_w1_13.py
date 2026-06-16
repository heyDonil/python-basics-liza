"""Тесты задачи PYB-W1-13 — Кортежи: основы. Не изменять."""
from exercises.w1.pyb_w1_13 import (
    make_point,
    swap,
    point_x,
    count_value,
    tuple_to_list,
    first_and_last,
)


def test_make_point():
    assert make_point(1, 2) == (1, 2)
    assert isinstance(make_point(0, 0), tuple)


def test_swap():
    assert swap((1, 2)) == (2, 1)
    assert swap(("a", "b")) == ("b", "a")


def test_point_x():
    assert point_x((7, 3)) == 7
    assert point_x((0, -1)) == 0


def test_count_value():
    assert count_value((1, 2, 2, 3, 2), 2) == 3
    assert count_value((1, 2), 9) == 0


def test_tuple_to_list():
    assert tuple_to_list((1, 2, 3)) == [1, 2, 3]
    assert isinstance(tuple_to_list((1,)), list)


def test_first_and_last():
    assert first_and_last((1, 2, 3, 4)) == (1, 4)
    assert first_and_last((5,)) == (5, 5)
