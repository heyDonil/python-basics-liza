"""Тесты задачи PYB-W5-02 — Методы экземпляра. Не изменять."""
from exercises.w5.pyb_w5_02 import Wallet, Counter, ShoppingCart


def test_wallet():
    w = Wallet(100)
    assert w.deposit(50) == 150
    assert w.withdraw(30) == 120
    assert w.withdraw(1000) is None
    assert w.balance == 120
    assert Wallet().balance == 0


def test_counter():
    c = Counter()
    assert c.hit() == 1
    assert c.hit() == 2
    assert c.reset() == 2
    assert c.value == 0
    assert c.hit() == 1


def test_shopping_cart():
    cart = ShoppingCart()
    assert cart.count() == 0
    assert cart.total() == 0
    cart.add("завтрак", 500)
    cart.add("спа", 2000)
    assert cart.count() == 2
    assert cart.total() == 2500
