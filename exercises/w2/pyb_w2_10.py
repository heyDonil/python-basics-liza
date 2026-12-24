"""PYB-W2-10 — Вложенные циклы.

Цикл внутри цикла: перебор пар, таблицы, матрицы.
Шпаргалка:
    for row in matrix:        # цикл в цикле
        for x in row:
            ...
    for i in range(n):        # перебор пар индексов
        for j in range(i + 1, n):
            ...               # пары без повторов

Проверка: pytest tests/w2/test_pyb_w2_10.py
"""
from unittest import result


def multiplication_table(n):
    """Верни таблицу умножения n x n — список списков.

    Например: multiplication_table(2) -> [[1, 2], [2, 4]]
    """
    result = []
    for i in range(1, n + 1):
        row = []
        for j in range(1, n + 1):
            row.append(i * j)
        result.append(row)
    return result


def all_pairs(letters, numbers):
    """Верни все комбинации буква+число (как строки) в порядке перебора.

    Например: all_pairs(["a", "b"], [1, 2]) -> ["a1", "a2", "b1", "b2"]
    """
    result = []
    for letter in letters:
        for number in numbers:
            result.append(f"{letter}{number}")
    return result


def matrix_sum(matrix):
    """Верни сумму всех чисел матрицы (списка списков)."""
    total = 0
    for row in matrix:
        for number in row:
            total += number
    return total



def flatten(matrix):
    """Разверни список списков в один плоский список (по строкам).

    Например: flatten([[1, 2], [3]]) -> [1, 2, 3]
    """
    result = []
    for row in matrix:
        for i in row:
            result.append(i)
    return result

def count_free_rooms(hotels):
    """hotels — список отелей, каждый отель — список статусов комнат
    ("free"/"busy"). Посчитай все свободные комнаты во всех отелях.

    Например: count_free_rooms([["free", "busy"], ["free"]]) -> 2
    """
    result = 0
    for row in hotels:
        for i in row:
            if i == "free":
                result += 1
    return result