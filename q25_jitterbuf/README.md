# q25_jitterbuf

## 题面（可直接粘贴）

乱序抖动缓冲（序号排序 + 容量封顶 + 空洞合并）。约束：必须按序号排序交付，每次只交付缓冲里最小的且不大于播放头者，否则返回空；已交付序号再到达按迟到丢弃、同序号重复按重复丢弃、缓冲满按溢出拒收，四类结果必须互不串味且与总收包数自洽（收下加三类丢弃恰好等于收到）；统计必须分开给出 received、accepted、delivered、dropped_dup、dropped_late、dropped_overflow、reordered、max_depth 八个字段；必须再实现空洞查询：返回当前待播区间里缺失序号的闭区间，连续缺失必须合并成一段，起点为已交付序号加一；大跳刷新必须丢弃不大于指定序号的待播包并返回个数；边界必须逐条覆盖：空缓冲查询返回空、交付完再查返回空、刷新后旧包按迟到处理、序号必须是整数否则报错；非法容量与非法序号可区分报错。 工作目录为仓库内的 q25_jitterbuf/。 验收：cd q25_jitterbuf && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_jitterbuf && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：音视频处理
- 任务类型：功能开发
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
