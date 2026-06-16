"""PYB-W4-09 — Практика: всё вместе.

Лямбды, args/kwargs и декораторы в задачах «как в жизни».
Шпаргалка:
    def retry(times):            # декоратор С ПАРАМЕТРОМ — три этажа:
        def deco(func):          # 1) принять параметр  2) принять функцию
            def wrapper(*args, **kwargs):   # 3) обёртка
                ...
            return wrapper
        return deco
    for f in funcs: value = f(value)   # конвейер функций

Проверка: pytest tests/w4/test_pyb_w4_09.py
"""


def top_hotels(hotels, n, key_field):
    """Верни список ИМЁН первых n отелей, отсортированных по полю key_field
    по убыванию.

    hotels — список словарей с ключами "name" и key_field.
    """
    raise NotImplementedError


def pipeline(value, *funcs):
    """Прогони value через цепочку функций слева направо.

    Например: pipeline(" 42 ", str.strip, int) -> 42
    """
    raise NotImplementedError


def make_validator(**rules):
    """Верни функцию-валидатор словаря. rules: имя_поля=функция-проверка.

    Валидатор принимает словарь data и возвращает отсортированный список полей,
    НЕ прошедших проверку (поле отсутствует -> тоже не прошло).

    Например: v = make_validator(age=lambda x: x >= 18)
              v({"age": 15}) -> ["age"];  v({}) -> ["age"]
    """
    raise NotImplementedError


def retry(times):
    """Декоратор С ПАРАМЕТРОМ: повторяет функцию до times раз, пока она
    бросает исключение; если все попытки провалились — пробрасывает последнее.

    Например: @retry(3) — до трёх попыток.
    """
    raise NotImplementedError
