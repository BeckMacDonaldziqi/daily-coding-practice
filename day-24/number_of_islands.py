"""Day 24: 岛屿数量（Number of Islands）

给定由 '1'（陆地）和 '0'（水）组成的二维网格，求岛屿数量，
岛屿由相邻（上下左右）的陆地连通而成。
例如网格 [[1,1,0],[0,1,0],[0,0,1]] 有 2 座岛。

做法：
1. num_islands(grid)：遍历每个格子，遇到未访问陆地就计数 +1，
   再用 DFS 把整座岛标记为已访问，时间复杂度 O(m*n)；
2. num_islands_bfs(grid)：同样的遍历，改用队列 BFS 扩散。
"""

from __future__ import annotations

from collections import deque


def _copy(grid):
    return [list(row) for row in grid]


def num_islands(grid):
    """DFS 版：沉掉访问过的陆地。"""
    if not grid or not grid[0]:
        return 0
    g = _copy(grid)
    rows, cols = len(g), len(g[0])
    count = 0

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or g[r][c] != "1":
            return
        g[r][c] = "0"
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            dfs(r + dr, c + dc)

    for r in range(rows):
        for c in range(cols):
            if g[r][c] == "1":
                count += 1
                dfs(r, c)
    return count


def num_islands_bfs(grid):
    """BFS 版：用队列扩散整座岛。"""
    if not grid or not grid[0]:
        return 0
    g = _copy(grid)
    rows, cols = len(g), len(g[0])
    count = 0
    for r in range(rows):
        for c in range(cols):
            if g[r][c] != "1":
                continue
            count += 1
            queue = deque([(r, c)])
            g[r][c] = "0"
            while queue:
                x, y = queue.popleft()
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < rows and 0 <= ny < cols and g[nx][ny] == "1":
                        g[nx][ny] = "0"
                        queue.append((nx, ny))
    return count


def main():
    grid = [["1", "1", "0"], ["0", "1", "0"], ["0", "0", "1"]]
    print(f"num_islands(grid) = {num_islands(grid)}")
    print(f"num_islands_bfs(grid) = {num_islands_bfs(grid)}")


if __name__ == "__main__":
    # 自测（共 12 个检查）
    g1 = [["1", "1", "0"], ["0", "1", "0"], ["0", "0", "1"]]
    assert num_islands(g1) == 2
    assert num_islands_bfs(g1) == 2
    assert num_islands([]) == 0
    assert num_islands_bfs([["0", "0"], ["0", "0"]]) == 0
    assert num_islands([["1"]]) == 1
    assert num_islands_bfs([["1", "1"], ["1", "1"]]) == 1
    assert num_islands([["1", "0", "1"], ["0", "0", "0"], ["1", "0", "1"]]) == 4
    assert num_islands_bfs([["1", "0", "1"], ["0", "0", "0"], ["1", "0", "1"]]) == 4
    assert num_islands([["1", "1", "1"], ["0", "1", "0"], ["1", "1", "1"]]) == 1
    assert num_islands_bfs([["0"]]) == 0
    assert num_islands([["1", "0"], ["0", "1"]]) == 2
    assert num_islands_bfs([["1", "1", "0", "0"], ["1", "1", "0", "0"], ["0", "0", "1", "1"]]) == 2
    print("All tests passed.")
    main()
