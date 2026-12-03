"""PYB-W1-06 — Строки: форматирование и разбор.

Используй f-строки, split и join.
Шпаргалка:
    name = "Анна"
    f"Привет, {name}!"        # f-строка: подстановка значений
    f"{2500:.2f}"             # "2500.00" — формат с 2 знаками
    "Иванов Иван".split()     # ["Иванов", "Иван"]
    "a@b.ru".split("@")       # ["a", "b.ru"]
    ", ".join(["wifi", "spa"])  # "wifi, spa" 

Проверка: pytest tests/w1/test_pyb_w1_06.py
"""


def greeting(name):
    """Верни строку приветствия вида "Привет, <name>!".

    Например: greeting("Анна") -> "Привет, Анна!"
    """
    return f'Привет, {name}!'


def price_tag(title, price):
    """Верни ценник вида "<title> — <price> руб.", цена всегда с 2 знаками.

    Например: price_tag("Стандарт", 2500) -> "Стандарт — 2500.00 руб."
    """
    return f"{title} — {price:.2f} руб."


def split_full_name(full_name):
    """Разбери строку "Фамилия Имя" и верни кортеж (фамилия, имя)."""
    surname, name = full_name.split()
    return (surname, name)


def join_tags(tags):
    """Склей список тегов в одну строку через запятую с пробелом.

    Например: join_tags(["wifi", "parking"]) -> "wifi, parking"
    """
    return  ', '.join(tags)


def email_domain(email):
    """Верни домен почты — часть после символа "@".

    Например: email_domain("guest@example.com") -> "example.com"
    """
    return email.split('@')[1]


def booking_summary(city, nights, total):
    """Верни сводку вида "<city>: <nights> ноч., итого <total> руб.".

    Например: booking_summary("Казань", 3, 7500) -> "Казань: 3 ноч., итого 7500 руб."
    """
    return f'{city}: {nights} ноч., итого {total} руб.'
