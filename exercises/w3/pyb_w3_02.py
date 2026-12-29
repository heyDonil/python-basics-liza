"""PYB-W3-02 — Параметры по умолчанию.

def f(a, b=10) — параметр можно не передавать, тогда возьмётся умолчание.
Шпаргалка:
    def f(a, b=10):       # b можно не передавать
        ...
    f(1)        # b возьмётся 10
    f(1, 99)    # b = 99
    f(1, b=99)  # то же, по имени

Проверка: pytest tests/w3/test_pyb_w3_02.py
"""


def greet(name, greeting="Привет"):
    """Верни "<greeting>, <name>!". По умолчанию greeting = "Привет"."""
    greet_name = f"{greeting}, {name}!"
    return greet_name
print(greet("Катя"))


def book_room(room_type, nights=1):
    """Верни строку "<room_type>: <nights> ноч.". По умолчанию 1 ночь."""
    room = f"{room_type}: {nights} ноч."
    return room
print(book_room("стандарт"))


def power(base, exponent=2):
    """Возведи base в степень exponent (по умолчанию — в квадрат)."""
    result = base ** exponent
    return result
print(power(3))


def final_price(price, discount=0, vat=20):
    """Верни цену: сначала примени скидку discount %, потом добавь НДС vat %.
    Округли до 2 знаков.

    По умолчанию скидки нет, НДС 20.
    Например: final_price(1000) -> 1200.0; final_price(1000, 10) -> 1080.0
    """
    discounted = price * (1 - discount / 100)
    total = discounted * (1 + vat / 100)
    return round(total, 2)
print(final_price(1000, 10))


def make_tag(text, tag="b"):
    """Оберни текст в HTML-тег: make_tag("хит", "i") -> "<i>хит</i>".

    По умолчанию тег "b".
    """
    result = f'<{tag}>{text}</{tag}>'
    return result
print(make_tag("катя"))
