"""PYB-W2-04 — Цикл for: счётчики и накопители.

Классика: заводим переменную-накопитель до цикла, обновляем внутри.
Встроенные sum/min/max здесь использовать нельзя — пишем цикл руками.
Шпаргалка:
    result = 0               # накопитель ДО цикла
    for x in numbers:
        result += x          # обновляем ВНУТРИ
    return result            # возвращаем ПОСЛЕ
    # счётчик: count += 1 внутри if
    # минимум: result = numbers[0], сравниваем в цикле

Проверка: pytest tests/w2/test_pyb_w2_04.py
"""


def total(numbers):
    """Верни сумму чисел списка. Без встроенной sum — циклом."""
    raise NotImplementedError


def count_positive(numbers):
    """Посчитай, сколько в списке положительных чисел (> 0)."""
    raise NotImplementedError


def smallest(numbers):
    """Верни минимальное число списка. Без встроенной min — циклом.

    Подсказка: начни с первого элемента как кандидата.
    """
    raise NotImplementedError


def total_string_length(words):
    """Верни суммарную длину всех строк в списке.

    Например: total_string_length(["спа", "wifi"]) -> 7
    """
    raise NotImplementedError


def count_matching(items, target):
    """Посчитай, сколько раз target встречается в списке. Без метода count — циклом."""
    raise NotImplementedError
