# 目标和 · g5 题解

> LeetCode 494

## 思路

g4 已经把转化讲清楚了。我用**记忆化递归**写一遍, 因为这个问题用 DFS 描述其实更自然: "对每个数, 选 + 或 -, 走到底看和是不是 target"。

```python
@lru_cache(None)
def dfs(i: int, cur: int) -> int:
    if i == len(nums):
        return 1 if cur == target else 0
    return dfs(i+1, cur + nums[i]) + dfs(i+1, cur - nums[i])
```

时间复杂度 = 状态数 = O(n · (2 * sum + 1))。

## 反思

**记忆化递归的好处**：转移方程自动写出。只需要把"如果没有 cache 怎么递归"想清楚, 然后机械地加 cache。

**坏处**：状态空间分析比迭代 DP 难（需要算"所有可能的 cur 值范围"）。
