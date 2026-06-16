"""PYB-W2-03 — Условия: составные и вложенные.

Комбинируем and / or / not и условия внутри условий.
Шпаргалка:
    if a and (b or c): ...     # скобки задают порядок
    if not x: ...              # отрицание
    if outer:
        if inner: ...          # вложенный if
    "abc".isalpha()   # только буквы?
    "123".isdigit()   # только цифры?

Проверка: pytest tests/w2/test_pyb_w2_03.py
"""


def can_check_in(has_passport, age, with_parent):
    """Заселение в отель: можно, если есть паспорт И (гость совершеннолетний
    ИЛИ он с родителем). Верни True/False."""
    raise NotImplementedError


def shipping_zone(city, order_total):
    """Зона доставки: если город "Москва" или "Санкт-Петербург" — зона "локальная",
    но при заказе до 1000 рублей (не включая) даже для них — "недоступна".
    Остальные города: от 5000 — "федеральная", иначе — "недоступна"."""
    raise NotImplementedError


def room_label(floor, has_window):
    """Метка номера: на 1 этаже с окном — "сад", выше 7 этажа с окном — "вид на город",
    любой без окна — "без окна", остальные — "стандарт"."""
    raise NotImplementedError


def password_strength(password):
    """Сила пароля: короче 8 символов — "слабый";
    8+ символов, но только буквы ИЛИ только цифры — "средний";
    8+ символов с буквами И цифрами — "сильный".

    Подсказка: методы isalpha() и isdigit().
    """
    raise NotImplementedError


def is_leap_year(year):
    """Верни True, если год високосный: делится на 4, но не на 100 —
    либо делится на 400."""
    raise NotImplementedError
