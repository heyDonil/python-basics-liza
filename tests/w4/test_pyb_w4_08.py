"""Тесты задачи PYB-W4-08 — Декораторы с состоянием. Не изменять."""
from exercises.w4.pyb_w4_08 import count_calls, safe, memoize, log_calls


def test_count_calls():
    @count_calls
    def ping():
        return "pong"
    assert ping.calls == 0
    ping()
    ping()
    assert ping.calls == 2
    assert ping() == "pong"
    assert ping.calls == 3


def test_safe():
    @safe
    def risky(x):
        return 10 / x
    assert risky(2) == 5.0
    assert risky(0) is None


def test_memoize():
    @memoize
    def slow_square(x):
        return x * x
    assert slow_square(4) == 16
    assert slow_square(4) == 16
    assert slow_square.misses == 1
    assert slow_square(5) == 25
    assert slow_square.misses == 2


def test_log_calls():
    log = []
    def greet(name):
        return f"hi {name}"
    wrapped = log_calls(greet, log)
    assert wrapped("Анна") == "hi Анна"
    assert wrapped("Борис") == "hi Борис"
    assert log == ["call:greet", "call:greet"]
