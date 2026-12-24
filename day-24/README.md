# Day 24: 岛屿数量（Number of Islands）

## 题目

给定由 `'1'`（陆地）和 `'0'`（水）组成的二维网格，求岛屿数量，岛屿由上下左右相邻的陆地连通而成。

## 做法

1. `num_islands(grid)` 遍历格子，遇到未访问陆地计数 +1，再用 DFS 标记整座岛；
2. `num_islands_bfs(grid)` 同样遍历，改用队列 BFS 扩散。两者时间复杂度均为 O(m × n)，且不修改原网格。

## 运行方法

```bash
python3 day-24/number_of_islands.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出示例结果。
