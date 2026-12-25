"""PYB-W2-11 — Циклы по словарям.

Обход словаря: for k in d, d.items(), накопление результата.
Шпаргалка:
    for k in d:               # по ключам
    for v in d.values():      # по значениям
    for k, v in d.items():    # по парам
    # поиск лучшего: запоминай ключ-кандидат и сравнивай

Проверка: pytest tests/w2/test_pyb_w2_11.py
"""
from unittest import result


def keys_with_value(data, target):
    """Верни отсортированный список ключей, у которых значение равно target.

    Например: keys_with_value({"a": 1, "b": 2, "c": 1}, 1) -> ["a", "c"]
    """
    result = []
    for k in data:
        if data[k] == target:
            result.append(k)
    return sorted(result)


def cheapest_room(prices):
    """prices — словарь {тип_номера: цена}. Верни тип номера с минимальной ценой.

    Если словарь пуст — верни None.
    """
    if not prices:
        return None
    best_room = None
    min_price = None
    for room in prices:
        price = prices[room]
        if min_price is None or price < min_price:
            min_price = price
            best_room = room
    return best_room



def total_revenue(bookings):
    """bookings — словарь {имя_гостя: список платежей}. Верни сумму всех
    платежей всех гостей.

    Например: total_revenue({"Анна": [100, 200], "Борис": [50]}) -> 350
    """
    result = 0
    for k in bookings:
        booking = bookings[k]
        for amount in booking:
            result += amount
    return result


def apply_price_floor(prices, floor):
    """Верни новый словарь: цены ниже floor подняты до floor, остальные без изменений."""
    new = {}
    for k in prices:
        price = prices[k]
        new[k] = max(price, floor)
    return new



def find_guest_by_room(rooms, room_number):
    """rooms — словарь {имя_гостя: номер_комнаты}. Верни имя гостя,
    живущего в комнате room_number, или None."""
    name = None
    for k in rooms:
        room = rooms[k]
        if room == room_number:
            name = k
            return name
    return name
