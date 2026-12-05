"""PYB-W1-09 — Обработка списков.

Используй sum, len, min, max и списочные выражения (list comprehension):
[x * 2 for x in items], [x for x in items if x > 0].
Шпаргалка:
    sum([1, 2, 3])    # 6
    [x * 2 for x in lst]          # применить ко всем (comprehension)
    [x for x in lst if x > 0]     # отфильтровать
    round(sum(lst) / len(lst), 1) # среднее

Проверка: pytest tests/w1/test_pyb_w1_09.py
"""


def total_price(prices):
    """Верни сумму всех цен в списке."""
    return sum(prices)


def average_rating(ratings):
    """Верни средний рейтинг, округлённый до 1 знака."""
    return round(sum(ratings) / len(ratings), 1)


def with_discount(prices, percent):
    """Верни новый список: каждая цена со скидкой percent процентов,
    округлённая до 2 знаков.

    Например: with_discount([100, 200], 10) -> [90.0, 180.0]
    """
    new_prices = []

    for price in prices:

        discounted_price = price * (1 - percent / 100)
        new_prices.append(round(discounted_price, 2))

    return new_prices


def names_upper(names):
    """Верни новый список: все имена в верхнем регистре."""
    new_names = []

    for name in names:
        new_names.append(name.upper())

    return new_names


def only_positive(numbers):
    """Верни новый список только из положительных чисел (> 0)."""
    positive_number = []

    for number in numbers:

        if number > 0:
            positive_number.append(number)

    return positive_number


def affordable(prices, budget):
    """Верни список цен, не превышающих budget."""
    prices_new = []

    for price in prices:
        if price < budget:
            prices_new.append(price)

    return prices_new
