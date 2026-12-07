"""Day 7: 变位词判断（anagram check）

判断两个字符串是不是彼此的变位词：字母相同、个数相同，只是顺序不同。

做法：
1. 先比长度，长度不同直接不是变位词；
2. 用 collections.Counter 分别统计两个字符串里每个字母出现的次数；
3. 两份统计结果相等，就是变位词。

默认忽略大小写和空格（"Listen" 和 "Silent" 算变位词）。
"""

from collections import Counter


def is_anagram(a, b):
    """两个字符串是不是变位词。忽略大小写和空格。"""
    a = a.replace(" ", "").lower()
    b = b.replace(" ", "").lower()
    if len(a) != len(b):
        return False
    return Counter(a) == Counter(b)


def main():
    samples = [
        ("listen", "silent"),
        ("hello", "world"),
        ("Astronomer", "Moon starer"),
        ("abc", "ab"),
    ]
    for a, b in samples:
        print(f"{a!r} vs {b!r} -> {is_anagram(a, b)}")


if __name__ == "__main__":
    # 自测
    assert is_anagram("listen", "silent") is True
    assert is_anagram("evil", "vile") is True
    assert is_anagram("Astronomer", "Moon starer") is True
    assert is_anagram("a", "a") is True
    assert is_anagram("", "") is True
    assert is_anagram("hello", "world") is False
    assert is_anagram("abc", "ab") is False
    assert is_anagram("aabb", "abab") is True
    assert is_anagram("aabb", "abbb") is False
    assert is_anagram("Dormitory", "dirty room") is True
    assert is_anagram("rat", "tar") is True
    assert is_anagram("rat", "car") is False
    print("All tests passed.")
    main()
