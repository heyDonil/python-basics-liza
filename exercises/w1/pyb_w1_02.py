"""PYB-W1-02 — Булева логика.

Каждая функция должна возвращать bool (True/False), а не строку.
Старайся обходиться без if — одним логическим выражением.
Шпаргалка:
    a == b, a != b, a > b, a >= b   # сравнения, результат — bool
    x and y    # True, если оба истинны
    x or y     # True, если хотя бы один
    not x      # наоборот
    1 <= x <= 10    # двойное сравнение — «x в диапазоне»
    len("abc")      # 3 — длина строки

Проверка: pytest tests/w1/test_pyb_w1_02.py
"""


def is_even(number):
    """Верни True, если число чётное."""
    return number % 2 == 0


def is_adult(age):
    """Верни True, если age — 18 или больше."""
    return age >= 18


def is_valid_login(login):
    """Верни True, если длина логина от 3 до 20 символов включительно."""
    return 3 <= len(login) <= 20


def is_in_range(value, low, high):
    """Верни True, если value лежит в диапазоне [low, high] включительно."""
    return low <= value <= high


def can_book(is_authorized, has_free_rooms, is_blocked):
    """Бронировать можно: пользователь авторизован, есть свободные номера
    и пользователь НЕ заблокирован. Верни True, если бронировать можно."""
    return is_authorized and has_free_rooms and not is_blocked

def needs_warning(rating, reviews_count):
    """Показываем предупреждение, если рейтинг ниже 3 ИЛИ отзывов меньше 5.

    Верни True, если предупреждение нужно показать."""
    return rating < 3 or reviews_count < 5
