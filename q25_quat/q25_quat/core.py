"""四元数插值（初始未实现，仅标准库）。"""


def normalize(q):
    """归一化"""
    raise NotImplementedError


def dot(a, b):
    """点积"""
    raise NotImplementedError


def angle(a, b):
    """夹角"""
    raise NotImplementedError


def slerp(a, b, t):
    """球面插值"""
    raise NotImplementedError


def slerp_path(keys, t):
    """关键帧路径"""
    raise NotImplementedError
