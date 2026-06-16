"""PYB-W3-01 — Функции: параметры и возврат.

def, return, вызов функции. Функция должна ВОЗВРАЩАТЬ значение,
а не печатать его.
Шпаргалка:
    def name(param1, param2):   # объявление функции
        return значение          # вернуть результат (НЕ print!)
    # Вызов: name(1, 2). Без return функция вернёт None

Проверка: pytest tests/w3/test_pyb_w3_01.py
"""


def square(x):
    """Верни квадрат числа."""
    raise NotImplementedError


def full_name(first, last):
    """Верни полное имя: "Имя Фамилия" через пробел."""
    raise NotImplementedError


def circle_area(radius):
    """Верни площадь круга: pi * r^2, где pi = 3.14159. Округли до 2 знаков."""
    raise NotImplementedError


def is_long_stay(nights):
    """Верни True, если бронирование длинное — от 7 ночей."""
    raise NotImplementedError


def repeat_word(word, times):
    """Верни строку из word, повторённого times раз через дефис.

    Например: repeat_word("эй", 3) -> "эй-эй-эй"
    """
    raise NotImplementedError
