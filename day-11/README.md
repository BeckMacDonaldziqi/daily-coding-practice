# Day 11: 合并两个有序列表（Merge Sorted Lists）

## 题目

把两个已经排好序的列表合并成一个新的有序列表，重复元素保留。

例如，`[1, 3, 5]` 和 `[2, 4, 6]` 合并后是 `[1, 2, 3, 4, 5, 6]`。

## 做法

1. `merge_sorted_lists(a, b)` 用双指针从头比较两个列表，每次取较小的那个放进结果，剩下的尾巴直接接上；不修改原列表，时间复杂度 O(n + m)；
2. `merge_multiple(lists)` 复用它，逐个把多个有序列表合并成一个，空列表组返回 `[]`。

## 运行方法

```bash
python3 day-11/merge_sorted_lists.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出两个合并示例。
