"""PYB-W4-03 — map и filter.

map применяет функцию к каждому элементу, filter отбирает подходящие.
Результат оборачивай в list(...).
Шпаргалка:
    list(map(lambda x: x * 2, lst))       # применить ко всем
    list(map(str.strip, strings))         # готовая функция как аргумент
    list(filter(lambda a: a >= 18, lst))  # оставить подходящие
    # map/filter возвращают «ленивый» объект — оборачивай в list()

Проверка: pytest tests/w4/test_pyb_w4_03.py
"""


def doubled_all(numbers):
    """Верни список с удвоенными числами. Используй map с лямбдой."""
    raise NotImplementedError


def stripped_all(strings):
    """Верни список строк без крайних пробелов. Используй map."""
    raise NotImplementedError


def adults_only(ages):
    """Верни список возрастов от 18 и старше. Используй filter с лямбдой."""
    raise NotImplementedError


def non_empty(strings):
    """Верни список непустых строк (после strip). Используй filter."""
    raise NotImplementedError


def prices_with_vat(prices):
    """Верни цены с НДС 20% (умножь на 1.2, округли до 2 знаков), map+лямбда."""
    raise NotImplementedError
