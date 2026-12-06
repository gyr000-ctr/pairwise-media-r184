"""8 位 alpha 预乘与合成（初始未实现，仅标准库）。"""


def premul(p):
    """预乘"""
    raise NotImplementedError


def unpremul(p):
    """反预乘"""
    raise NotImplementedError


def over(fg, bg):
    """alpha 合成"""
    raise NotImplementedError


def roundtrip(p):
    """往返误差"""
    raise NotImplementedError


def bad_alpha(p):
    """透明像素残留"""
    raise NotImplementedError


def flatten(layers):
    """图层栈合成"""
    raise NotImplementedError
