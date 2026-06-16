"""Тесты задачи PYB-W1-05 — Методы строк. Не изменять."""
from exercises.w1.pyb_w1_05 import (
    clean_username,
    shout,
    is_secure_url,
    is_image_file,
    censor_word,
    count_char,
    pretty_city,
)


def test_clean_username():
    assert clean_username("  Ivan_Petrov ") == "ivan_petrov"
    assert clean_username("ADMIN") == "admin"
    assert clean_username(" ok ") == "ok"


def test_shout():
    assert shout("тише") == "ТИШЕ"
    assert shout("Wi-Fi") == "WI-FI"


def test_is_secure_url():
    assert is_secure_url("https://rv-school.ru") is True
    assert is_secure_url("http://rv-school.ru") is False
    assert is_secure_url("ftp://files") is False


def test_is_image_file():
    assert is_image_file("photo.png") is True
    assert is_image_file("photo.jpg") is True
    assert is_image_file("doc.pdf") is False


def test_censor_word():
    assert censor_word("это плохой отель", "плохой") == "это ****** отель"
    assert censor_word("спам спам", "спам") == "**** ****"
    assert censor_word("чисто", "грязь") == "чисто"


def test_count_char():
    assert count_char("банан", "а") == 2
    assert count_char("банан", "н") == 2
    assert count_char("банан", "x") == 0


def test_pretty_city():
    assert pretty_city("нижний новгород") == "Нижний Новгород"
    assert pretty_city("казань") == "Казань"
