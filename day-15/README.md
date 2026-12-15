# Day 15: 二叉树层序遍历（Binary Tree Level Order Traversal）

## 题目

按层从上到下、每层从左到右遍历一棵二叉树，返回每层节点值组成的列表。

例如，层序表示 `[3, 9, 20, null, null, 15, 7]` 的树，层序遍历结果是 `[[3], [9, 20], [15, 7]]`。空树结果为空列表。

## 做法

1. `level_order(root)` 用队列做 BFS：每轮先记下当前队列长度，只弹出这一层的节点，子节点入队留到下一层，时间复杂度 O(n)；
2. `level_order_recursive(root)` 用 DFS 带深度：把节点值追加到对应深度的列表里，时间复杂度 O(n)。

`build_tree` 按层序列表建树（`None` 表示空节点），方便测试。

## 运行方法

```bash
python3 day-15/level_order_traversal.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出一棵示例树的两种层序遍历结果。
