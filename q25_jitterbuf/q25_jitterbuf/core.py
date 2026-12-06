"""乱序抖动缓冲（初始未实现，仅标准库）。"""


class JitterBuf:
    """乱序抖动缓冲"""

    def __init__(self, capacity):
        """构造：容量"""
        raise NotImplementedError

    def push(self, seq, ts=0.0):
        """收包"""
        raise NotImplementedError

    def pop(self, ready_seq):
        """按播放头交付"""
        raise NotImplementedError

    def flush_until(self, seq):
        """丢弃到指定序号"""
        raise NotImplementedError

    def gaps(self):
        """缺失序号区间"""
        raise NotImplementedError

    def stats(self):
        """统计"""
        raise NotImplementedError
