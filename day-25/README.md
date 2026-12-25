# Day 25: 合并区间（Merge Intervals）

## 题目

给定若干区间 `[start, end]`，合并所有重叠区间。例如 `[[1,3],[2,6],[8,10],[15,18]]` 合并为 `[[1,6],[8,10],[15,18]]`。

## 做法

1. `merge(intervals)` 按 start 排序后线性扫描，重叠就延长 end，时间复杂度 O(n log n)；
2. `merge_bruteforce(intervals)` 反复两两合并直到稳定，时间复杂度 O(n²)，用来对照验证。

## 运行方法

```bash
python3 day-25/merge_intervals.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出示例结果。
