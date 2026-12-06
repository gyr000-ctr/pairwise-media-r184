import math
import time

import pytest

import q25_rollback as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def filled(cap=8):
    r = pkg.Rollback(cap)
    for f in range(1, 6):
        r.save(f, {"hp": f * 10, "pos": [f, f]})
    return r


def stored_copy():
    r = pkg.Rollback()
    s = {"hp": 1}
    r.save(1, s)
    s["hp"] = 999
    return r.restore(1)


def restored_copy():
    r = pkg.Rollback()
    r.save(1, {"hp": 1})
    s = r.restore(1)
    s["hp"] = 999
    return r.restore(1)


def cap2():
    r = pkg.Rollback(2)
    for f in (1, 2, 3):
        r.save(f, {"n": f})
    return r.frames()


def restore_evicted():
    r = pkg.Rollback(2)
    for f in (1, 2, 3):
        r.save(f, {"n": f})
    return r.restore(1)


CASES = [
    ("最新帧号", lambda: filled().latest() == 5),
    ("帧号列表", lambda: filled().frames() == [1, 2, 3, 4, 5]),
    ("重复帧号", lambda: bad(lambda: (lambda r: (r.save(1, {}), r.save(1, {})))(pkg.Rollback()))),
    ("跳帧", lambda: bad(lambda: (lambda r: (r.save(1, {}), r.save(3, {})))(pkg.Rollback()))),
    ("回滚取状态", lambda: filled().restore(3) == {"hp": 30, "pos": [3, 3]}),
    ("回滚丢弃新帧", lambda: (lambda r: (r.restore(3), r.latest(), r.size()))(filled()) == ({"hp": 30, "pos": [3, 3]}, 3, 3)),
    ("容量淘汰最旧", lambda: cap2() == [2, 3] and bad(restore_evicted)),
    ("存的是副本", lambda: stored_copy() == {"hp": 1}),
    ("取的是副本", lambda: restored_copy() == {"hp": 1}),
    ("容量非法", lambda: bad(lambda: pkg.Rollback(0))),
    ("状态类型", lambda: bad(lambda: pkg.Rollback().save(1, [1, 2])) and bad(lambda: pkg.Rollback().save(True, {}))),
    ("空缓冲", lambda: pkg.Rollback().latest() is None and pkg.Rollback().frames() == []),
    ("重放续写", lambda: ((lambda r: r.replay(3, [1, 2], lambda s, i: {"hp": s["hp"] + i}))(filled())) == 5),
    ("重放后状态", lambda: ((lambda r: (r.replay(1, [7], lambda s, i: {"hp": s["hp"] + i}), r.restore(2)))(filled()))[1] == {"hp": 17}),
    ("重放非法", lambda: bad(lambda: filled().replay(1, [], None)) and bad(lambda: pkg.Rollback().replay(1, [1], lambda s, i: {"a": 1}))),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
