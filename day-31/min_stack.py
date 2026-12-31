"""Day 31: 最小栈（Min Stack）

设计一个栈，支持 push、pop、top，并能在 O(1) 时间内取到最小值。

做法：
1. MinStack：辅助栈同步记录每层最小值；
2. MinStackDiff：只存与当前最小值的差值，空间更省，
   负差值表示该元素刷新了最小值。
"""

from __future__ import annotations


class MinStack:
    def __init__(self):
        self._data = []
        self._mins = []

    def push(self, val):
        self._data.append(val)
        self._mins.append(val if not self._mins else min(val, self._mins[-1]))

    def pop(self):
        self._mins.pop()
        return self._data.pop()

    def top(self):
        return self._data[-1]

    def get_min(self):
        return self._mins[-1]


class MinStackDiff:
    def __init__(self):
        self._diffs = []
        self._min = None

    def push(self, val):
        if not self._diffs:
            self._diffs.append(0)
            self._min = val
        else:
            self._diffs.append(val - self._min)
            self._min = min(self._min, val)

    def pop(self):
        diff = self._diffs.pop()
        val = self._min + diff if diff > 0 else self._min
        if diff < 0:
            self._min = self._min - diff
        return val

    def top(self):
        diff = self._diffs[-1]
        return self._min + diff if diff > 0 else self._min

    def get_min(self):
        return self._min


def main():
    s = MinStack()
    for v in (-2, 0, -3):
        s.push(v)
    print(f"get_min() = {s.get_min()}, pop() = {s.pop()}, top() = {s.top()}, get_min() = {s.get_min()}")


if __name__ == "__main__":
    for cls in (MinStack, MinStackDiff):
        s = cls()
        s.push(-2); s.push(0); s.push(-3)
        assert s.get_min() == -3
        assert s.pop() == -3
        assert s.top() == 0
        assert s.get_min() == -2
        s.push(-2)
        assert s.get_min() == -2
        assert s.pop() == -2
    print("All tests passed.")
    main()
