# Day 13: 反转链表（Reverse Linked List）

## 题目

把一个单向链表的指针方向全部反转，返回新的头节点。

例如，`1 -> 2 -> 3 -> 4 -> 5` 反转后是 `5 -> 4 -> 3 -> 2 -> 1`。

## 做法

1. `reverse_list_iterative(head)` 用三指针迭代：`prev` / `cur` / `nxt`，逐个把 `cur.next` 指回 `prev`，时间复杂度 O(n)，额外空间 O(1)；
2. `reverse_list_recursive(head)` 用递归：先递归到链表尾作为新头，回溯时把下一节点的 `next` 指回当前节点，时间复杂度 O(n)。

`list_to_linked` / `linked_to_list` 是链表与 Python 列表互转的辅助函数，方便测试。空链表反转后仍为空，单个节点反转后不变。

## 运行方法

```bash
python3 day-13/reverse_linked_list.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出一个示例链表的两种反转结果。
