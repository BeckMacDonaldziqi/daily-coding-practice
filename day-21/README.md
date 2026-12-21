# Day 21: 二叉树最近公共祖先（Lowest Common Ancestor）

## 题目

给定二叉树和两个节点值 p、q，找它们最近的公共祖先节点值。例如层序 `[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]` 中，5 和 1 的最近公共祖先是 3，5 和 4 的是 5。

## 做法

1. `lowest_common_ancestor(root, p, q)` 用递归：当前节点就是 p 或 q 时直接返回，左右子树都有结果时当前节点是分叉点，时间复杂度 O(n)；
2. `lowest_common_ancestor_paths(root, p, q)` 先找根到 p、根到 q 的两条路径，再取最后一个相同节点，时间复杂度 O(n)。

`build_tree` 按层序列表建树（`None` 表示空节点），方便测试核对。

## 运行方法

```bash
python3 day-21/lowest_common_ancestor.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出示例树的判断结果。
