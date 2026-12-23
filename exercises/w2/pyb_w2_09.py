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
from exercises.w2.pyb_w2_04 import total


def find_room(rooms, status):
    """Верни номер ПЕРВОЙ комнаты с нужным статусом и прекрати поиск (break).

    rooms — список словарей {"number": int, "status": str}.
    Если не нашлось — верни None.
    """
    i = 0
    found = None
    while i < len(rooms):
        room = rooms[i]
        if room["status"] == status:
            found = room["number"]
            break
        i += 1
    return found



def sum_until_zero(numbers):
    """Суммируй числа списка, пока не встретится 0 — на нём остановись (break).

    Например: sum_until_zero([3, 5, 0, 100]) -> 8
    """
    i = 0
    total = 0
    while i < len(numbers):
        number = numbers[i]
        if number == 0:
            break
        total += number
        i += 1
    return total



def skip_negatives(numbers):
    """Верни сумму только неотрицательных чисел — отрицательные пропускай
    через continue."""
    i = 0
    total = 0
    while i < len(numbers):
        number = numbers[i]
        if number < 0:
            i += 1
            continue
        total += number
        i += 1
    return total


def first_valid_email(strings):
    """Верни первую строку, похожую на email: содержит "@" и "." после него.
    Не нашлась — верни None.

    Например: first_valid_email(["приве", "a@b.ru"]) -> "a@b.ru"
    """
    i = 0
    found = None
    while i < len(strings):
        text = strings[i]
        if "@" in text:
            at_index = text.find("@")
            if "." in text[at_index + 1:]:
                found = text
                break
        i += 1
    return found




def has_pair_summing_to(numbers, target):
    """Верни True, если в списке есть ДВА РАЗНЫХ ПО ИНДЕКСУ элемента,
    дающих в сумме target. Найдя пару — сразу выходи."""
    i = 0
    while i < len(numbers):
        j = i + 1
        while j < len(numbers):
            if numbers[i] + numbers[j] == target:
                return True
            j += 1
        i += 1
    return False

