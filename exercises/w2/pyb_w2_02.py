"""PYB-W2-02 — Условия: цепочки elif.

Несколько взаимоисключающих веток: важен порядок проверок.
Шпаргалка:
    if score >= 90:
        return "A"
    elif score >= 75:    # проверяется, только если первое НЕ сработало
        return "B"
    else:
        return "F"
    # Порядок веток важен: первая истинная побеждает
    x in (1, 2)    # x равен одному из

Проверка: pytest tests/w2/test_pyb_w2_02.py
"""


def grade_letter(score):
    """Оценка по баллам (0–100): 90+ -> "A", 75+ -> "B", 60+ -> "C", иначе "F"."""
    raise NotImplementedError


def water_state(temp_c):
    """Состояние воды при температуре (°C): ниже 0 — "лёд",
    от 0 до 100 включительно — "вода", выше 100 — "пар"."""
    raise NotImplementedError


def hotel_class(stars):
    """Класс отеля по звёздам: 5 — "люкс", 4 — "комфорт", 3 — "стандарт",
    1–2 — "эконом". Другие значения — "не определён"."""
    raise NotImplementedError


def season(month):
    """Время года по номеру месяца: 12,1,2 — "зима"; 3–5 — "весна";
    6–8 — "лето"; 9–11 — "осень"."""
    raise NotImplementedError


def discount_percent(nights):
    """Скидка за длительность проживания: от 14 ночей — 20,
    от 7 — 10, от 3 — 5, меньше — 0."""
    raise NotImplementedError
