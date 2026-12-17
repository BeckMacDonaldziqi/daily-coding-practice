"""Day 17: 翻转二叉树（Invert Binary Tree）

把一棵二叉树左右镜像翻转：每个节点的左、右子节点互换。
例如层序 [4, 2, 7, 1, 3, 6, 9] 翻转后是 [4, 7, 2, 9, 6, 3, 1]。

做法：
1. invert_tree(root)：递归，先翻转左右子树，再交换左右子节点，
   时间复杂度 O(n)；
2. invert_tree_bfs(root)：用队列逐个节点交换左右子节点，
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


def level_order(root):
    """把树转回层序列表（末尾的 None 去掉），方便核对结果。"""
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            result.append(None)
            continue
        result.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while result and result[-1] is None:
        result.pop()
    return result


def invert_tree(root):
    """递归翻转：交换左右子节点，并对子树做同样的事。"""
    if root is None:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


def invert_tree_bfs(root):
    """队列 BFS 翻转：逐个节点交换左右子节点，结果与 invert_tree 相同。"""
    if root is None:
        return None
    queue = deque([root])
    while queue:
        node = queue.popleft()
        node.left, node.right = node.right, node.left
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return root


def main():
    values = [4, 2, 7, 1, 3, 6, 9]
    print(f"invert_tree({values}) = {level_order(invert_tree(build_tree(values)))}")
    print(f"invert_tree_bfs({values}) = {level_order(invert_tree_bfs(build_tree(values)))}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert level_order(invert_tree(build_tree([4, 2, 7, 1, 3, 6, 9]))) == [4, 7, 2, 9, 6, 3, 1]
    assert level_order(invert_tree_bfs(build_tree([4, 2, 7, 1, 3, 6, 9]))) == [4, 7, 2, 9, 6, 3, 1]
    assert level_order(invert_tree(build_tree([]))) == []
    assert level_order(invert_tree_bfs(build_tree([]))) == []
    assert level_order(invert_tree(build_tree([1]))) == [1]
    assert level_order(invert_tree_bfs(build_tree([1]))) == [1]
    assert level_order(invert_tree(build_tree([2, 1, 3]))) == [2, 3, 1]
    assert level_order(invert_tree_bfs(build_tree([2, 1, 3]))) == [2, 3, 1]
    assert level_order(invert_tree(build_tree([1, 2]))) == [1, None, 2]
    assert level_order(invert_tree_bfs(build_tree([1, None, 2]))) == [1, 2]
    assert level_order(invert_tree(build_tree([5, 3, 8, None, 4]))) == [5, 8, 3, None, None, 4]
    assert level_order(invert_tree_bfs(build_tree([1, 2, 3, 4, None, None, 5]))) == [1, 3, 2, 5, None, None, 4]
    print("All tests passed.")
    main()
