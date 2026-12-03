"""PYB-W1-05 — Методы строк.

Используй встроенные методы: strip, lower, upper, replace, startswith,
endswith, count, title.
Шпаргалка:
    "  Hi ".strip()        # "Hi" — убрать пробелы по краям
    "Hi".lower() / .upper()  # "hi" / "HI"
    "спам и спам".replace("спам", "**")  # замена всех вхождений
    "https://x".startswith("https://")   # True
    "a.png".endswith(".png")             # True
    "банан".count("а")     # 2
    "нижний тагил".title() # "Нижний Тагил" 

Проверка: pytest tests/w1/test_pyb_w1_05.py
"""


def clean_username(raw):
    """Приведи введённый логин к каноничному виду: убери пробелы по краям
    и переведи в нижний регистр.

    Например: clean_username("  Ivan_Petrov ") -> "ivan_petrov"
    """
    return raw.strip().lower()


def shout(text):
    """Верни строку в верхнем регистре."""
    return text.upper()


def is_secure_url(url):
    """Верни True, если адрес начинается с "https://"."""
    return url.startswith('https://')


def is_image_file(filename):
    """Верни True, если имя файла заканчивается на ".png" или ".jpg"."""
    return filename.endswith('.png') or filename.endswith('.jpg')


def censor_word(text, word):
    """Замени все вхождения слова word на строку из звёздочек той же длины.

    Например: censor_word("это плохой отель", "плохой") -> "это ****** отель"
    """
    return text.replace(word, '*' * len(word))


def count_char(text, char):
    """Посчитай, сколько раз символ char встречается в строке. Используй метод count."""
    return text.count(char)


def pretty_city(city):
    """Верни название города, где каждое слово с заглавной буквы.

    Например: pretty_city("нижний новгород") -> "Нижний Новгород"
    """
    return city.title()
