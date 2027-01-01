# Day 32: 课程表（Course Schedule）

## 题目

共 `num_courses` 门课，先修关系 `[a, b]` 表示学 `a` 之前必须先学 `b`，判断能否学完所有课程。

## 做法

1. `can_finish` 用 Kahn 拓扑排序逐个移除入度为 0 的课；
2. `can_finish_dfs` 用 DFS 三色标记找环。

## 运行方法

```bash
python3 day-32/course_schedule.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出示例结果。
