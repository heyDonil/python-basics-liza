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


def multiplication_table(n):
    """Верни таблицу умножения n x n — список списков.

    Например: multiplication_table(2) -> [[1, 2], [2, 4]]
    """
    raise NotImplementedError


def all_pairs(letters, numbers):
    """Верни все комбинации буква+число (как строки) в порядке перебора.

    Например: all_pairs(["a", "b"], [1, 2]) -> ["a1", "a2", "b1", "b2"]
    """
    raise NotImplementedError


def matrix_sum(matrix):
    """Верни сумму всех чисел матрицы (списка списков)."""
    raise NotImplementedError


def flatten(matrix):
    """Разверни список списков в один плоский список (по строкам).

    Например: flatten([[1, 2], [3]]) -> [1, 2, 3]
    """
    raise NotImplementedError


def count_free_rooms(hotels):
    """hotels — список отелей, каждый отель — список статусов комнат
    ("free"/"busy"). Посчитай все свободные комнаты во всех отелях.

    Например: count_free_rooms([["free", "busy"], ["free"]]) -> 2
    """
    raise NotImplementedError
