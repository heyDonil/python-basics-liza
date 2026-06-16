"""PYB-W1-08 — Списки: срезы и сортировка.

Используй срезы и функцию sorted (она возвращает новый список).
Исходные списки изменять нельзя.
Шпаргалка:
    lst[:5]      # первые пять
    lst[::2]     # каждый второй
    lst[::-1]    # разворот (новый список)
    sorted(lst)              # новый отсортированный список
    sorted(lst, reverse=True)  # по убыванию
    min(lst), max(lst)       # минимум и максимум

Проверка: pytest tests/w1/test_pyb_w1_08.py
"""


def first_five(items):
    """Верни первые пять элементов списка."""
    raise NotImplementedError


def every_second(items):
    """Верни каждый второй элемент, начиная с первого (индексы 0, 2, 4...)."""
    raise NotImplementedError


def reversed_copy(items):
    """Верни новый список с элементами в обратном порядке."""
    raise NotImplementedError


def sorted_ascending(prices):
    """Верни новый список цен по возрастанию. Исходный не меняй."""
    raise NotImplementedError


def top_three(ratings):
    """Верни три наибольших значения по убыванию.

    Например: top_three([4, 9, 7, 5]) -> [9, 7, 5]
    """
    raise NotImplementedError


def cheapest_and_priciest(prices):
    """Верни кортеж (минимальная цена, максимальная цена)."""
    raise NotImplementedError
