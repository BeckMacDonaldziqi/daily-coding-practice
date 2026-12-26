"""Day 26: 每日温度（Daily Temperatures）

给定每日温度 temperatures，对每一天求还要等几天才会出现
更高温度；之后没有更高温度则为 0。
例如 [73,74,75,71,69,72,76,73] 的答案是 [1,1,4,2,1,1,0,0]。

做法：
1. daily_temperatures(temps)：单调递减栈保存下标，
   遇到更高温度就弹出并计算天数差，时间复杂度 O(n)；
2. daily_temperatures_bruteforce(temps)：逐日向后扫描，
   时间复杂度 O(n^2)，用来对照验证。
"""

from __future__ import annotations


def daily_temperatures(temps):
    """单调栈：栈内温度保持递减。"""
    result = [0] * len(temps)
    stack = []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            result[j] = i - j
        stack.append(i)
    return result


def daily_temperatures_bruteforce(temps):
    """逐日向后找第一个更高温度。"""
    result = []
    for i, t in enumerate(temps):
        wait = 0
        for j in range(i + 1, len(temps)):
            if temps[j] > t:
                wait = j - i
                break
        result.append(wait)
    return result


def main():
    data = [73, 74, 75, 71, 69, 72, 76, 73]
    print(f"daily_temperatures({data}) = {daily_temperatures(data)}")
    print(f"daily_temperatures_bruteforce({data}) = {daily_temperatures_bruteforce(data)}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures_bruteforce([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([]) == []
    assert daily_temperatures_bruteforce([30]) == [0]
    assert daily_temperatures([30, 40, 50]) == [1, 1, 0]
    assert daily_temperatures_bruteforce([50, 40, 30]) == [0, 0, 0]
    assert daily_temperatures([30, 30, 30]) == [0, 0, 0]
    assert daily_temperatures_bruteforce([30, 60, 90]) == [1, 1, 0]
    assert daily_temperatures([89, 62, 70, 58, 47, 47, 46, 76, 100, 70]) == [8, 1, 5, 4, 3, 2, 1, 1, 0, 0]
    assert daily_temperatures_bruteforce([34, 80, 80, 34, 34, 80, 80, 80, 80, 34]) == [1, 0, 0, 2, 1, 0, 0, 0, 0, 0]
    assert daily_temperatures([1, 2, 1, 2]) == [1, 0, 1, 0]
    assert daily_temperatures_bruteforce([5, 4, 3, 2, 1, 6]) == [5, 4, 3, 2, 1, 0]
    print("All tests passed.")
    main()
