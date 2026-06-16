"""PYB-W4-06 — *args и **kwargs вместе.

def f(*args, **kwargs) принимает что угодно; f(*lst, **dct) — распаковка
при вызове.
Шпаргалка:
    def f(*args, **kwargs): ...   # принимает вообще всё
    f(*lst)      # распаковать список В аргументы
    f(**dct)     # распаковать словарь в именованные
    func(*args_list, **kwargs_dict)   # переброс дальше

Проверка: pytest tests/w4/test_pyb_w4_06.py
"""


def describe_call(*args, **kwargs):
    """Верни строку "args=<N> kwargs=<M>" — сколько пришло позиционных
    и именованных аргументов.

    Например: describe_call(1, 2, x=3) -> "args=2 kwargs=1"
    """
    raise NotImplementedError


def call_with(func, args_list, kwargs_dict):
    """Вызови func, распаковав args_list как позиционные и kwargs_dict
    как именованные аргументы, и верни результат.

    Подсказка: func(*args_list, **kwargs_dict).
    """
    raise NotImplementedError


def tag(name, *children, **attrs):
    """Собери HTML-тег: имя, дети (строки) внутрь, атрибуты в открывающий тег.

    Атрибуты — в алфавитном порядке, формат ' ключ="значение"'.
    Например: tag("a", "сайт", href="x") -> '<a href="x">сайт</a>'
              tag("p", "раз", "два") -> '<p>раздва</p>'
    """
    raise NotImplementedError


def merge_all(*dicts):
    """Слей любое число словарей в один новый (поздние перекрывают ранние)."""
    raise NotImplementedError
