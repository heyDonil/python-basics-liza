"""PYB-W2-11 — Циклы по словарям.

Обход словаря: for k in d, d.items(), накопление результата.
Шпаргалка:
    for k in d:               # по ключам
    for v in d.values():      # по значениям
    for k, v in d.items():    # по парам
    # поиск лучшего: запоминай ключ-кандидат и сравнивай

Проверка: pytest tests/w2/test_pyb_w2_11.py
"""


def keys_with_value(data, target):
    """Верни отсортированный список ключей, у которых значение равно target.

    Например: keys_with_value({"a": 1, "b": 2, "c": 1}, 1) -> ["a", "c"]
    """
    raise NotImplementedError


def cheapest_room(prices):
    """prices — словарь {тип_номера: цена}. Верни тип номера с минимальной ценой.

    Если словарь пуст — верни None.
    """
    raise NotImplementedError


def total_revenue(bookings):
    """bookings — словарь {имя_гостя: список платежей}. Верни сумму всех
    платежей всех гостей.

    Например: total_revenue({"Анна": [100, 200], "Борис": [50]}) -> 350
    """
    raise NotImplementedError


def apply_price_floor(prices, floor):
    """Верни новый словарь: цены ниже floor подняты до floor, остальные без изменений."""
    raise NotImplementedError


def find_guest_by_room(rooms, room_number):
    """rooms — словарь {имя_гостя: номер_комнаты}. Верни имя гостя,
    живущего в комнате room_number, или None."""
    raise NotImplementedError
