"""Тесты задачи PYB-W5-07 — Переопределение методов и super(). Не изменять."""
from exercises.w5.pyb_w5_07 import Room, LuxRoom, SeaViewRoom, Logger, TimestampLogger


def test_room():
    assert Room(101, 2000).price() == 2000


def test_lux_room():
    lux = LuxRoom(501, 2000)
    assert lux.price() == 4000
    assert isinstance(lux, Room)


def test_sea_view_room():
    sea = SeaViewRoom(301, 2000)
    assert sea.price() == 3500


def test_logger():
    log = Logger()
    log.log("старт")
    log.log("стоп")
    assert log.records == ["старт", "стоп"]


def test_timestamp_logger():
    log = TimestampLogger("[booking]")
    log.log("создано")
    assert log.records == ["[booking] создано"]
    assert isinstance(log, Logger)
