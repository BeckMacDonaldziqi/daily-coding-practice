"""Day 29: 三数之和（3Sum）

给定整数数组 nums，找出所有和为 0 且不重复的三元组。
例如 [-1, 0, 1, 2, -1, -4] 的答案是 [[-1, -1, 2], [-1, 0, 1]]。

做法：
1. three_sum(nums)：先排序，固定第一个数，再用双指针找另外两个，
   跳过重复值去重，时间复杂度 O(n^2)；
2. three_sum_bruteforce(nums)：三重循环枚举所有组合，用集合去重，
   时间复杂度 O(n^3)，用来对照验证。
"""

from __future__ import annotations


def three_sum(nums):
    """排序 + 双指针，结果按字典序返回。"""
    nums = sorted(nums)
    result = []
    n = len(nums)
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        left, right = i + 1, n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1
    return result


def three_sum_bruteforce(nums):
    """枚举所有三元组合，集合去重后排序返回。"""
    found = set()
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if nums[i] + nums[j] + nums[k] == 0:
                    found.add(tuple(sorted((nums[i], nums[j], nums[k]))))
    return [list(t) for t in sorted(found)]


def main():
    data = [-1, 0, 1, 2, -1, -4]
    print(f"three_sum({data}) = {three_sum(data)}")
    print(f"three_sum_bruteforce({data}) = {three_sum_bruteforce(data)}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum_bruteforce([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([]) == []
    assert three_sum_bruteforce([0]) == []
    assert three_sum([0, 0, 0]) == [[0, 0, 0]]
    assert three_sum_bruteforce([0, 0, 0, 0]) == [[0, 0, 0]]
    assert three_sum([1, 2, 3]) == []
    assert three_sum_bruteforce([-2, 0, 1, 1, 2]) == [[-2, 0, 2], [-2, 1, 1]]
    assert three_sum([-2, 0, 1, 1, 2]) == [[-2, 0, 2], [-2, 1, 1]]
    assert three_sum_bruteforce([3, -2, -1, 0, 1, 2]) == [[-2, -1, 3], [-2, 0, 2], [-1, 0, 1]]
    assert three_sum([-1, -1, -1, 2, 2]) == [[-1, -1, 2]]
    assert three_sum_bruteforce([5, -5, 0, 5, -5]) == [[-5, 0, 5]]
    print("All tests passed.")
    main()
