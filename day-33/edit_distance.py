"""Day 33: 编辑距离（Edit Distance）

把 word1 变成 word2 最少需要几次插入、删除、替换操作。
例如 "horse" -> "ros" 需要 3 次。

做法：
1. min_distance：二维动态规划，dp[i][j] 为前缀的编辑距离；
2. min_distance_memo：递归加记忆化，对照验证。
"""

from __future__ import annotations

from functools import lru_cache


def min_distance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[m][n]


def min_distance_memo(word1, word2):
    @lru_cache(maxsize=None)
    def solve(i, j):
        if i == 0:
            return j
        if j == 0:
            return i
        if word1[i - 1] == word2[j - 1]:
            return solve(i - 1, j - 1)
        return 1 + min(solve(i - 1, j), solve(i, j - 1), solve(i - 1, j - 1))

    return solve(len(word1), len(word2))


def main():
    print(f'min_distance("horse", "ros") = {min_distance("horse", "ros")}')


if __name__ == "__main__":
    for fn in (min_distance, min_distance_memo):
        assert fn("horse", "ros") == 3
        assert fn("intention", "execution") == 5
        assert fn("", "") == 0
        assert fn("a", "") == 1
        assert fn("", "abc") == 3
        assert fn("kitten", "sitting") == 3
    print("All tests passed.")
    main()
