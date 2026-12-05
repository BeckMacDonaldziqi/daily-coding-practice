"""Day 5: bubble sort（冒泡排序）

把一个整数列表按从小到大排序。

做法：
1. 反复比较相邻元素，把大的往后换；
2. 每一轮把最大的沉到末尾；
3. 某一轮没有发生交换，说明已经排好，提前结束。
"""


def bubble_sort(nums):
    """返回 nums 从小到大排好的新列表（不改原列表）。"""
    arr = list(nums)
    n = len(arr)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:
            break
    return arr


def main():
    samples = [[5, 2, 9, 1, 7], [3, 3, 1, 2], [], [1], [9, 8, 7, 6]]
    for sample in samples:
        print(f"{sample} -> {bubble_sort(sample)}")


if __name__ == "__main__":
    # 自测
    assert bubble_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert bubble_sort([3, 3, 1, 2]) == [1, 2, 3, 3]
    assert bubble_sort([]) == []
    assert bubble_sort([1]) == [1]
    assert bubble_sort([9, 8, 7, 6]) == [6, 7, 8, 9]
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([2, 1]) == [1, 2]
    assert bubble_sort([-3, 0, -1, 5]) == [-3, -1, 0, 5]
    assert bubble_sort([5, 5, 5]) == [5, 5, 5]
    assert bubble_sort([10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert bubble_sort([42]) == [42]
    assert bubble_sort([1, 3, 2, 3, 1]) == [1, 1, 2, 3, 3]
    print("All tests passed.")
    main()
