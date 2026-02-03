# 打家劫舍 III · g3 题解（朴素递归 + 记忆化版）

> LeetCode 337

## 思路

g1 的"返回值打包"是树形 DP 最优解, 时间 O(n)。

我这里写一版**朴素递归 + 记忆化**, 帮没接触过树形 DP 的同学循序渐进:

```python
@lru_cache(None)
def rob(node):
    if not node: return 0
    # 偷 node: + 4 个孙子的最优
    rob_this = node.val
    if node.left:
        rob_this += rob(node.left.left) + rob(node.left.right)
    if node.right:
        rob_this += rob(node.right.left) + rob(node.right.right)
    # 不偷 node: + 2 个孩子的最优
    not_rob = rob(node.left) + rob(node.right)
    return max(rob_this, not_rob)
```

**问题**: 这种写法虽然 cache 能去重, 但**会重复访问孙子层**, 不如 g1 的"返回元组"版本优雅。

## 反思

**两种写法都对, 但工程审美不同**:
- 朴素递归 + cache: 思维直觉, 但访问效率低
- 返回元组 DFS: 一次访问, 优雅

**面试建议**: 先讲朴素思路（"这是打家劫舍在树上的版本"）, 再优化到"返回元组"。这种**"从直觉到优化"的过程**, 面试官最爱看。
