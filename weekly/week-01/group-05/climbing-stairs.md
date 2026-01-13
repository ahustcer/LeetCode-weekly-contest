# 爬楼梯 · g5 题解

> 题目链接：https://leetcode.cn/problems/climbing-stairs/
> 难度：简单（LeetCode 70）

## 思路

跟 g1 一样的滚动变量版本，O(1) 空间。**这里主要补充：边界 n=0 时该返回什么？**

LeetCode 题目里 n 是 1~45，不会出现 n=0。但面试时被问到这种 corner case 怎么处理，我建议**约定 n=0 返回 1**（空状态有 1 种"不爬"的方法），这样递推式能向 0 自然延伸。

## 代码

见 climbing-stairs.py。

## 反思

补一句给后面看到的同学：这道题如果再被问"每次能爬 1, 2, ..., m 阶呢"，状态扩展为 `dp[i] = sum(dp[i-k] for k in 1..m)`，时间会变 O(nm)。
