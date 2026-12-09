"""Day 9: 斐波那契数列（Fibonacci）

斐波那契数列从 0、1 开始，往后每一项都是前两项之和：
0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...

做法：
1. fib(n) 用迭代算第 n 项（n 从 0 开始），只保留前两项，
   时间复杂度 O(n)，空间复杂度 O(1)；
2. fib_sequence(n) 返回前 n 项组成的列表，复用 fib 的递推关系。

负数 n 没有意义，抛 ValueError。
"""


def fib(n):
    """返回第 n 个斐波那契数，fib(0) = 0，fib(1) = 1。"""
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fib_sequence(n):
    """返回前 n 项斐波那契数列，例如 fib_sequence(6) = [0, 1, 1, 2, 3, 5]。"""
    if n < 0:
        raise ValueError("n must be non-negative")
    seq = []
    a, b = 0, 1
    for _ in range(n):
        seq.append(a)
        a, b = b, a + b
    return seq


def main():
    for n in (0, 1, 5, 10, 20):
        print(f"fib({n}) = {fib(n)}")
    print(f"fib_sequence(10) = {fib_sequence(10)}")


if __name__ == "__main__":
    # 自测（共 12 个检查：11 个断言 + 1 个负数抛错检查）
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(2) == 1
    assert fib(3) == 2
    assert fib(5) == 5
    assert fib(10) == 55
    assert fib(20) == 6765
    assert fib(30) == 832040
    assert fib_sequence(0) == []
    assert fib_sequence(1) == [0]
    assert fib_sequence(6) == [0, 1, 1, 2, 3, 5]
    try:
        fib(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("负数 n 应抛 ValueError")
    print("All tests passed.")
    main()
