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
    sum = 0
    for number in numbers:
        sum += number
    return sum


def count_positive(numbers):
    """Посчитай, сколько в списке положительных чисел (> 0)."""
    positive_numbers = 0
    for number in numbers:
        if number > 0:
            positive_numbers += 1
    return positive_numbers


def smallest(numbers):
    """Верни минимальное число списка. Без встроенной min — циклом.

    Подсказка: начни с первого элемента как кандидата.
    """
    min_number = numbers[0]
    for number in numbers[1:]:
        if number < min_number:
            min_number = number
    return  min_number


def total_string_length(words):
    """Верни суммарную длину всех строк в списке.

    Например: total_string_length(["спа", "wifi"]) -> 7
    """
    sum_strings = 0
    for string in words:
        sum_strings += len(string)
    return sum_strings


def count_matching(items, target):
    """Посчитай, сколько раз target встречается в списке. Без метода count — циклом."""
    count = 0
    for item in items:
        if item == target:
            count += 1
    return count
