"""Day 15: 二叉树层序遍历（Binary Tree Level Order Traversal）

按层从上到下、每层从左到右遍历二叉树，返回每层节点值组成的列表。

做法：
1. level_order(root)：用队列做 BFS，每轮先记下当前队列长度，
   只弹出这一层的节点，子节点入队留到下一层，时间复杂度 O(n)；
2. level_order_recursive(root)：DFS 时带上深度，
   把节点值追加到对应深度的列表里，时间复杂度 O(n)。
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


def level_order(root):
    """队列 BFS 层序遍历，返回 [[第0层], [第1层], ...]。"""
    if root is None:
        return []
    out = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        out.append(level)
    return out


def level_order_recursive(root):
    """递归 DFS 带深度，返回与 level_order 相同的结果。"""
    out = []

    def dfs(node, depth):
        if node is None:
            return
        if depth == len(out):
            out.append([])
        out[depth].append(node.val)
        dfs(node.left, depth + 1)
        dfs(node.right, depth + 1)

    dfs(root, 0)
    return out


def main():
    values = [3, 9, 20, None, None, 15, 7]
    root = build_tree(values)
    print(f"level_order({values}) = {level_order(root)}")
    print(f"level_order_recursive({values}) = {level_order_recursive(root)}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert level_order(build_tree([3, 9, 20, None, None, 15, 7])) == [[3], [9, 20], [15, 7]]
    assert level_order_recursive(build_tree([3, 9, 20, None, None, 15, 7])) == [[3], [9, 20], [15, 7]]
    assert level_order(build_tree([])) == []
    assert level_order_recursive(build_tree([])) == []
    assert level_order(build_tree([1])) == [[1]]
    assert level_order_recursive(build_tree([1])) == [[1]]
    assert level_order(build_tree([4, 2, 6, 1, 3, 5, 7])) == [[4], [2, 6], [1, 3, 5, 7]]
    assert level_order_recursive(build_tree([4, 2, 6, 1, 3, 5, 7])) == [[4], [2, 6], [1, 3, 5, 7]]
    assert level_order(build_tree([1, 2, None, 3])) == [[1], [2], [3]]
    assert level_order_recursive(build_tree([1, None, 2, None, 3])) == [[1], [2], [3]]
    assert level_order(build_tree([5, 3, 8, None, 4])) == [[5], [3, 8], [4]]
    assert level_order_recursive(build_tree([-1, -2, 0])) == [[-1], [-2, 0]]
    print("All tests passed.")
    main()
