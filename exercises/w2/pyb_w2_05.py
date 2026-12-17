"""PYB-W2-05 — Цикл for: range.

range(n), range(a, b), range(a, b, step) — генерация числовых
последовательностей.
Шпаргалка:
    range(5)         # 0, 1, 2, 3, 4
    range(1, 6)      # 1..5 (правая граница НЕ входит)
    range(2, 10, 2)  # 2, 4, 6, 8 — с шагом
    range(5, 0, -1)  # 5, 4, 3, 2, 1 — обратный
    list(range(3))   # [0, 1, 2]

Проверка: pytest tests/w2/test_pyb_w2_05.py
"""


def numbers_up_to(n):
    """Верни список чисел от 1 до n включительно.

    Например: numbers_up_to(4) -> [1, 2, 3, 4]
    """
    result = []
    for i in range(1, n+1):
        result.append(i)
    return result


def sum_up_to(n):
    """Верни сумму чисел от 1 до n включительно. Используй range и цикл."""
    sum = 0
    for i in range(1, n+1):
        sum += i
    return sum


def even_numbers(a, b):
    """Верни список чётных чисел от a до b включительно.

    Например: even_numbers(3, 9) -> [4, 6, 8]
    """
    even = []
    for i in range(a, b+1):
        if i % 2 == 0:
            even.append(i)
    return even


def countdown(n):
    """Верни список обратного отсчёта от n до 1.

    Например: countdown(3) -> [3, 2, 1]. Используй range с отрицательным шагом.
    """
    list_count = []
    for i in range(n, 0, -1):
        list_count.append(i)
    return list_count


def multiplication_column(n):
    """Верни список строк — столбик умножения числа n от 1 до 5.

    Например: multiplication_column(3) ->
    ["3 x 1 = 3", "3 x 2 = 6", "3 x 3 = 9", "3 x 4 = 12", "3 x 5 = 15"]
    """
    column = []
    for i in range(1,6):
        line = f"{n} x {i} = {n * i}"
        column.append(line)
    return column

