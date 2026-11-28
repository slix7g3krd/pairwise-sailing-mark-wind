# pairwise-sailing-mark-wind

## 领域

游戏、图形与多媒体

## 主题

帆船绕标与风摆换舷

## 说明

风场插值连续、表观风时间对齐、绕标扫掠判定。

初始状态下 `game/sailing.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
