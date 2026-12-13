"""Day 13: 反转链表（Reverse Linked List）

把一个单向链表的指针方向全部反转，返回新的头节点。

做法：
1. reverse_list_iterative(head)：三指针迭代，prev / cur / nxt
   逐个把 cur.next 指回 prev，时间复杂度 O(n)，空间 O(1)；
2. reverse_list_recursive(head)：递归到链表尾作为新头，
   回溯时把下一节点的 next 指回当前节点，时间复杂度 O(n)。
"""

from __future__ import annotations


class ListNode:
    """单向链表节点。"""

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode({self.val})"


def list_to_linked(values):
    """把 Python 列表转成链表；空列表返回 None。"""
    head = None
    for val in reversed(values):
        head = ListNode(val, head)
    return head


def linked_to_list(head):
    """把链表转回 Python 列表；空链表返回 []。"""
    out = []
    while head is not None:
        out.append(head.val)
        head = head.next
    return out


def reverse_list_iterative(head):
    """迭代反转链表，返回新头节点。"""
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def reverse_list_recursive(head):
    """递归反转链表，返回新头节点。"""
    if head is None or head.next is None:
        return head
    new_head = reverse_list_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head


def main():
    values = [1, 2, 3, 4, 5]
    head = list_to_linked(values)
    print(f"reverse_list_iterative({values}) = "
          f"{linked_to_list(reverse_list_iterative(head))}")
    head = list_to_linked(values)
    print(f"reverse_list_recursive({values}) = "
          f"{linked_to_list(reverse_list_recursive(head))}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert linked_to_list(reverse_list_iterative(list_to_linked([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert linked_to_list(reverse_list_iterative(list_to_linked([1, 2, 3]))) == [3, 2, 1]
    assert linked_to_list(reverse_list_iterative(list_to_linked([1]))) == [1]
    assert linked_to_list(reverse_list_iterative(list_to_linked([]))) == []
    assert linked_to_list(reverse_list_iterative(list_to_linked([1, 2]))) == [2, 1]
    assert linked_to_list(reverse_list_recursive(list_to_linked([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert linked_to_list(reverse_list_recursive(list_to_linked([1]))) == [1]
    assert linked_to_list(reverse_list_recursive(list_to_linked([]))) == []
    assert linked_to_list(reverse_list_recursive(list_to_linked([7, 8]))) == [8, 7]
    assert linked_to_list(reverse_list_iterative(
        reverse_list_iterative(list_to_linked([1, 2, 3])))) == [1, 2, 3]
    assert linked_to_list(reverse_list_recursive(
        reverse_list_recursive(list_to_linked([4, 5, 6, 7])))) == [4, 5, 6, 7]
    assert linked_to_list(reverse_list_iterative(list_to_linked([-1, 0, 3]))) == [3, 0, -1]
    print("All tests passed.")
    main()
