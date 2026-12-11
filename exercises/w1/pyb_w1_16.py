"""PYB-W1-16 — Множества: применение.

Практические сценарии сервиса бронирования.
Шпаргалка:
    len(set(lst)) != len(lst)   # есть ли дубликаты
    set(all_) - set(busy)       # «все, кроме занятых»
    bool(a & b)                 # есть ли общие элементы

Проверка: pytest tests/w1/test_pyb_w1_16.py
"""


def has_duplicates(emails):
    """Верни True, если в списке есть повторяющиеся значения.

    Подсказка: сравни длину списка и множества из него.
    """
    return len(set(emails)) != len(emails)


def free_rooms(all_rooms, booked_rooms):
    """Верни отсортированный список свободных номеров:
    все номера, кроме забронированных."""
    return sorted(set(all_rooms) - set(booked_rooms))


def common_amenities(hotel_a, hotel_b):
    """Верни отсортированный список удобств, которые есть в обоих отелях."""
    return sorted(set(hotel_a) & set(hotel_b))


def new_guests(this_week, last_week):
    """Верни отсортированный список гостей, которые появились на этой неделе,
    но не были на прошлой."""
    return sorted(set(this_week) - set(last_week))


def contains_forbidden(words, forbidden):
    """Верни True, если в списке слов words есть хотя бы одно из forbidden.

    Подсказка: пересечение множеств + проверка на непустоту.
    """
    return bool(set(words) & set(forbidden))

