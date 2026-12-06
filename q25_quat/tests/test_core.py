import math
import time

import pytest

import q25_quat as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def close(a, b, eps=1e-9):
    return all(abs(x - y) <= eps for x, y in zip(a, b))


def q45():
    s = 0.7071067811865476
    return (0.0, 0.0, s, s)


def unit(q):
    return abs(sum(v * v for v in q) ** 0.5 - 1.0) <= 1e-9


CASES = [
    ("归一化", lambda: close(pkg.normalize((0.0, 0.0, 3.0, 4.0)), (0.0, 0.0, 0.6, 0.8))),
    ("夹角九十度", lambda: abs(pkg.angle((0.0, 0.0, 0.0, 1.0), q45()) - 90.0) <= 1e-9),
    ("相反数夹角为零", lambda: pkg.angle(q45(), tuple(-v for v in q45())) <= 1e-9),
    ("插值端点", lambda: close(pkg.slerp((0.0, 0.0, 0.0, 1.0), q45(), 0.0), (0.0, 0.0, 0.0, 1.0)) and close(pkg.slerp((0.0, 0.0, 0.0, 1.0), q45(), 1.0), q45())),
    ("插值中点", lambda: close(pkg.slerp((0.0, 0.0, 0.0, 1.0), q45(), 0.5), (0.0, 0.0, 0.3826834323650898, 0.9238795325112867)) and pkg.angle(pkg.slerp(q45(), (0.0, 0.0, 0.0, 1.0), 0.3), pkg.slerp((0.0, 0.0, 0.0, 1.0), q45(), 0.7)) <= 1e-9),
    ("输出为单位长度", lambda: unit(pkg.slerp((0.0, 0.0, 0.0, 1.0), q45(), 0.37))),
    ("最短弧", lambda: unit(pkg.slerp(q45(), tuple(-v for v in q45()), 0.5))),
    ("近平行回退", lambda: unit(pkg.slerp((0.0, 0.0, 0.0, 1.0), (0.0, 0.0, 0.0, 0.99999999), 0.5))),
    ("t 越界", lambda: bad(lambda: pkg.slerp((0.0, 0.0, 0.0, 1.0), (0.0, 0.0, 0.0, 1.0), 1.5))),
    ("零四元数", lambda: bad(lambda: pkg.normalize((0.0, 0.0, 0.0, 0.0)))),
    ("长度不对", lambda: bad(lambda: pkg.normalize((0.0, 0.0, 1.0))) and bad(lambda: pkg.dot((0.0, 0.0, 1.0), (0.0, 0.0, 0.0, 1.0)))),
    ("非有限分量", lambda: bad(lambda: pkg.normalize((0.0, 0.0, 0.0, float("inf"))))),
    ("关键帧路径", lambda: pkg.slerp_path([(0.0, (0.0, 0.0, 0.0, 1.0)), (1.0, q45())], 0.5) == pkg.slerp((0.0, 0.0, 0.0, 1.0), q45(), 0.5)),
    ("路径端点与外推", lambda: close(pkg.slerp_path([(0.0, (0.0, 0.0, 0.0, 1.0)), (1.0, q45())], -3.0), (0.0, 0.0, 0.0, 1.0)) and close(pkg.slerp_path([(0.0, (0.0, 0.0, 0.0, 1.0)), (1.0, q45())], 9.0), q45())),
    ("路径非法", lambda: bad(lambda: pkg.slerp_path([(0.0, (0.0, 0.0, 0.0, 1.0))], 0.5)) and bad(lambda: pkg.slerp_path([(1.0, (0.0, 0.0, 0.0, 1.0)), (1.0, q45())], 0.5))),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
