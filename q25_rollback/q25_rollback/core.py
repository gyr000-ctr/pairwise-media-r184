"""回滚快照缓冲（初始未实现，仅标准库）。"""


class Rollback:
    """回滚快照缓冲"""

    def __init__(self, capacity=8):
        """构造"""
        raise NotImplementedError

    def save(self, frame, state):
        """存快照"""
        raise NotImplementedError

    def restore(self, frame):
        """取快照并截断"""
        raise NotImplementedError

    def latest(self):
        """最新帧号"""
        raise NotImplementedError

    def size(self):
        """保留帧数"""
        raise NotImplementedError

    def frames(self):
        """帧号列表"""
        raise NotImplementedError
