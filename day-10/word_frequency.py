"""Day 10: 词频统计（Word Frequency）

统计一段文本里每个词出现的次数。

做法：
1. 先把文本转小写，再去掉标点，只留字母、数字和空格；
2. 按空白切分得到词列表，用字典逐个计数；
3. most_common(n) 按次数从高到低返回前 n 个词，
   次数相同时按词的字典序排，保证结果稳定。

空文本返回空字典；n 小于等于 0 时 most_common 返回空列表。
"""


import re
from collections import Counter


def word_frequency(text):
    """返回 {词: 次数}，例如 word_frequency("a b a") = {"a": 2, "b": 1}。"""
    words = re.findall(r"[a-z0-9]+", text.lower())
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq


def most_common(text, n=3):
    """返回出现次数最多的前 n 个 (词, 次数)，次数相同时按词排序。"""
    freq = word_frequency(text)
    ranked = sorted(freq.items(), key=lambda item: (-item[1], item[0]))
    if n <= 0:
        return []
    return ranked[:n]


def main():
    text = "The cat sat on the mat, the cat slept."
    print(f"word_frequency: {word_frequency(text)}")
    print(f"most_common(3): {most_common(text, 3)}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert word_frequency("") == {}
    assert word_frequency("hello") == {"hello": 1}
    assert word_frequency("a b a") == {"a": 2, "b": 1}
    assert word_frequency("Hello hello HELLO") == {"hello": 3}
    assert word_frequency("cat, cat! dog?") == {"cat": 2, "dog": 1}
    assert word_frequency("one 1 two 2 one") == {"one": 2, "1": 1, "two": 1, "2": 1}
    assert word_frequency("a-b a_b") == {"a": 2, "b": 2}
    assert most_common("a b a c b a", 1) == [("a", 3)]
    assert most_common("a b a c b a", 2) == [("a", 3), ("b", 2)]
    assert most_common("b a c", 3) == [("a", 1), ("b", 1), ("c", 1)]
    assert most_common("", 3) == []
    assert most_common("a a b", 0) == []
    print("All tests passed.")
    main()
