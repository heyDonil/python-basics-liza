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
    for i in numbers:
        if i < low or i > high:
            return False
    return True




def any_negative(numbers):
    """Верни True, если в списке есть хотя бы одно отрицательное число."""
    for i in numbers:
        if i < 0:
            return True
    return False



def is_sorted_ascending(numbers):
    """Верни True, если список отсортирован по неубыванию (каждый следующий >= предыдущего).

    Пустой список и список из одного элемента считаются отсортированными.
    """
    for i in range(len(numbers) -1):
        if numbers[i +1] < numbers[i]:
            return False
    return True


def longest_word(words):
    """Верни самое длинное слово списка. При равенстве — первое из самых длинных."""
    best = words[0]
    for word in words:
        if len(word) > len(best):
            best = word
    return best


def count_growth_days(daily_prices):
    """Посчитай, сколько раз цена выросла по сравнению с предыдущим днём.

    Например: count_growth_days([100, 120, 110, 130]) -> 2
    """
    count = 0
    for i in range(len(daily_prices) - 1):
        if daily_prices[i + 1] > daily_prices[i]:
            count += 1
    return count

