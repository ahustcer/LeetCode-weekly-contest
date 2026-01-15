# 最大子数组和 · g5 题解

> 题目链接：https://leetcode.cn/problems/maximum-subarray/
> 难度：中等

## 思路

跟 g3 一样的 Kadane 算法。这里补一个**"返回区间起止"的变体**（面试 follow-up 常考）：

> 不光返回最大和, 还要返回这段子数组的起止索引。

需要在更新 cur 的时候记录开始位置：

```python
cur_start = i  # 自己单起炉灶时, 起点是 i
```

并在 cur > ans 时把 [cur_start, i] 记为 [ans_l, ans_r]。

## 反思

周末跟另一位组员用钉钉视频对答这道题。一人讲思路, 一人负责追问"如果数组全是负数怎么办"，我才意识到 Kadane 在初值上要小心（不能写 cur = 0, 必须写 cur = nums[0]）。

**这种"用嘴讲"的练习比闷头刷 5 道题更有效**。
