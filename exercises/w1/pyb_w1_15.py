"""PYB-W1-15 — Множества: операции.

Множество (set) хранит только уникальные значения. Операции:
| (объединение), & (пересечение), - (разность).
Там, где нужен список, возвращай его ОТСОРТИРОВАННЫМ (sorted) —
у множества нет порядка.
Шпаргалка:
    s = set([1, 2, 2])   # {1, 2} — только уникальные
    a | b    # объединение
    a & b    # пересечение
    a - b    # разность (есть в a, нет в b)
    a <= b   # a — подмножество b?
    sorted(s)   # множество -> отсортированный список

Проверка: pytest tests/w1/test_pyb_w1_15.py
"""


def unique_sorted(items):
    """Верни отсортированный список уникальных значений из списка items."""
    raise NotImplementedError


def common(first, second):
    """Верни отсортированный список элементов, которые есть в ОБОИХ списках."""
    raise NotImplementedError


def all_unique_values(first, second):
    """Верни отсортированный список всех уникальных значений из двух списков."""
    raise NotImplementedError


def only_in_first(first, second):
    """Верни отсортированный список элементов, которые есть в first, но нет в second."""
    raise NotImplementedError


def is_subset(small, big):
    """Верни True, если все элементы списка small есть в списке big."""
    raise NotImplementedError


def unique_count(items):
    """Верни количество уникальных значений в списке."""
    raise NotImplementedError
