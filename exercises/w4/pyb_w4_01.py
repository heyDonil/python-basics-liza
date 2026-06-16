"""PYB-W4-01 — Лямбда: основы.

lambda x: x * 2 — безымянная функция в одну строку.
В этой задаче каждая функция должна ВОЗВРАЩАТЬ лямбду.
Шпаргалка:
    double = lambda x: x * 2     # мини-функция в одну строку
    double(3)    # 6
    def make_adder(n):
        return lambda x: x + n   # лямбда «помнит» n (замыкание)

Проверка: pytest tests/w4/test_pyb_w4_01.py
"""


def make_doubler():
    """Верни лямбду, которая удваивает число."""
    raise NotImplementedError


def make_adder(n):
    """Верни лямбду, которая прибавляет n к своему аргументу.

    Например: add5 = make_adder(5); add5(3) -> 8
    """
    raise NotImplementedError


def make_full_name():
    """Верни лямбду от двух аргументов (имя, фамилия), склеивающую их через пробел."""
    raise NotImplementedError


def make_in_range(low, high):
    """Верни лямбду-проверку: попадает ли аргумент в [low, high] включительно."""
    raise NotImplementedError
