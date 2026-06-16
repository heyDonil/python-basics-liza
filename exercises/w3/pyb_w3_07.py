"""PYB-W3-07 — try/except: разные типы ошибок.

Один try может иметь несколько веток except — на разные ошибки
реагируем по-разному.
Шпаргалка:
    try:
        ...
    except ValueError:
        ...     # одна реакция
    except ZeroDivisionError:
        ...     # другая
    # Сработает ПЕРВАЯ подходящая ветка

Проверка: pytest tests/w3/test_pyb_w3_07.py
"""


def describe_failure(func):
    """Вызови переданную функцию без аргументов и верни строку-итог:

    нет ошибки -> "ok: <результат>";
    ValueError -> "ошибка значения";
    ZeroDivisionError -> "деление на ноль";
    KeyError -> "нет ключа".
    """
    raise NotImplementedError


def price_per_guest(total_text, guests_text):
    """Обе суммы приходят строками. Верни total / guests.

    Если какая-то строка не число — верни "некорректные данные";
    если гостей ноль — верни "нет гостей".
    """
    raise NotImplementedError


def read_field(data, key):
    """Верни data[key].strip() — значение поля без крайних пробелов.

    Если ключа нет (KeyError) — верни "";
    если значение не строка (AttributeError) — верни str(значения).
    """
    raise NotImplementedError


def safe_chain(data):
    """Верни data["user"]["age"] + 1.

    KeyError -> "нет данных"; TypeError (по пути попалось не-словарь/None) ->
    "битые данные".
    """
    raise NotImplementedError
