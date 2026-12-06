import math
import time

import pytest

import q25_msaaresolve as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def close(a, b, eps=1e-9):
    return len(a) == len(b) and all(abs(x - y) <= eps for x, y in zip(a, b))


def two_samples():
    return [[(1.0, 0.0, 0.0, 1.0, 1.0, 0.5), (0.0, 0.0, 1.0, 1.0, 1.0, 0.5)]]


def perf():
    px = [[(0.1, 0.2, 0.3, 1.0, 1.0, 0.25),
           (0.2, 0.3, 0.4, 1.0, 1.0, 0.25),
           (0.3, 0.4, 0.5, 1.0, 1.0, 0.25),
           (0.4, 0.5, 0.6, 1.0, 1.0, 0.25)] for _ in range(120000)]
    t0 = time.perf_counter()
    pkg.resolve(px)
    return (time.perf_counter() - t0) < 1.0


CASES = [
    ("等权平均", lambda: close(pkg.resolve(two_samples())[0], (0.5, 0.0, 0.5, 1.0)) and close(pkg.resolve([list(reversed(two_samples()[0]))])[0], (0.5, 0.0, 0.5, 1.0))),
    ("最近深度优先", lambda: close(pkg.resolve([[(1.0, 0.0, 0.0, 1.0, 1.0, 1.0), (0.0, 1.0, 0.0, 1.0, 2.0, 1.0)]])[0], (1.0, 0.0, 0.0, 1.0))),
    ("零覆盖透明", lambda: pkg.resolve([[(1.0, 1.0, 1.0, 1.0, 1.0, 0.0)]])[0] == (0.0, 0.0, 0.0, 0.0)),
    ("按覆盖加权", lambda: close(pkg.resolve([[(1.0, 1.0, 1.0, 1.0, 1.0, 0.25), (0.0, 0.0, 0.0, 1.0, 1.0, 0.75)]])[0], (0.25, 0.25, 0.25, 1.0))),
    ("混深度与覆盖", lambda: close(pkg.resolve([[(1.0, 0.0, 0.0, 1.0, 1.0, 0.5), (0.0, 0.0, 1.0, 1.0, 0.4, 0.5), (0.0, 1.0, 0.0, 1.0, 0.4, 0.2)]])[0], (0.0, 0.2857142857142857, 0.7142857142857143, 1.0))),
    ("输出个数", lambda: len(pkg.resolve([[(0.0, 0.0, 0.0, 0.0, 1.0, 1.0)], []])) == 2),
    ("降采样合并", lambda: close(pkg.resolve_half([[(1.0, 0.0, 0.0, 1.0, 1.0, 1.0)], [(0.0, 0.0, 0.0, 1.0, 1.0, 1.0)], [(0.0, 1.0, 0.0, 1.0, 1.0, 1.0)], [(0.0, 0.0, 1.0, 1.0, 1.0, 1.0)]])[0], (0.25, 0.25, 0.25, 1.0))),
    ("降采样非法", lambda: bad(lambda: pkg.resolve_half([[(1.0, 0.0, 0.0, 1.0, 1.0, 1.0)]]))),
    ("单采样点", lambda: close(pkg.resolve([[(0.25, 0.5, 0.75, 0.5, 3.0, 1.0)]])[0], (0.25, 0.5, 0.75, 0.5))),
    ("全零覆盖", lambda: pkg.resolve([[(1.0, 1.0, 1.0, 1.0, 1.0, 0.0), (0.0, 1.0, 0.0, 1.0, 1.0, 0.0)]])[0] == (0.0, 0.0, 0.0, 0.0) and pkg.resolve([]) == [] and pkg.resolve_half([]) == []),
    ("非六元组", lambda: bad(lambda: pkg.resolve([[(1.0, 0.0, 0.0, 1.0, 1.0)]]))),
    ("覆盖率越界", lambda: bad(lambda: pkg.resolve([[(1.0, 0.0, 0.0, 1.0, 1.0, 1.5)]]))),
    ("深度非有限", lambda: bad(lambda: pkg.resolve([[(1.0, 0.0, 0.0, 1.0, float("nan"), 1.0)]]))),
    ("分量非数值", lambda: bad(lambda: pkg.resolve([[(1.0, "x", 0.0, 1.0, 1.0, 1.0)]]))),
    ("二十万像素性能", lambda: perf()),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
