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
    if people <= 0:
        return None

    result = total / people
    return result
print(safe_share(10, 4))


def first_word(text):
    """Верни первое слово строки. Для пустой строки (или строки из пробелов)
    верни ""."""
    if not text:
        return ""

    words = text.split()
    if not words:
        return ""
    return words[0]
print(first_word("мама я хочу ам ам"))


def login_message(user):
    """user — словарь {"name": str, "is_blocked": bool} или None.

    None -> "гость не найден"; заблокирован -> "доступ запрещён";
    иначе -> "добро пожаловать, <name>". Используй ранние return.
    """
    if user is None:
        return "гость не найден"
    if user.get("is_blocked"):
        return "доступ запрещён"
    return f"добро пожаловать, {user['name']}"




def classify_triangle(a, b, c):
    """Определи треугольник по сторонам.

    Если стороны не образуют треугольник (какая-то >= суммы двух других
    или <= 0) — верни "не треугольник". Все равны — "равносторонний",
    ровно две равны — "равнобедренный", иначе — "разносторонний".
    """
    if (
            a <= 0 or b <= 0 or c <= 0
            or a >= b + c
            or b >= a + c
            or c >= a + b
    ):
        return "не треугольник"

    if a == b == c:
        return "равносторонний"

    if a == b or a == c or b == c:
        return "равнобедренный"
    return "разносторонний"
