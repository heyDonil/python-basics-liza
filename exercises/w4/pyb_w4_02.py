"""PYB-W4-02 — Лямбда как key: сортировки.

Главное применение лямбд — параметр key у sorted/min/max.
Шпаргалка:
    sorted(hotels, key=lambda h: h["price"])    # сортировка по полю
    sorted(words, key=len)                      # по длине
    sorted(lst, key=..., reverse=True)          # по убыванию
    max(hotels, key=lambda h: h["rating"])      # лучший по полю
    min(nums, key=lambda x: abs(x - target))    # ближайший

Проверка: pytest tests/w4/test_pyb_w4_02.py
"""


def sort_by_price(hotels):
    """hotels — список словарей {"name": str, "price": int}.

    Верни новый список, отсортированный по возрастанию цены.
    """
    raise NotImplementedError


def sort_by_name_length(words):
    """Верни слова, отсортированные по длине (короткие сначала).

    При равной длине сохраняется исходный порядок (sorted стабильна).
    """
    raise NotImplementedError


def best_rated(hotels):
    """hotels — список словарей {"name": str, "rating": float}.

    Верни ИМЯ отеля с максимальным рейтингом (max с key).
    """
    raise NotImplementedError


def sort_bookings(bookings):
    """bookings — список кортежей (город, ночей, цена).

    Верни список, отсортированный по цене ПО УБЫВАНИЮ.
    """
    raise NotImplementedError


def closest_to(numbers, target):
    """Верни число списка, ближайшее к target (min с key по расстоянию)."""
    raise NotImplementedError
