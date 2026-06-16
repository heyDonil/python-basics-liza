"""PYB-W2-09 — break и continue.

break — выйти из цикла досрочно, continue — пропустить итерацию.
Шпаргалка:
    for x in items:
        if x == 0:
            break        # выйти из цикла совсем
        if x < 0:
            continue     # пропустить эту итерацию
        ...
    # return из цикла — тоже мгновенный выход из функции

Проверка: pytest tests/w2/test_pyb_w2_09.py
"""


def find_room(rooms, status):
    """Верни номер ПЕРВОЙ комнаты с нужным статусом и прекрати поиск (break).

    rooms — список словарей {"number": int, "status": str}.
    Если не нашлось — верни None.
    """
    raise NotImplementedError


def sum_until_zero(numbers):
    """Суммируй числа списка, пока не встретится 0 — на нём остановись (break).

    Например: sum_until_zero([3, 5, 0, 100]) -> 8
    """
    raise NotImplementedError


def skip_negatives(numbers):
    """Верни сумму только неотрицательных чисел — отрицательные пропускай
    через continue."""
    raise NotImplementedError


def first_valid_email(strings):
    """Верни первую строку, похожую на email: содержит "@" и "." после него.
    Не нашлась — верни None.

    Например: first_valid_email(["приве", "a@b.ru"]) -> "a@b.ru"
    """
    raise NotImplementedError


def has_pair_summing_to(numbers, target):
    """Верни True, если в списке есть ДВА РАЗНЫХ ПО ИНДЕКСУ элемента,
    дающих в сумме target. Найдя пару — сразу выходи."""
    raise NotImplementedError
