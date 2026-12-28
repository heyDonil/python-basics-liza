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
    return x ** 2
print(square(5))


def full_name(first, last):
    """Верни полное имя: "Имя Фамилия" через пробел."""
    fullName = f'{first} {last}'
    return fullName
print(full_name("Екатерина", "Яценко"))


def circle_area(radius):
    """Верни площадь круга: pi * r^2, где pi = 3.14159. Округли до 2 знаков."""
    pi = 3.14159
    area = pi * (radius ** 2)
    return round(area, 2)
print(circle_area(5))


def is_long_stay(nights):
    """Верни True, если бронирование длинное — от 7 ночей."""
    if nights >= 7:
        return True
    return False


def repeat_word(word, times):
    """Верни строку из word, повторённого times раз через дефис.

    Например: repeat_word("эй", 3) -> "эй-эй-эй"
    """
    s = "-".join([word] * times)
    return s
print("ам", 5)
