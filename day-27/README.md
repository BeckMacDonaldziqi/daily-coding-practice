# Day 27: 除自身以外数组的乘积（Product of Array Except Self）

## 题目

给定整数数组 `nums`，返回数组 `answer`，其中 `answer[i]` 等于 `nums` 中除 `nums[i]` 之外其余各元素的乘积。例如 `[1,2,3,4]` 的答案是 `[24,12,8,6]`。

## 做法

1. `product_except_self(nums)` 先算每个位置左侧所有元素的乘积，再从右往左乘上右侧乘积，不用除法，时间复杂度 O(n)；
2. `product_except_self_bruteforce(nums)` 逐个位置把其余元素全部乘一遍，时间复杂度 O(n²)，用来对照验证。

## 运行方法

```bash
python3 day-27/product_except_self.py
```

脚本先跑自测（通过后打印 `All tests passed.`），再输出示例结果。
