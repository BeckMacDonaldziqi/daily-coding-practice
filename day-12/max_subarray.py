"""Day 12: 最大子数组和（Maximum Subarray Sum）

求一个整数列表里连续子数组的最大和。

做法：
1. max_subarray_sum(nums) 用 Kadane 算法：从左到右维护
   以当前位置结尾的最大和 cur，每步取 max(x, cur + x)，
   再用 best 记录全局最大值，时间复杂度 O(n)；
2. max_subarray(nums) 在同一遍扫描里顺带记录最优子数组的
   起止下标，返回 (最大和, 起始下标, 结束下标)。

空列表的最大和定义为 0，起止下标为 (-1, -1)；全是负数时
返回其中最大的那个数（单个元素构成的子数组）。
"""


def max_subarray_sum(nums):
    """返回连续子数组的最大和；空列表返回 0。"""
    if not nums:
        return 0
    best = cur = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best


def max_subarray(nums):
    """返回 (最大和, 起始下标, 结束下标)；空列表返回 (0, -1, -1)。"""
    if not nums:
        return (0, -1, -1)
    best = cur = nums[0]
    best_start = best_end = cur_start = 0
    for i, x in enumerate(nums[1:], start=1):
        if x > cur + x:
            cur = x
            cur_start = i
        else:
            cur += x
        if cur > best:
            best = cur
            best_start = cur_start
            best_end = i
    return (best, best_start, best_end)


def main():
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print(f"max_subarray_sum({nums}) = {max_subarray_sum(nums)}")
    print(f"max_subarray({nums}) = {max_subarray(nums)}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray_sum([-1, -2, -3]) == -1
    assert max_subarray_sum([5]) == 5
    assert max_subarray_sum([]) == 0
    assert max_subarray_sum([1, 2, 3]) == 6
    assert max_subarray_sum([-2, -1]) == -1
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == (6, 3, 6)
    assert max_subarray([-1, -2, -3]) == (-1, 0, 0)
    assert max_subarray([5]) == (5, 0, 0)
    assert max_subarray([]) == (0, -1, -1)
    assert max_subarray([1, 2, 3]) == (6, 0, 2)
    assert max_subarray([-2, 1]) == (1, 1, 1)
    print("All tests passed.")
    main()
