"""PYB-W3-08 — raise: бросаем ошибки сами.

Когда функция получает недопустимые данные, правильно — не возвращать
«магическое» значение, а бросить исключение с понятным сообщением.
Шпаргалка:
    if amount <= 0:
        raise ValueError("сумма должна быть положительной")
    # raise бросает ошибку: функция прерывается, вызывающий решает,
    # ловить или нет. В тексте — ПОНЯТНОЕ сообщение

Проверка: pytest tests/w3/test_pyb_w3_08.py
"""


def validate_age(age):
    """Верни age, если он от 0 до 120 включительно.

    Иначе брось ValueError с сообщением "недопустимый возраст".
    """
    raise NotImplementedError


def validate_email(email):
    """Верни email, если в нём есть "@" и он не начинается/заканчивается на "@".

    Иначе брось ValueError("некорректный email").
    """
    raise NotImplementedError


def withdraw(balance, amount):
    """Верни новый баланс после снятия amount.

    amount <= 0 -> ValueError("сумма должна быть положительной");
    amount > balance -> ValueError("недостаточно средств").
    """
    raise NotImplementedError


def get_required(config, key):
    """Верни config[key], но если значение None или ключа нет —
    брось KeyError с сообщением, равным имени ключа."""
    raise NotImplementedError
