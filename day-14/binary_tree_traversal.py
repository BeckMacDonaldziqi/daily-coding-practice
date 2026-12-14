"""Day 14: 二叉树中序遍历（Binary Tree Inorder Traversal）

按「左子树 -> 根节点 -> 右子树」的顺序遍历二叉树，返回节点值列表。

做法：
1. inorder_recursive(root)：递归先遍历左子树，再访问根，最后右子树，
   时间复杂度 O(n)；
2. inorder_iterative(root)：用显式栈模拟递归，一路向左压栈，
   弹出时访问节点再转向右子树，时间复杂度 O(n)。
"""

from __future__ import annotations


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
    queue = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def inorder_recursive(root):
    """递归中序遍历，返回节点值列表。"""
    if root is None:
        return []
    return inorder_recursive(root.left) + [root.val] + inorder_recursive(root.right)


def inorder_iterative(root):
    """迭代中序遍历（显式栈），返回节点值列表。"""
    out = []
    stack = []
    cur = root
    while cur is not None or stack:
        while cur is not None:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        out.append(cur.val)
        cur = cur.right
    return out


def main():
    values = [1, None, 2, 3]
    root = build_tree(values)
    print(f"inorder_recursive({values}) = {inorder_recursive(root)}")
    print(f"inorder_iterative({values}) = {inorder_iterative(root)}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    assert inorder_recursive(build_tree([1, None, 2, 3])) == [1, 3, 2]
    assert inorder_iterative(build_tree([1, None, 2, 3])) == [1, 3, 2]
    assert inorder_recursive(build_tree([])) == []
    assert inorder_iterative(build_tree([])) == []
    assert inorder_recursive(build_tree([1])) == [1]
    assert inorder_iterative(build_tree([1])) == [1]
    assert inorder_recursive(build_tree([4, 2, 6, 1, 3, 5, 7])) == [1, 2, 3, 4, 5, 6, 7]
    assert inorder_iterative(build_tree([4, 2, 6, 1, 3, 5, 7])) == [1, 2, 3, 4, 5, 6, 7]
    assert inorder_recursive(build_tree([1, 2, None, 3])) == [3, 2, 1]
    assert inorder_iterative(build_tree([1, None, 2, None, 3])) == [1, 2, 3]
    assert inorder_recursive(build_tree([5, 3, 8, None, 4])) == [3, 4, 5, 8]
    assert inorder_iterative(build_tree([-1, -2, 0])) == [-2, -1, 0]
    print("All tests passed.")
    main()
