"""PYB-W4-05 — **kwargs: именованные аргументы.

def f(**kwargs) — внутри kwargs это словарь всех именованных аргументов.
Шпаргалка:
    def f(**kwargs):    # любое число ИМЕНОВАННЫХ аргументов
        ...             # kwargs внутри — СЛОВАРЬ
    f(name="Анна", age=30)   # kwargs == {"name": "Анна", "age": 30}
    {**defaults, **overrides}   # слить, правые перекрывают

Проверка: pytest tests/w4/test_pyb_w4_05.py
"""


def build_profile(**fields):
    """Верни словарь из всех переданных именованных аргументов.

    Например: build_profile(name="Анна", age=30) -> {"name": "Анна", "age": 30}
    """
    raise NotImplementedError


def filled_fields_count(**fields):
    """Посчитай, сколько переданных полей непустые (значение не None и не "")."""
    raise NotImplementedError


def booking_request(city, **options):
    """Собери заявку: словарь с ключом "city" плюс все options.

    Например: booking_request("Сочи", nights=3) -> {"city": "Сочи", "nights": 3}
    """
    raise NotImplementedError


def format_settings(**settings):
    """Верни строку "ключ=значение" через ", " в АЛФАВИТНОМ порядке ключей.

    Например: format_settings(b=2, a=1) -> "a=1, b=2"
    """
    raise NotImplementedError


def override_defaults(defaults, **overrides):
    """Верни НОВЫЙ словарь: defaults, поверх которых применены overrides.

    Исходный defaults не меняй.
    """
    raise NotImplementedError
