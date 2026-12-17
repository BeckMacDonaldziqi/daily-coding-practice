# Day 17: 翻转二叉树（Invert Binary Tree）

## 题目

把一棵二叉树左右镜像翻转：每个节点的左、右子节点互换。

例如，层序表示 `[4, 2, 7, 1, 3, 6, 9]` 的树，翻转后是 `[4, 7, 2, 9, 6, 3, 1]`。

## 做法

1. `invert_tree(root)` 用递归：先翻转左右子树，再交换左右子节点，时间复杂度 O(n)；
2. `invert_tree_bfs(root)` 用队列逐个节点交换左右子节点，时间复杂度 O(n)。

`build_tree` 按层序列表建树（`None` 表示空节点），`level_order` 把树转回层序列表，方便测试核对。

## 运行方法

```bash
python3 day-17/invert_tree.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出一棵示例树翻转前后的层序结果。
