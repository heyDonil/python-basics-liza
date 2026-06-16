"""PYB-W4-08 — Декораторы с состоянием и обработкой ошибок.

Обёртка может хранить состояние (счётчики) и перехватывать исключения.
Шпаргалка:
    def count_calls(func):
        def wrapper(*args, **kwargs):
            wrapper.calls += 1           # состояние — атрибут обёртки
            return func(*args, **kwargs)
        wrapper.calls = 0                # инициализация ПОСЛЕ def
        return wrapper
    # try/except внутри wrapper — перехват ошибок функции

Проверка: pytest tests/w4/test_pyb_w4_08.py
"""


def count_calls(func):
    """Декоратор: считает вызовы функции в атрибуте wrapper.calls.

    Например: f = count_calls(g); f(); f(); f.calls -> 2
    """
    raise NotImplementedError


def safe(func):
    """Декоратор: если функция бросила ЛЮБОЕ исключение — верни None."""
    raise NotImplementedError


def memoize(func):
    """Декоратор-кэш для функции ОДНОГО аргумента: повторный вызов с тем же
    аргументом возвращает сохранённый результат, не вызывая функцию заново.

    Количество РЕАЛЬНЫХ вызовов храни в wrapper.misses.
    """
    raise NotImplementedError


def log_calls(func, log):
    """НЕ совсем декоратор: принимает функцию и СПИСОК log.

    Верни обёртку, которая перед каждым вызовом добавляет в log строку
    "call:<имя функции>" (func.__name__), затем возвращает результат func.
    """
    raise NotImplementedError
