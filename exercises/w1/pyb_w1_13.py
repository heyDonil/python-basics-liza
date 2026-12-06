"""PYB-W1-13 — Кортежи: основы.

Кортеж — неизменяемая последовательность. Создание: (a, b),
распаковка: x, y = point.
Шпаргалка:
    t = (1, 2)        # кортеж — неизменяемый «список»
    a, b = t          # распаковка
    t[0], t[-1]       # индексы как у списка
    t.count(2)        # сколько раз встречается
    list(t)           # кортеж -> список

Проверка: pytest tests/w1/test_pyb_w1_13.py
"""


def make_point(x, y):
    """Верни кортеж из двух координат (x, y)."""
    return x, y


def swap(pair):
    """Дан кортеж из двух элементов. Верни кортеж с элементами в обратном порядке.

    Используй распаковку: a, b = pair.
    """
    a, b = pair
    return b, a


def point_x(point):
    """Верни первую координату точки (кортежа)."""
    return point[0]



def count_value(values, target):
    """Посчитай, сколько раз target встречается в кортеже. Используй метод count."""
    return values.count(target)


def tuple_to_list(values):
    """Преобразуй кортеж в список."""
    return list(values)


def first_and_last(values):
    """Верни кортеж из первого и последнего элементов переданного кортежа."""
    return values[0], values[-1]
