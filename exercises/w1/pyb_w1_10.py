"""PYB-W1-10 — Словари: основы.

Функции не должны изменять переданный словарь — возвращай новый
(копию делай через dict.copy()).
Шпаргалка:
    d = {"люкс": 7000}
    d["люкс"]            # 7000 (нет ключа -> ошибка KeyError)
    d.get("эконом", 0)   # 0 — значение по умолчанию, без ошибки
    "люкс" in d          # True
    new = d.copy()       # копия
    new.pop("люкс", None)  # удалить ключ (None — если нет)
    new["спа"] = 100     # добавить/заменить

Проверка: pytest tests/w1/test_pyb_w1_10.py
"""


def get_price(catalog, item):
    """Верни цену товара item из словаря catalog.

    Если товара нет — верни 0. Используй метод get.
    """
    return catalog.get(item, 0)


def has_room_type(prices, room_type):
    """Верни True, если в словаре цен есть ключ room_type."""
    return room_type in prices


def items_count(data):
    """Верни количество пар ключ-значение в словаре."""
    return len(data)


def with_item(catalog, item, price):
    """Верни НОВЫЙ словарь: всё из catalog плюс пара item: price.

    Исходный словарь меняться не должен.
    """
    new_catalog = catalog.copy()
    new_catalog[item] = price
    return new_catalog


def without_item(catalog, item):
    """Верни НОВЫЙ словарь без ключа item.

    Подсказка: сделай копию и используй pop с значением по умолчанию.
    """
    new = catalog.copy()
    new.pop(item, None)
    return new


def rating_or_unrated(ratings, hotel):
    """Верни рейтинг отеля из словаря ratings, а если его нет — строку "нет оценок"."""
    return ratings.get(hotel, "нет оценок")
