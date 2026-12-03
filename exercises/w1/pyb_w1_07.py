"""PYB-W1-07 — Списки: базовые операции.

Важно: функции НЕ должны изменять список, который им передали, —
возвращай новый список.
Шпаргалка:
    lst = [1, 2, 3]
    len(lst)          # 3
    2 in lst          # True
    lst.index(2)      # 1 — индекс первого вхождения
    lst + [4]         # НОВЫЙ список [1, 2, 3, 4]
    new = lst.copy()  # копия (исходный не трогаем)
    new.remove(2)     # удалить первое вхождение

Проверка: pytest tests/w1/test_pyb_w1_07.py
"""


def items_count(items):
    """Верни количество элементов в списке."""
    return len(items)


def contains(items, value):
    """Верни True, если value есть в списке. Используй оператор in."""
    return value in items


def index_of(items, value):
    """Верни индекс первого вхождения value в список."""
    return items.index(value)


def with_item(items, value):
    """Верни НОВЫЙ список: все элементы items плюс value в конце.

    Исходный список меняться не должен.
    """
    return items + [value]


def without_first(items, value):
    """Верни НОВЫЙ список без первого вхождения value.

    Подсказка: сделай копию (items.copy() или list(items)) и используй remove.
    """
    new_items = items.copy()
    new_items.remove(value)
    return new_items


def merged(first, second):
    """Верни новый список — элементы first, затем элементы second."""
    return first + second
