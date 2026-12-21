"""Day 21: 二叉树最近公共祖先（Lowest Common Ancestor）

给定二叉树和两个节点值 p、q，找它们最近的公共祖先节点值。
例如层序 [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4] 中，
5 和 1 的最近公共祖先是 3，5 和 4 的是 5。

做法：
1. lowest_common_ancestor(root, p, q)：递归，若当前节点就是
   p 或 q 直接返回它；左右子树各找一次，两边都有结果说明
   当前节点是分叉点，时间复杂度 O(n)；
2. lowest_common_ancestor_paths(root, p, q)：先用栈分别找
   根到 p、根到 q 的路径，再取两条路径最后一个相同节点，
   时间复杂度 O(n)。
"""

from __future__ import annotations

from collections import deque


class TreeNode:
    """二叉树节点。"""

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.val})"


def build_tree(values):
    """按层序列表建树，None 表示空节点；空列表返回 None。"""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def _lca_node(root, p, q):
    if root is None or root.val == p or root.val == q:
        return root
    left = _lca_node(root.left, p, q)
    right = _lca_node(root.right, p, q)
    if left is not None and right is not None:
        return root
    return left if left is not None else right


def lowest_common_ancestor(root, p, q):
    """递归：返回最近公共祖先的节点值，找不到返回 None。"""
    node = _lca_node(root, p, q)
    return node.val if node is not None else None


def _path_to(root, target):
    if root is None:
        return None
    stack = [(root, [root.val])]
    while stack:
        node, path = stack.pop()
        if node.val == target:
            return path
        if node.right is not None:
            stack.append((node.right, path + [node.right.val]))
        if node.left is not None:
            stack.append((node.left, path + [node.left.val]))
    return None


def lowest_common_ancestor_paths(root, p, q):
    """路径法：两条根路径最后一个相同节点即最近公共祖先。"""
    path_p = _path_to(root, p)
    path_q = _path_to(root, q)
    if path_p is None or path_q is None:
        return None
    answer = None
    for a, b in zip(path_p, path_q):
        if a != b:
            break
        answer = a
    return answer


EXAMPLE = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]


def main():
    root = build_tree(EXAMPLE)
    print(f"lowest_common_ancestor({EXAMPLE}, 5, 1) = {lowest_common_ancestor(root, 5, 1)}")
    print(f"lowest_common_ancestor_paths({EXAMPLE}, 5, 4) = {lowest_common_ancestor_paths(root, 5, 4)}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert lowest_common_ancestor(build_tree(EXAMPLE), 5, 1) == 3
    assert lowest_common_ancestor_paths(build_tree(EXAMPLE), 5, 1) == 3
    assert lowest_common_ancestor(build_tree(EXAMPLE), 5, 4) == 5
    assert lowest_common_ancestor_paths(build_tree(EXAMPLE), 5, 4) == 5
    assert lowest_common_ancestor(build_tree(EXAMPLE), 6, 4) == 5
    assert lowest_common_ancestor_paths(build_tree(EXAMPLE), 7, 4) == 2
    assert lowest_common_ancestor(build_tree(EXAMPLE), 0, 8) == 1
    assert lowest_common_ancestor_paths(build_tree(EXAMPLE), 6, 8) == 3
    assert lowest_common_ancestor(build_tree([1]), 1, 1) == 1
    assert lowest_common_ancestor_paths(build_tree([1, 2]), 1, 2) == 1
    assert lowest_common_ancestor(build_tree([]), 1, 2) is None
    assert lowest_common_ancestor_paths(build_tree(EXAMPLE), 5, 99) is None
    print("All tests passed.")
    main()
