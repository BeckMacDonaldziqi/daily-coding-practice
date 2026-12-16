# Day 16: 二叉树最大深度（Maximum Depth of Binary Tree）

## 题目

求一棵二叉树的最大深度：从根节点到最远叶子节点路径上的节点数。空树深度为 0，只有一个根节点时深度为 1。

例如，层序表示 `[3, 9, 20, null, null, 15, 7]` 的树，最大深度是 `3`。

## 做法

1. `max_depth(root)` 用递归：深度 = 1 + max(左子树深度, 右子树深度)，时间复杂度 O(n)；
2. `max_depth_bfs(root)` 用队列按层遍历，数一共有多少层，时间复杂度 O(n)。

`build_tree` 按层序列表建树（`None` 表示空节点），方便测试。

## 运行方法

```bash
python3 day-16/max_depth.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出一棵示例树的两种最大深度结果。
