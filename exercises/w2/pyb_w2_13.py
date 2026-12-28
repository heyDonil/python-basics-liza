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
from unittest import result


def fizzbuzz(n):
    """Верни список строк для чисел от 1 до n: кратные 3 — "Fizz",
    кратные 5 — "Buzz", кратные и 3 и 5 — "FizzBuzz", остальные — само число строкой.

    Например: fizzbuzz(5) -> ["1", "2", "Fizz", "4", "Buzz"]
    """
    result = []
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


def factorial(n):
    """Верни факториал n (произведение чисел от 1 до n). factorial(0) -> 1.

    Без math.factorial — циклом.
    """
    if n < 0:
        raise ValueError

    count = 1
    for i in range(1, n + 1):
        count *= i
    return count


def fibonacci(n):
    """Верни список первых n чисел Фибоначчи, начиная с 0.

    Например: fibonacci(6) -> [0, 1, 1, 2, 3, 5]
    """
    if n < 0:
        raise ValueError

    result = []
    for _ in range(n):
        if len(result) < 2:
            result.append(len(result))
        else:
            result.append(result[-1] + result[-2])
    return result



def is_prime(n):
    """Верни True, если n — простое число (n >= 2, делится только на 1 и себя)."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def caesar_shift(text, shift):
    """Шифр Цезаря для латиницы в нижнем регистре: сдвинь каждую букву
    на shift позиций по алфавиту (с переносом z -> a). Прочие символы не трогай.

    Например: caesar_shift("abz", 1) -> "bca"
    Подсказка: ord() и chr().
    """
    base = ord("a")
    result = []
    for ch in text:
        if "a" <= ch <= "z":
            offset = (ord(ch) - base + shift) % 26
            result.append(chr(base + offset))
        else:
            result.append(ch)
    return "".join(result)


