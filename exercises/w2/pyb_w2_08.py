"""PYB-W2-08 — Цикл while: обработка очередей.

Сценарий «бери элементы, пока выполняется условие» — частый паттерн
обработки списков.
Шпаргалка:
    i = 0
    while i < len(items) and «условие»:
        ...          # обработка items[i]
        i += 1
    # Удобно, когда стоп зависит от данных, а не от конца списка

Проверка: pytest tests/w2/test_pyb_w2_08.py
"""


def fill_bus(groups, seats):
    """В очереди стоят группы туристов (список размеров групп). Сажаем группы
    в автобус строго по порядку, пока следующая группа целиком помещается
    в оставшиеся места. Верни, сколько ЧЕЛОВЕК уехало.

    Например: fill_bus([3, 4, 2, 5], 8) -> 7
    (группы 3 и 4 сели, осталось 1 место — группа 2 не помещается, посадка окончена).
    """
    i = 0
    boarded = 0
    while i < len(groups):
        group = groups[i]
        if group > seats:
            break
        seats -= group
        boarded += group
        i += 1
    return boarded


def spend_budget(prices, budget):
    """Покупаем товары по списку по порядку, пока хватает бюджета.
    Верни список купленных цен.

    Например: spend_budget([300, 500, 400], 900) -> [300, 500]
    """
    result = []
    i = 0
    while i < len(prices):
        price = prices[i]
        if price > budget:
            break
        result.append(price)
        budget -= price
        i += 1
    return result


def first_over_limit(daily_visitors, limit):
    """Верни индекс первого дня, когда посетителей стало БОЛЬШЕ limit.
    Если такого дня нет — верни -1.

    Например: first_over_limit([80, 120, 90], 100) -> 1
    """
    i = 0
    while i < len(daily_visitors):
        if daily_visitors[i] > limit:
            return i
        i += 1
    return -1


def collatz_steps(n):
    """Шаги гипотезы Коллатца до единицы: чётное -> n/2, нечётное -> 3n+1.
    Верни количество шагов.

    Например: collatz_steps(6) -> 8 (6,3,10,5,16,8,4,2,1)
    """
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps
