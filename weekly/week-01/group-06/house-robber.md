# 打家劫舍 · g6 题解（含变体讨论）

> 题目链接：https://leetcode.cn/problems/house-robber/
> 难度：中等

## 题意

经典原题，跳过复述。

## 主代码

跟前面几组一样，用空间 O(1) 的 DP。代码见 house-robber.py。

## 重点：变体讨论

我面试时被坑过两次打家劫舍变体，借这次提交把三个版本一起整理：

### 1. 原题（leetcode 198）

直接 DP，`dp[i] = max(dp[i-1], dp[i-2] + nums[i])`。

### 2. 环形数组（leetcode 213）

首尾相连，第 0 间和第 n-1 间相邻。**拆成两个子问题**：

```python
def rob_circle(nums):
    if len(nums) <= 1: return sum(nums)
    return max(rob(nums[:-1]), rob(nums[1:]))
```

### 3. 二叉树版本（leetcode 337）

房子是二叉树结构, 父子不能同时偷。**树形 DP**：

```python
def dfs(node):
    if not node: return (0, 0)  # (偷 node, 不偷 node)
    l_rob, l_not = dfs(node.left)
    r_rob, r_not = dfs(node.right)
    rob = node.val + l_not + r_not
    not_rob = max(l_rob, l_not) + max(r_rob, r_not)
    return (rob, not_rob)
```

## 反思

**面试官最爱出"变体"**，原因是变体能筛掉"只会刷原题、不会迁移"的同学。建议每道 DP 主题题做完后，主动搜一下变体（lc 题目编号附近 ±10 通常能找到）。
