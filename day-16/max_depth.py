"""Day 16: 二叉树最大深度（Maximum Depth of Binary Tree）

求一棵二叉树的最大深度：从根节点到最远叶子节点路径上的节点数。
空树深度为 0，只有一个根节点时深度为 1。

做法：
1. max_depth(root)：递归，深度 = 1 + max(左子树深度, 右子树深度)，
   时间复杂度 O(n)；
2. max_depth_bfs(root)：用队列按层遍历，数一共有多少层，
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


def max_depth(root):
    """递归求最大深度：1 + 左右子树深度较大者。"""
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def max_depth_bfs(root):
    """队列 BFS 按层数层数，结果与 max_depth 相同。"""
    if root is None:
        return 0
    depth = 0
    queue = deque([root])
    while queue:
        depth += 1
        for _ in range(len(queue)):
            node = queue.popleft()
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
    return depth


def main():
    values = [3, 9, 20, None, None, 15, 7]
    root = build_tree(values)
    print(f"max_depth({values}) = {max_depth(root)}")
    print(f"max_depth_bfs({values}) = {max_depth_bfs(root)}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert max_depth(build_tree([3, 9, 20, None, None, 15, 7])) == 3
    assert max_depth_bfs(build_tree([3, 9, 20, None, None, 15, 7])) == 3
    assert max_depth(build_tree([])) == 0
    assert max_depth_bfs(build_tree([])) == 0
    assert max_depth(build_tree([1])) == 1
    assert max_depth_bfs(build_tree([1])) == 1
    assert max_depth(build_tree([4, 2, 6, 1, 3, 5, 7])) == 3
    assert max_depth_bfs(build_tree([4, 2, 6, 1, 3, 5, 7])) == 3
    assert max_depth(build_tree([1, 2, None, 3])) == 3
    assert max_depth_bfs(build_tree([1, None, 2, None, 3])) == 3
    assert max_depth(build_tree([5, 3, 8, None, 4])) == 3
    assert max_depth_bfs(build_tree([1, 2, 3, 4, None, None, None, 5])) == 4
    print("All tests passed.")
    main()
