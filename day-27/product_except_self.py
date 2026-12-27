"""Day 27: 除自身以外数组的乘积（Product of Array Except Self）

给定整数数组 nums，返回数组 answer，其中 answer[i] 等于
nums 中除 nums[i] 之外其余各元素的乘积。
例如 [1,2,3,4] 的答案是 [24,12,8,6]。

做法：
1. product_except_self(nums)：先算每个位置左侧所有元素的乘积，
   再从右往左乘上右侧乘积，不用除法，时间复杂度 O(n)；
2. product_except_self_bruteforce(nums)：逐个位置把其余元素
   全部乘一遍，时间复杂度 O(n^2)，用来对照验证。
"""

from __future__ import annotations


def product_except_self(nums):
    """前缀乘积 + 后缀乘积，不用除法。"""
    result = [1] * len(nums)
    prefix = 1
    for i, x in enumerate(nums):
        result[i] = prefix
        prefix *= x
    suffix = 1
    for i in range(len(nums) - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]
    return result


def product_except_self_bruteforce(nums):
    """逐个位置乘其余所有元素。"""
    result = []
    for i in range(len(nums)):
        prod = 1
        for j, x in enumerate(nums):
            if j != i:
                prod *= x
        result.append(prod)
    return result


def main():
    data = [1, 2, 3, 4]
    print(f"product_except_self({data}) = {product_except_self(data)}")
    print(f"product_except_self_bruteforce({data}) = {product_except_self_bruteforce(data)}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self_bruteforce([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([]) == []
    assert product_except_self_bruteforce([5]) == [1]
    assert product_except_self([2, 3]) == [3, 2]
    assert product_except_self_bruteforce([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    assert product_except_self([0, 0]) == [0, 0]
    assert product_except_self_bruteforce([0, 4, 0]) == [0, 0, 0]
    assert product_except_self([-2, -3, -4]) == [12, 8, 6]
    assert product_except_self_bruteforce([1, 1, 1, 1]) == [1, 1, 1, 1]
    assert product_except_self([2, 2, 2, 2]) == [8, 8, 8, 8]
    assert product_except_self_bruteforce([10, -5, 2]) == [-10, 20, -50]
    print("All tests passed.")
    main()
