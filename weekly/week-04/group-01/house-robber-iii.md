# 打家劫舍 III · g1 题解（树形 DP 入门）

> LeetCode 337 · 中等

## 题意

房屋按二叉树结构排列, 直接相连（父子）的两个节点不能同时偷。求最多能偷多少钱。

## 思路

**树形 DP** 入门题。

**核心思想**：每个节点返回 **两个值** —— "偷该节点的最大收益" 和 "不偷该节点的最大收益"。

```python
def dfs(node):
    if not node: return (0, 0)
    l_rob, l_not = dfs(node.left)
    r_rob, r_not = dfs(node.right)
    rob = node.val + l_not + r_not        # 偷 node, 左右都不能偷
    not_rob = max(l_rob, l_not) + max(r_rob, r_not)  # 不偷 node, 左右各自取最大
    return (rob, not_rob)

root_rob, root_not = dfs(root)
return max(root_rob, root_not)
```

## 复杂度

- 时间 O(n)（每个节点访问一次）
- 空间 O(h)（递归栈, h 是树高）

## 反思

树形 DP 的范式是：**每个节点返回一个元组**, 元组里装"该节点不同状态下的最优值"。父节点根据子节点的元组决策自己的元组。

这种**"返回值打包"思维**在所有树形 DP 题里通用:
- 树的直径
- 监控二叉树
- 二叉树中的最大路径和

学一道, 通一类。
