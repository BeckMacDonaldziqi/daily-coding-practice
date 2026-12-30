"""Day 30: 接雨水（Trapping Rain Water）

给定 n 个非负整数表示每个宽度为 1 的柱子的高度，计算下雨之后
能接多少雨水。例如 [0,1,0,2,1,0,1,3,2,1,2,1] 的答案是 6。

做法：
1. trap(height)：双指针从两端向中间走，维护左右最高柱，
   较低一侧的水位由该侧最高柱决定，时间复杂度 O(n)、空间 O(1)；
2. trap_bruteforce(height)：对每根柱子分别求左右最高柱，
   水量 = min(左最高, 右最高) - 自身高度，时间复杂度 O(n^2)，
   用来对照验证。
"""

from __future__ import annotations


def trap(height):
    """双指针：先处理较低一侧。"""
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water


def trap_bruteforce(height):
    """逐柱计算左右最高柱。"""
    water = 0
    for i, h in enumerate(height):
        left_max = max(height[: i + 1])
        right_max = max(height[i:])
        water += min(left_max, right_max) - h
    return water


def main():
    data = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    print(f"trap({data}) = {trap(data)}")
    print(f"trap_bruteforce({data}) = {trap_bruteforce(data)}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap_bruteforce([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap([]) == 0
    assert trap_bruteforce([1]) == 0
    assert trap([4, 2, 0, 3, 2, 5]) == 9
    assert trap_bruteforce([4, 2, 0, 3, 2, 5]) == 9
    assert trap([1, 2, 3, 4]) == 0
    assert trap_bruteforce([4, 3, 2, 1]) == 0
    assert trap([3, 0, 3]) == 3
    assert trap_bruteforce([2, 0, 2]) == 2
    assert trap([5, 4, 1, 2]) == 1
    assert trap_bruteforce([0, 2, 0, 2, 0]) == 2
    print("All tests passed.")
    main()
