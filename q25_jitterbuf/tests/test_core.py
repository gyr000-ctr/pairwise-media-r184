import math
import time

import pytest

import q25_jitterbuf as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def mk(cap=8):
    return pkg.JitterBuf(cap)


def out_of_order():
    b = mk()
    for s in (3, 1, 2):
        b.push(s, 0.0)
    return b


CASES = [
    ("顺序交付", lambda: (lambda b: (b.push(1, 0.0), b.push(2, 0.0), b.pop(2), b.pop(2), b.pop(2)))(mk()) == (True, True, 1, 2, None)),
    ("乱序重排", lambda: ((lambda b: (b.pop(9), b.pop(9), b.pop(9)))(out_of_order())) == (1, 2, 3)),
    ("播放头未到", lambda: (lambda b: (b.push(5, 0.0), b.pop(4)))(mk())[1] is None),
    ("重复包丢弃", lambda: (lambda b: (b.push(1, 0.0), b.push(1, 0.0))[1])(mk()) is False),
    ("迟到包丢弃", lambda: (lambda b: (b.push(1, 0.0), b.pop(1), b.push(1, 0.0))[2])(mk()) is False),
    ("容量拒收", lambda: (lambda b: (b.push(1, 0.0), b.push(2, 0.0), b.push(3, 0.0))[2])(mk(2)) is False),
    ("最大深度", lambda: out_of_order().stats()["max_depth"] == 3),
    ("收包计数", lambda: (lambda b: (b.push(1, 0.0), b.push(2, 0.0), b.push(2, 0.0), b.pop(2), b.stats()))(mk()) == (True, True, False, 1, {"received": 3, "accepted": 2, "delivered": 1, "dropped_dup": 1, "dropped_late": 0, "dropped_overflow": 0, "reordered": 0, "max_depth": 2})),
    ("空洞合并", lambda: (lambda b: (b.push(1, 0.0), b.push(5, 0.0), b.gaps()))(mk())[2] == [(2, 4)] and (lambda b: (b.push(1, 0.0), b.push(2, 0.0), b.push(4, 0.0), b.gaps()))(mk())[3] == [(3, 3)]),
    ("刷新后空洞起点", lambda: (lambda b: (b.push(1, 0.0), b.pop(1), b.push(4, 0.0), b.gaps()))(mk())[3] == [(2, 3)]),
    ("大跳刷新", lambda: (lambda b: (b.push(1, 0.0), b.push(2, 0.0), b.push(3, 0.0), b.flush_until(2), b.pop(3)))(mk()) == (True, True, True, 2, 3)),
    ("刷新后旧包迟到", lambda: (lambda b: (b.push(1, 0.0), b.flush_until(1), b.push(1, 0.0))[2])(mk()) is False),
    ("空缓冲", lambda: mk().pop(10) is None and mk().gaps() == []),
    ("容量非法", lambda: bad(lambda: pkg.JitterBuf(0)) and bad(lambda: pkg.JitterBuf(-1))),
    ("序号类型", lambda: bad(lambda: mk().push(1.5, 0.0)) and bad(lambda: mk().pop("3"))),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
