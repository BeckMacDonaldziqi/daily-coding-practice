# Day 33: 编辑距离（Edit Distance）

## 题目

把 `word1` 变成 `word2` 最少需要几次插入、删除、替换操作，例如 `"horse" -> "ros"` 需要 3 次。

## 做法

1. `min_distance` 用二维动态规划；
2. `min_distance_memo` 用递归加记忆化对照验证。

## 运行方法

```bash
python3 day-33/edit_distance.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出示例结果。
