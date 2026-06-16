"""PYB-W3-06 — try/except: основы.

Оборачиваем опасный код в try, ловим конкретную ошибку в except.
Ловить голый Exception без необходимости — плохой тон.
Шпаргалка:
    try:
        x = int(text)        # опасный код
    except ValueError:       # ловим КОНКРЕТНУЮ ошибку
        x = None
    # ZeroDivisionError — деление на ноль; IndexError — индекс мимо;
    # KeyError — нет ключа

Проверка: pytest tests/w3/test_pyb_w3_06.py
"""


def safe_divide(a, b):
    """Подели a на b. При делении на ноль верни None (поймай ZeroDivisionError)."""
    raise NotImplementedError


def parse_int(text):
    """Преобразуй строку в int. Если не получается — верни None (поймай ValueError)."""
    raise NotImplementedError


def get_element(items, index):
    """Верни элемент списка по индексу. Если индекс вне диапазона — верни
    строку "нет такого" (поймай IndexError)."""
    raise NotImplementedError


def get_setting(config, key):
    """Верни значение настройки из словаря БЕЗ метода get: обратись по ключу
    в try и при KeyError верни "не задано"."""
    raise NotImplementedError


def average_or_zero(numbers):
    """Верни среднее значение списка. Для пустого списка верни 0
    (поймай ZeroDivisionError)."""
    raise NotImplementedError
