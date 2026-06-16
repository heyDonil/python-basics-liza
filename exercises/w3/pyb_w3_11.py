"""PYB-W3-11 — Практика: валидатор бронирования.

Финал недели: функции + ранние return + исключения в одном модуле.
Шпаргалка:
    try:
        ...
    except ValidationError as e:   # поймать И прочитать сообщение
        return {"error": str(e)}
    "  имя ".strip()   # чистка перед проверкой

Проверка: pytest tests/w3/test_pyb_w3_11.py
"""


class ValidationError(Exception):
    """Данные бронирования не прошли проверку."""


def check_guests(guests):
    """Гостей должно быть от 1 до 6 включительно.

    Иначе ValidationError("гостей должно быть от 1 до 6"). Верни guests.
    """
    raise NotImplementedError


def check_nights(nights):
    """Ночей должно быть от 1 до 30 включительно.

    Иначе ValidationError("ночей должно быть от 1 до 30"). Верни nights.
    """
    raise NotImplementedError


def check_name(name):
    """Имя гостя: строка из 2+ символов после strip, не из одних цифр.

    Иначе ValidationError("некорректное имя"). Верни очищенное имя (strip).
    """
    raise NotImplementedError


def validate_booking(raw):
    """raw — словарь {"name": str, "guests": int, "nights": int}.

    Прогони через check_name/check_guests/check_nights и верни чистый словарь
    с теми же ключами. Исключения проверок наружу не выпускай: при любой
    ValidationError верни {"error": <текст ошибки>}.

    Подсказка: текст пойманного исключения — str(e).
    """
    raise NotImplementedError
