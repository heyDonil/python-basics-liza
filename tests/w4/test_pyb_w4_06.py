"""Тесты задачи PYB-W4-06 — *args и **kwargs вместе. Не изменять."""
from exercises.w4.pyb_w4_06 import describe_call, call_with, tag, merge_all


def test_describe_call():
    assert describe_call(1, 2, x=3) == "args=2 kwargs=1"
    assert describe_call() == "args=0 kwargs=0"


def test_call_with():
    assert call_with(max, [1, 5, 3], {}) == 5
    assert call_with(int, ["ff"], {"base": 16}) == 255
    assert call_with(sorted, [[3, 1]], {"reverse": True}) == [3, 1]


def test_tag():
    assert tag("a", "сайт", href="x") == '<a href="x">сайт</a>'
    assert tag("p", "раз", "два") == "<p>раздва</p>"
    assert tag("br") == "<br></br>"
    assert tag("img", src="a.png", alt="фото") == '<img alt="фото" src="a.png"></img>'


def test_merge_all():
    assert merge_all({"a": 1}, {"b": 2}, {"a": 9}) == {"a": 9, "b": 2}
    assert merge_all() == {}
