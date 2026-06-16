"""PYB-W2-13 — Практика: классические мини-задачи.

Финал недели: задачи, которые любят спрашивать на собеседованиях.
Шпаргалка:
    i % 3 == 0           # кратно трём
    a, b = b, a + b      # обмен/сдвиг пары (Фибоначчи)
    str(i)               # число -> строка
    ord("a"), chr(98)    # символ <-> код символа
    int(n ** 0.5)        # целая часть корня

Проверка: pytest tests/w2/test_pyb_w2_13.py
"""


def fizzbuzz(n):
    """Верни список строк для чисел от 1 до n: кратные 3 — "Fizz",
    кратные 5 — "Buzz", кратные и 3 и 5 — "FizzBuzz", остальные — само число строкой.

    Например: fizzbuzz(5) -> ["1", "2", "Fizz", "4", "Buzz"]
    """
    raise NotImplementedError


def factorial(n):
    """Верни факториал n (произведение чисел от 1 до n). factorial(0) -> 1.

    Без math.factorial — циклом.
    """
    raise NotImplementedError


def fibonacci(n):
    """Верни список первых n чисел Фибоначчи, начиная с 0.

    Например: fibonacci(6) -> [0, 1, 1, 2, 3, 5]
    """
    raise NotImplementedError


def is_prime(n):
    """Верни True, если n — простое число (n >= 2, делится только на 1 и себя)."""
    raise NotImplementedError


def caesar_shift(text, shift):
    """Шифр Цезаря для латиницы в нижнем регистре: сдвинь каждую букву
    на shift позиций по алфавиту (с переносом z -> a). Прочие символы не трогай.

    Например: caesar_shift("abz", 1) -> "bca"
    Подсказка: ord() и chr().
    """
    raise NotImplementedError
