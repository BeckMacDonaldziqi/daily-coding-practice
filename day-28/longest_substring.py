"""Day 28: 无重复字符的最长子串（Longest Substring Without Repeating Characters）

给定字符串 s，找出其中不含重复字符的最长子串的长度。
例如 "abcabcbb" 的答案是 3（"abc"），"bbbbb" 的答案是 1。

做法：
1. length_of_longest_substring(s)：滑动窗口 + 哈希表记录每个字符
   最近出现的位置，遇到重复就把左边界跳到重复位置之后，
   时间复杂度 O(n)；
2. length_of_longest_substring_bruteforce(s)：枚举所有子串逐个
   检查是否有重复，时间复杂度 O(n^3)，用来对照验证。
"""

from __future__ import annotations


def length_of_longest_substring(s):
    """滑动窗口：窗口内始终无重复字符。"""
    last_seen = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


def length_of_longest_substring_bruteforce(s):
    """枚举每个起点，向右扩展到出现重复为止。"""
    best = 0
    for i in range(len(s)):
        seen = set()
        for j in range(i, len(s)):
            if s[j] in seen:
                break
            seen.add(s[j])
            best = max(best, j - i + 1)
    return best


def main():
    data = "abcabcbb"
    print(f"length_of_longest_substring({data!r}) = {length_of_longest_substring(data)}")
    print(f"length_of_longest_substring_bruteforce({data!r}) = {length_of_longest_substring_bruteforce(data)}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring_bruteforce("abcabcbb") == 3
    assert length_of_longest_substring("") == 0
    assert length_of_longest_substring_bruteforce("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3
    assert length_of_longest_substring_bruteforce("pwwkew") == 3
    assert length_of_longest_substring("a") == 1
    assert length_of_longest_substring_bruteforce("abcdef") == 6
    assert length_of_longest_substring("abba") == 2
    assert length_of_longest_substring_bruteforce("dvdf") == 3
    assert length_of_longest_substring("tmmzuxt") == 5
    assert length_of_longest_substring_bruteforce("aab") == 2
    print("All tests passed.")
    main()
