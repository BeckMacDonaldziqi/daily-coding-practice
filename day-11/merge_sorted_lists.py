"""Day 11: 合并两个有序列表（Merge Sorted Lists）

把两个已经排好序的列表合并成一个新的有序列表。

做法：
1. merge_sorted_lists(a, b) 用双指针从头比较两个列表，
   每次取较小的那个放进结果，剩下的尾巴直接接上，
   时间复杂度 O(n + m)，不修改原列表；
2. merge_multiple(lists) 复用它，逐个把多个有序列表合并，
   空列表和空的列表组都返回 []。

重复元素会保留，例如 merge([1, 2], [2, 3]) = [1, 2, 2, 3]。
"""


def merge_sorted_lists(a, b):
    """合并两个有序列表，返回新的有序列表，原列表不变。"""
    merged = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1
    merged.extend(a[i:])
    merged.extend(b[j:])
    return merged


def merge_multiple(lists):
    """合并多个有序列表，返回一个新的有序列表。"""
    result = []
    for lst in lists:
        result = merge_sorted_lists(result, lst)
    return result


def main():
    print(f"merge_sorted_lists([1, 3, 5], [2, 4, 6]) = {merge_sorted_lists([1, 3, 5], [2, 4, 6])}")
    print(f"merge_multiple([[1, 4], [2, 3], [0, 5]]) = {merge_multiple([[1, 4], [2, 3], [0, 5]])}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert merge_sorted_lists([], []) == []
    assert merge_sorted_lists([], [1, 2]) == [1, 2]
    assert merge_sorted_lists([1, 3], []) == [1, 3]
    assert merge_sorted_lists([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    assert merge_sorted_lists([1, 2, 2], [2, 3]) == [1, 2, 2, 2, 3]
    assert merge_sorted_lists([5], [1]) == [1, 5]
    assert merge_sorted_lists([-3, 0], [-2, 1]) == [-3, -2, 0, 1]
    a, b = [1, 3], [2]
    assert merge_sorted_lists(a, b) == [1, 2, 3]
    assert (a, b) == ([1, 3], [2])
    assert merge_multiple([]) == []
    assert merge_multiple([[1, 4], [2, 3], [0, 5]]) == [0, 1, 2, 3, 4, 5]
    assert merge_multiple([[1], [1], [1]]) == [1, 1, 1]
    assert merge_multiple([[], [2], []]) == [2]
    print("All tests passed.")
    main()
