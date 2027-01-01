"""Day 32: 课程表（Course Schedule）

共 num_courses 门课，先修关系 prerequisites[i] = [a, b] 表示
学 a 之前必须先学 b。判断能否学完所有课程（即有向图是否有环）。

做法：
1. can_finish：Kahn 拓扑排序，入度为 0 的课逐个移除；
2. can_finish_dfs：DFS 三色标记，遇到灰色节点即有环。
"""

from __future__ import annotations

from collections import deque


def can_finish(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    for course, pre in prerequisites:
        graph[pre].append(course)
        indegree[course] += 1
    queue = deque(i for i in range(num_courses) if indegree[i] == 0)
    taken = 0
    while queue:
        node = queue.popleft()
        taken += 1
        for nxt in graph[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return taken == num_courses


def can_finish_dfs(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    for course, pre in prerequisites:
        graph[pre].append(course)
    state = [0] * num_courses  # 0 未访, 1 访问中, 2 完成

    def dfs(node):
        state[node] = 1
        for nxt in graph[node]:
            if state[nxt] == 1:
                return False
            if state[nxt] == 0 and not dfs(nxt):
                return False
        state[node] = 2
        return True

    return all(state[i] == 2 or dfs(i) for i in range(num_courses))


def main():
    print(f"can_finish(2, [[1, 0]]) = {can_finish(2, [[1, 0]])}")
    print(f"can_finish(2, [[1, 0], [0, 1]]) = {can_finish(2, [[1, 0], [0, 1]])}")


if __name__ == "__main__":
    for fn in (can_finish, can_finish_dfs):
        assert fn(2, [[1, 0]]) is True
        assert fn(2, [[1, 0], [0, 1]]) is False
        assert fn(1, []) is True
        assert fn(4, [[1, 0], [2, 1], [3, 2]]) is True
        assert fn(3, [[0, 1], [1, 2], [2, 0]]) is False
        assert fn(5, [[1, 0], [2, 0], [3, 1], [3, 2], [4, 3]]) is True
    print("All tests passed.")
    main()
