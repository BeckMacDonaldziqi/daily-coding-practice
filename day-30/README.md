# Day 30: 接雨水（Trapping Rain Water）

## 题目

给定 `n` 个非负整数表示每个宽度为 1 的柱子的高度，计算下雨之后能接多少雨水。例如 `[0,1,0,2,1,0,1,3,2,1,2,1]` 的答案是 6。

## 做法

1. `trap(height)` 用双指针从两端向中间走，维护左右最高柱，较低一侧的水位由该侧最高柱决定，时间复杂度 O(n)、空间 O(1)；
2. `trap_bruteforce(height)` 对每根柱子分别求左右最高柱，用来对照验证。

## 运行方法

```bash
python3 day-30/trapping_rain_water.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出示例结果。
