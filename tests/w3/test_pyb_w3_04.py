"""Тесты задачи PYB-W3-04 — Область видимости. Не изменять."""
import exercises.w3.pyb_w3_04 as scope


def test_increment_counter():
    scope.reset_counter()
    assert scope.increment_counter() == 1
    assert scope.increment_counter() == 2
    assert scope.counter == 2


def test_reset_counter():
    scope.increment_counter()
    scope.reset_counter()
    assert scope.counter == 0


def test_double_locally():
    src = [1, 2, 3]
    assert scope.double_locally(src) == [2, 4, 6]
    assert src == [1, 2, 3], "исходный список не должен меняться"


def test_shadowing_demo():
    scope.reset_counter()
    assert scope.shadowing_demo(7) == 70
    assert scope.counter == 0, "глобальный counter не должен меняться"
