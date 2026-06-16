"""Тесты задачи PYB-W2-13 — Практика: классические мини-задачи. Не изменять."""
from exercises.w2.pyb_w2_13 import fizzbuzz, factorial, fibonacci, is_prime, caesar_shift


def test_fizzbuzz():
    assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert fizzbuzz(15)[14] == "FizzBuzz"
    assert fizzbuzz(1) == ["1"]


def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120


def test_fibonacci():
    assert fibonacci(6) == [0, 1, 1, 2, 3, 5]
    assert fibonacci(1) == [0]
    assert fibonacci(0) == []


def test_is_prime():
    assert is_prime(2) is True
    assert is_prime(17) is True
    assert is_prime(1) is False
    assert is_prime(9) is False
    assert is_prime(0) is False


def test_caesar_shift():
    assert caesar_shift("abz", 1) == "bca"
    assert caesar_shift("hello", 0) == "hello"
    assert caesar_shift("a b!", 2) == "c d!"
