# Day 28: 无重复字符的最长子串（Longest Substring Without Repeating Characters）

## 题目

给定字符串 `s`，找出其中不含重复字符的最长子串的长度。例如 `"abcabcbb"` 的答案是 3（`"abc"`），`"bbbbb"` 的答案是 1。

## 做法

1. `length_of_longest_substring(s)` 用滑动窗口加哈希表记录每个字符最近出现的位置，遇到重复就把左边界跳到重复位置之后，时间复杂度 O(n)；
2. `length_of_longest_substring_bruteforce(s)` 枚举每个起点向右扩展到出现重复为止，用来对照验证。

## 运行方法

```bash
python3 day-28/longest_substring.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出示例结果。
