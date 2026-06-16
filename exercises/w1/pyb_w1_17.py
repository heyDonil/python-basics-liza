"""PYB-W1-17 — Приведение типов.

Явные преобразования: int(), float(), str(), bool().
Шпаргалка:
    int("42")      # 42
    float("19.5")  # 19.5
    str(42)        # "42"
    int(3.99)      # 3 — дробная часть ОТБРАСЫВАЕТСЯ (не округление!)
    bool(0), bool(""), bool([])   # False — «пустое» ложно
    "".join(["1", "0"])           # "10" — склейка списка строк

Проверка: pytest tests/w1/test_pyb_w1_17.py
"""


def str_to_int(text):
    """Преобразуй строку в целое число.

    Например: str_to_int("42") -> 42
    """
    raise NotImplementedError


def str_to_float(text):
    """Преобразуй строку в число с плавающей точкой.

    Например: str_to_float("199.99") -> 199.99
    """
    raise NotImplementedError


def number_to_str(number):
    """Преобразуй число в строку."""
    raise NotImplementedError


def truncate(value):
    """Отбрось дробную часть числа (без округления!) и верни int.

    Например: truncate(3.99) -> 3
    """
    raise NotImplementedError


def is_truthy(value):
    """Верни истинность значения по правилам Python: bool(value).

    Помни: 0, "", [], {}, None — «ложные», остальное — «истинное».
    """
    raise NotImplementedError


def digits_to_number(digits):
    """Дан список строк-цифр. Склей их в одно целое число.

    Например: digits_to_number(["1", "0", "5"]) -> 105
    """
    raise NotImplementedError
