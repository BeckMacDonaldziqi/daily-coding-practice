# Day 31: 最小栈（Min Stack）

## 题目

设计一个栈，支持 `push`、`pop`、`top`，并能在 O(1) 时间内取到最小值 `get_min`。

## 做法

1. `MinStack` 用辅助栈同步记录每层最小值；
2. `MinStackDiff` 只存与当前最小值的差值，负差值表示刷新最小值。

## 运行方法

```bash
python3 day-31/min_stack.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出示例结果。
