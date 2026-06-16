"""PYB-W3-03 — Ранний return.

return завершает функцию сразу — этим удобно отсекать особые случаи
в начале («guard clauses») вместо вложенных if.
Шпаргалка:
    def f(x):
        if x < 0:
            return None     # особый случай — выходим СРАЗУ
        ...                  # дальше «чистая» основная логика
    # Гард-условия в начале вместо вложенных if

Проверка: pytest tests/w3/test_pyb_w3_03.py
"""


def safe_share(total, people):
    """Раздели total поровну между people людьми (вещественное деление).

    Если people <= 0 — сразу верни None (ранний return).
    """
    raise NotImplementedError


def first_word(text):
    """Верни первое слово строки. Для пустой строки (или строки из пробелов)
    верни ""."""
    raise NotImplementedError


def login_message(user):
    """user — словарь {"name": str, "is_blocked": bool} или None.

    None -> "гость не найден"; заблокирован -> "доступ запрещён";
    иначе -> "добро пожаловать, <name>". Используй ранние return.
    """
    raise NotImplementedError


def classify_triangle(a, b, c):
    """Определи треугольник по сторонам.

    Если стороны не образуют треугольник (какая-то >= суммы двух других
    или <= 0) — верни "не треугольник". Все равны — "равносторонний",
    ровно две равны — "равнобедренный", иначе — "разносторонний".
    """
    raise NotImplementedError
