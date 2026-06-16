"""PYB-W1-11 — Словари: обход и преобразование.

Используй методы keys(), values(), items() и словарные выражения
(dict comprehension): {k: v * 2 for k, v in d.items()}.
Шпаргалка:
    d.keys(), d.values(), d.items()   # ключи / значения / пары
    sum(d.values())
    {k: v * 2 for k, v in d.items()}        # новый словарь из старого
    {k: v for k, v in d.items() if v > 10}  # фильтр
    {**a, **b}    # слить два словаря (b перекрывает a)

Проверка: pytest tests/w1/test_pyb_w1_11.py
"""


def sorted_keys(data):
    """Верни отсортированный список ключей словаря."""
    raise NotImplementedError


def values_total(prices):
    """Верни сумму всех значений словаря."""
    raise NotImplementedError


def increased_prices(prices, percent):
    """Верни новый словарь: те же ключи, цены увеличены на percent процентов
    и округлены до 2 знаков.

    Например: increased_prices({"люкс": 100}, 10) -> {"люкс": 110.0}
    """
    raise NotImplementedError


def inverted(data):
    """Верни новый словарь, где ключи и значения поменялись местами.

    Например: inverted({"a": 1}) -> {1: "a"}
    """
    raise NotImplementedError


def merged(base, extra):
    """Верни новый словарь — объединение base и extra.

    При совпадении ключей значение берётся из extra.
    """
    raise NotImplementedError


def expensive_only(prices, min_price):
    """Верни новый словарь только с теми позициями, чья цена >= min_price."""
    raise NotImplementedError
