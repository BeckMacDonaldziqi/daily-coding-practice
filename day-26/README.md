# Day 26: 每日温度（Daily Temperatures）

## 题目

给定每日温度，对每一天求还要等几天才会出现更高温度；之后没有更高温度则为 0。例如 `[73,74,75,71,69,72,76,73]` 的答案是 `[1,1,4,2,1,1,0,0]`。

## 做法

1. `daily_temperatures(temps)` 用单调递减栈保存下标，遇到更高温度就弹出并计算天数差，时间复杂度 O(n)；
2. `daily_temperatures_bruteforce(temps)` 逐日向后扫描，时间复杂度 O(n²)，用来对照验证。

## 运行方法

```bash
python3 day-26/daily_temperatures.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出示例结果。
