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
    raise NotImplementedError


def has_room_type(prices, room_type):
    """Верни True, если в словаре цен есть ключ room_type."""
    raise NotImplementedError


def items_count(data):
    """Верни количество пар ключ-значение в словаре."""
    raise NotImplementedError


def with_item(catalog, item, price):
    """Верни НОВЫЙ словарь: всё из catalog плюс пара item: price.

    Исходный словарь меняться не должен.
    """
    raise NotImplementedError


def without_item(catalog, item):
    """Верни НОВЫЙ словарь без ключа item.

    Подсказка: сделай копию и используй pop с значением по умолчанию.
    """
    raise NotImplementedError


def rating_or_unrated(ratings, hotel):
    """Верни рейтинг отеля из словаря ratings, а если его нет — строку "нет оценок"."""
    raise NotImplementedError
