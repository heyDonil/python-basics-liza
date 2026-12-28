"""PYB-W2-12 — Практика: проверки списков.

Условия + циклы вместе: валидация и анализ данных.
Шпаргалка:
    # «все подходят»: найди нарушителя -> сразу return False,
    #                 после цикла -> return True
    # «хоть один»:    найди подходящего -> return True,
    #                 после цикла -> return False
    for i in range(1, len(lst)):
        lst[i], lst[i - 1]     # сосед и предыдущий

Проверка: pytest tests/w2/test_pyb_w2_12.py
"""


def all_in_range(numbers, low, high):
    """Верни True, если ВСЕ числа списка лежат в [low, high] включительно.

    Для пустого списка — True.
    """
    return all(low <= i <= high for i in numbers)

def any_negative(numbers):
    """Верни True, если в списке есть хотя бы одно отрицательное число."""
    return any(i < 0 for i in numbers)

def is_sorted_ascending(numbers):
    """Верни True, если список отсортирован по неубыванию (каждый следующий >= предыдущего).

    Пустой список и список из одного элемента считаются отсортированными.
    """
    return all(prev <= curr for prev, curr in zip(numbers, numbers[1:]))

def longest_word(words):
    """Верни самое длинное слово списка. При равенстве — первое из самых длинных."""
    return max(words, key=len)

def count_growth_days(daily_prices):
    """Посчитай, сколько раз цена выросла по сравнению с предыдущим днём.

    Например: count_growth_days([100, 120, 110, 130]) -> 2
    """
    return sum(prev < curr for prev, curr in zip(daily_prices, daily_prices[1:]))

