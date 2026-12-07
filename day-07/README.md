# Day 7: 变位词判断（anagram check）

## 题目

判断两个字符串是不是彼此的变位词：字母相同、个数相同，只是顺序不同。

例如：

- `listen` 和 `silent` → 是变位词
- `hello` 和 `world` → 不是变位词

## 做法

1. 先比长度，长度不同直接不是变位词；
2. 用 `collections.Counter` 分别统计两个字符串里每个字母出现的次数；
3. 两份统计结果相等，就是变位词。

默认忽略大小写和空格（`Astronomer` 和 `Moon starer` 算变位词）。

时间复杂度 O(n)，空间复杂度 O(n)。

## 运行方法

```bash
python3 day-07/anagram.py
```

脚本先跑 `assert` 自测（通过后打印 `All tests passed.`），再输出几个示例的检查结果。
