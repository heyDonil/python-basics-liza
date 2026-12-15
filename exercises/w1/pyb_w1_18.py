"""PYB-W1-18 — Разбор пользовательского ввода.

Комбинируем строки, приведение типов и проверки. Исключения тут не нужны —
обходись методами строк (isdigit, strip, replace и т.п.).
Шпаргалка:
    "25".isdigit()     # True — только цифры?
    " 42 ".strip()     # "42"
    "99.90".replace(".", "", 1)   # "9990" — убрать ОДНУ точку
    "15%".rstrip("%")  # "15" — срезать символ справа
    int(...) / float(...) — после проверок

Проверка: pytest tests/w1/test_pyb_w1_18.py
"""


def parse_age(text):
    """Разбери введённый возраст.

    Если строка (после удаления пробелов по краям) состоит только из цифр —
    верни возраст числом int, иначе верни None.
    Например: parse_age(" 25 ") -> 25, parse_age("25 лет") -> None
    """
    striped = text.strip()
    if striped.isdigit():
        return int(striped)
    else:
        return None

def parse_yes_no(answer):
    """Разбери ответ пользователя: "да" -> True, "нет" -> False, иначе None.

    Регистр и пробелы по краям не должны влиять: " ДА " -> True.
    """
    answer_formatted = answer.strip().lower()
    if answer_formatted == 'да':
        return True
    elif answer_formatted == 'нет':
            return False
    else:
        return None


def is_valid_price(text):
    """Верни True, если строка — корректная цена: целое число или число
    с одной точкой ("250", "99.90").

    Подсказка: убери одну точку через replace(".", "", 1) и проверь isdigit.
    Пустая строка и "1.2.3" — некорректны.
    """
    if text.replace(".", "", 1).isdigit():
        return True
    else:
        return False


def percent_to_fraction(text):
    """Преобразуй строку вида "15%" в долю 0.15.

    Например: percent_to_fraction("100%") -> 1.0
    """
    text_strip = text.rstrip("%")
    new_text = float(text_strip) / 100
    return new_text


def clean_int(text):
    """Преобразуй строку с пробелами по краям в int.

    Например: clean_int("  42  ") -> 42
    """
    clean = text.strip()
    return int(clean)
