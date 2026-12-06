"""Day 6: 括号匹配检查（balanced parentheses）

判断一个只含括号的字符串里的括号是否全部正确配对。

做法：
1. 用一个栈记录未闭合的左括号；
2. 遇到左括号就入栈；
3. 遇到右括号就看栈顶是不是对应的左括号，是就弹出，不是就说明不匹配；
4. 最后栈为空才算全部配对。
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(s):
    """括号是否全部正确配对。只含 ()[]{} 且配对正确时为 True，否则 False。"""
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack[-1] != PAIRS[ch]:
                return False
            stack.pop()
        else:
            return False
    return not stack


def main():
    samples = ["()", "([])", "{[()]}", "([)]", "(", "((()))"]
    for sample in samples:
        print(f"{sample!r} -> {is_balanced(sample)}")


if __name__ == "__main__":
    # 自测
    assert is_balanced("()") is True
    assert is_balanced("([])") is True
    assert is_balanced("{[()]}") is True
    assert is_balanced("") is True
    assert is_balanced("([)]") is False
    assert is_balanced("(") is False
    assert is_balanced(")") is False
    assert is_balanced("((()))") is True
    assert is_balanced("{{[[(())]]}}") is True
    assert is_balanced("([{}])") is True
    assert is_balanced("()[]{}") is True
    assert is_balanced("a") is False
    print("All tests passed.")
    main()
