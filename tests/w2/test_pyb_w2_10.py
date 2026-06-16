"""Тесты задачи PYB-W2-10 — Вложенные циклы. Не изменять."""
from exercises.w2.pyb_w2_10 import multiplication_table, all_pairs, matrix_sum, flatten, count_free_rooms


def test_multiplication_table():
    assert multiplication_table(2) == [[1, 2], [2, 4]]
    assert multiplication_table(3) == [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
    assert multiplication_table(1) == [[1]]


def test_all_pairs():
    assert all_pairs(["a", "b"], [1, 2]) == ["a1", "a2", "b1", "b2"]
    assert all_pairs(["x"], [7]) == ["x7"]
    assert all_pairs([], [1]) == []


def test_matrix_sum():
    assert matrix_sum([[1, 2], [3, 4]]) == 10
    assert matrix_sum([[]]) == 0
    assert matrix_sum([[5]]) == 5


def test_flatten():
    assert flatten([[1, 2], [3]]) == [1, 2, 3]
    assert flatten([[], [1]]) == [1]
    assert flatten([]) == []


def test_count_free_rooms():
    assert count_free_rooms([["free", "busy"], ["free"]]) == 2
    assert count_free_rooms([["busy"]]) == 0
    assert count_free_rooms([]) == 0
