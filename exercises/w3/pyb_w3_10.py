"""PYB-W3-10 — Практика: надёжный разбор данных.

Данные приходят «грязными» — функции должны переживать мусор,
не роняя программу.
Шпаргалка:
    result = []
    for s in strings:
        try:
            result.append(float(s))
        except ValueError:
            continue        # мусор пропускаем, цикл живёт дальше
    a, b, c = line.split(";")   # не 3 части -> ValueError

Проверка: pytest tests/w3/test_pyb_w3_10.py
"""


def parse_prices(strings):
    """Дан список строк. Верни список чисел float из тех строк,
    что удалось преобразовать; мусор молча пропускай.

    Например: parse_prices(["100", "abc", "99.5"]) -> [100.0, 99.5]
    """
    raise NotImplementedError


def sum_valid(strings):
    """Верни сумму всех чисел, которые удалось разобрать из списка строк.

    Используй parse_prices.
    """
    raise NotImplementedError


def parse_booking_line(line):
    """Разбери строку формата "город;ночи;цена" в словарь
    {"city": str, "nights": int, "price": float}.

    Любая проблема (не хватает частей, не числа) -> верни None.
    """
    raise NotImplementedError


def parse_report(lines):
    """Разбери список строк-бронирований (формат как в parse_booking_line).

    Верни кортеж (список_словарей_из_валидных_строк, количество_отброшенных).
    """
    raise NotImplementedError
