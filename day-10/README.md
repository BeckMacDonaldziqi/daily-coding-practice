# Day 10: 词频统计（Word Frequency）

## 题目

统计一段文本里每个词出现的次数，并找出出现次数最多的前几个词。

例如，文本 `"The cat sat on the mat, the cat slept."` 里：

- `the` 出现 3 次，`cat` 出现 2 次
- 出现次数最多的前 3 个词是 `[("the", 3), ("cat", 2), ("mat", 1)]`

## 做法

1. `word_frequency(text)` 先把文本转小写，再用正则只留字母和数字，按词切分，用字典逐个计数；
2. `most_common(text, n)` 把字典按次数从高到低排序，次数相同时按词的字典序排，保证结果稳定，返回前 `n` 个。

空文本返回空字典；`n <= 0` 时返回空列表。时间复杂度 O(m)，m 为词数。

## 运行方法

```bash
python3 day-10/word_frequency.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出一个示例的统计结果。
