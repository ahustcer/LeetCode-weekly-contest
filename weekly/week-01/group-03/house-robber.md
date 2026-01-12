# 打家劫舍 · g3 题解（含递归 → DP 推导）

> 题目链接：https://leetcode.cn/problems/house-robber/
> 难度：中等

## 题意

排成一排的房子, 相邻不能偷, 求最大金额。

## 完整的"递归 → 记忆化 → DP"演进

**第一步：暴力递归**

```python
def rob(nums):
    def helper(i):
        if i < 0: return 0
        return max(helper(i-1), helper(i-2) + nums[i])
    return helper(len(nums) - 1)
```

时间 O(2^n)，会超时。

**第二步：加 cache（记忆化递归）**

```python
@lru_cache(None)
def helper(i):
    ...
```

时间 O(n)，空间 O(n)。

**第三步：自顶向下 → 自底向上**

把递归改成迭代：

```python
dp = [0] * n
dp[0] = nums[0]
dp[1] = max(nums[0], nums[1])
for i in range(2, n):
    dp[i] = max(dp[i-1], dp[i-2] + nums[i])
return dp[n-1]
```

**第四步：空间优化**

只依赖前两个状态，O(1) 空间。

## 反思

这个**"四步演进"路线是我从 学委那里学到的 DP 通用思维范式**。后面所有 DP 我都会按这个范式想一遍。
