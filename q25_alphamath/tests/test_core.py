import math
import time

import pytest

import q25_alphamath as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def perf():
    t0 = time.perf_counter()
    for i in range(100000):
        pkg.premul((i % 256, 128, 64, 200))
    return (time.perf_counter() - t0) < 0.4


CASES = [
    ("不透明预乘", lambda: pkg.premul((255, 128, 0, 255)) == (255, 128, 0, 255)),
    ("全透明预乘", lambda: pkg.premul((200, 100, 50, 0)) == (0, 0, 0, 0)),
    ("半透明预乘", lambda: pkg.premul((255, 0, 0, 128)) == (128, 0, 0, 128)),
    ("半透明反预乘", lambda: pkg.unpremul((128, 0, 0, 128)) == (255, 0, 0, 128)),
    ("零 alpha 反预乘", lambda: pkg.unpremul((0, 0, 0, 0)) == (0, 0, 0, 0)),
    ("往返误差", lambda: all(max(pkg.roundtrip((r, g, b, a))[i] - (r, g, b, a)[i] for i in range(3)) <= 1 for r in (0, 1, 127, 254, 255) for g in (0, 200) for b in (0, 255) for a in (128, 192, 255))),
    ("透明合成", lambda: pkg.over((255, 0, 0, 0), (0, 0, 255, 255)) == (0, 0, 255, 255)),
    ("半透明合成", lambda: pkg.over((255, 0, 0, 128), (0, 0, 255, 255))[0] > 100 and pkg.over((255, 0, 0, 128), (0, 0, 255, 255))[2] > 100),
    ("合成 alpha 累加", lambda: pkg.over((255, 0, 0, 128), (0, 0, 255, 200))[3] == 227),
    ("通道越界", lambda: bad(lambda: pkg.premul((256, 0, 0, 255))) and bad(lambda: pkg.unpremul((-1, 0, 0, 255)))),
    ("元组长度", lambda: bad(lambda: pkg.premul((1, 2, 3))) and pkg.bad_alpha((10, 0, 0, 0)) and pkg.bad_alpha((0, 0, 0, 0)) is False),
    ("十万次预乘性能", lambda: perf()),
    ("图层栈合成", lambda: pkg.flatten([((0, 0, 255, 255), False), ((255, 0, 0, 255), False)]) == (255, 0, 0, 255) and pkg.flatten([((0, 0, 255, 255), False), ((255, 0, 0, 0), False)]) == (0, 0, 255, 255)),
    ("预乘图层入栈", lambda: pkg.flatten([((0, 0, 0, 0), False), ((0, 0, 255, 255), False), ((128, 0, 0, 128), True)])[0] == 128),
    ("图层非法", lambda: bad(lambda: pkg.flatten([])) and bad(lambda: pkg.flatten([((1, 2, 3, 4), 1)]))),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
