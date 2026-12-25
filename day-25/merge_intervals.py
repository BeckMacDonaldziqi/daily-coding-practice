"""Day 25: 合并区间（Merge Intervals）

给定若干区间 [start, end]，合并所有重叠区间。
例如 [[1,3],[2,6],[8,10],[15,18]] 合并为 [[1,6],[8,10],[15,18]]。

做法：
1. merge(intervals)：按 start 排序后线性扫描，
   与当前区间重叠就延长 end，否则新开一个，
   时间复杂度 O(n log n)；
2. merge_bruteforce(intervals)：反复两两合并直到不再变化，
   时间复杂度 O(n^2)，用来对照验证。
"""

from __future__ import annotations


def merge(intervals):
    """排序 + 线性扫描。"""
    if not intervals:
        return []
    ordered = sorted([list(x) for x in intervals])
    result = [ordered[0]]
    for start, end in ordered[1:]:
        if start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result


def merge_bruteforce(intervals):
    """反复合并任意一对重叠区间，直到稳定。"""
    result = sorted([list(x) for x in intervals])
    changed = True
    while changed:
        changed = False
        for i in range(len(result)):
            for j in range(i + 1, len(result)):
                a, b = result[i], result[j]
                if a[0] <= b[1] and b[0] <= a[1]:
                    result[i] = [min(a[0], b[0]), max(a[1], b[1])]
                    del result[j]
                    changed = True
                    break
            if changed:
                break
    return sorted(result)


def main():
    data = [[1, 3], [2, 6], [8, 10], [15, 18]]
    print(f"merge({data}) = {merge(data)}")
    print(f"merge_bruteforce({data}) = {merge_bruteforce(data)}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge_bruteforce([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge([]) == []
    assert merge_bruteforce([[1, 4]]) == [[1, 4]]
    assert merge([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge_bruteforce([[1, 4], [0, 4]]) == [[0, 4]]
    assert merge([[1, 4], [2, 3]]) == [[1, 4]]
    assert merge_bruteforce([[5, 7], [1, 2]]) == [[1, 2], [5, 7]]
    assert merge([[1, 10], [2, 3], [4, 5], [6, 7]]) == [[1, 10]]
    assert merge_bruteforce([[1, 2], [3, 4], [5, 6]]) == [[1, 2], [3, 4], [5, 6]]
    assert merge([[2, 3], [1, 2], [3, 4]]) == [[1, 4]]
    assert merge_bruteforce([[1, 3], [2, 6], [8, 10], [15, 18], [9, 12]]) == [[1, 6], [8, 12], [15, 18]]
    print("All tests passed.")
    main()
