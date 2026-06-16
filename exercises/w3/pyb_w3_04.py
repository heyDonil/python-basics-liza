"""PYB-W3-04 — Область видимости.

Переменная, созданная в функции, — локальная: снаружи её не видно.
Чтобы менять модульную (глобальную) переменную, нужно слово global.
Шпаргалка:
    counter = 0           # переменная МОДУЛЯ (глобальная)

    def inc():
        global counter    # без этого присваивание создаст ЛОКАЛЬНУЮ
        counter += 1
    # Параметр с тем же именем затеняет глобальную внутри функции

Проверка: pytest tests/w3/test_pyb_w3_04.py
"""

counter = 0


def increment_counter():
    """Увеличь ГЛОБАЛЬНУЮ переменную counter на 1 и верни её новое значение.

    Понадобится объявление: global counter.
    """
    raise NotImplementedError


def reset_counter():
    """Сбрось глобальный counter в 0."""
    raise NotImplementedError


def double_locally(numbers):
    """Верни НОВЫЙ список с удвоенными числами. Исходный список
    меняться не должен — работай с локальной копией/новым списком."""
    raise NotImplementedError


def shadowing_demo(counter):
    """Параметр counter ЗАТЕНЯЕТ глобальную переменную с тем же именем.

    Верни параметр counter, умноженный на 10 — глобальный counter
    не трогай и не используй.
    """
    raise NotImplementedError
