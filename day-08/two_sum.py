"""Day 8: 两数之和（two sum）

在一个整数列表里，找出两个数，使它们的和等于给定的目标值，
返回这两个数的下标。题目保证恰好有一组解，且同一个元素不能用两次。

做法：
1. 用一个字典记录已经看过的数和它的下标；
2. 每看到一个数 x，就查目标值减去 x（即 target - x）是否已经在字典里；
3. 在，就找到了这组下标；不在，就把 x 和它的下标存进字典，继续往后找。

只遍历一次，时间复杂度 O(n)，空间复杂度 O(n)。
"""


def two_sum(nums, target):
    """返回和为 target 的两个数的下标 [i, j]。保证恰好有一组解。"""
    seen = {}
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i
    raise ValueError("no solution")


def main():
    samples = [
        ([2, 7, 11, 15], 9),
        ([3, 2, 4], 6),
        ([3, 3], 6),
        ([-1, -2, -3, -4, -5], -8),
    ]
    for nums, target in samples:
        print(f"{nums} target={target} -> {two_sum(nums, target)}")


if __name__ == "__main__":
    # 自测
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([1, 2, 3, 4, 5], 9) == [3, 4]
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]
    assert two_sum([0, 4, 3, 0], 0) == [0, 3]
    try:
        two_sum([1, 2, 3], 100)
    except ValueError:
        pass
    else:
        raise AssertionError("无解时应抛 ValueError")
    assert two_sum([10, 20, 30, 40], 70) == [2, 3]
    assert two_sum([1, 1, 1, 1], 2) == [0, 1]
    assert two_sum([-3, 4, 3, 90], 0) == [0, 2]
    assert two_sum([1000000, 2, 3], 1000002) == [0, 1]
    print("All tests passed.")
    main()
