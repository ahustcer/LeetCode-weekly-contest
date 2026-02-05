# 最长回文子序列 · g5 题解（空间优化版）

> LeetCode 516

## 思路

二维 DP 同 g2, 我做**空间 O(n) 滚动数组优化**。

观察 `dp[i][j]` 只依赖 `dp[i+1][j-1]`, `dp[i+1][j]`, `dp[i][j-1]`。把外层 i 看作"行号", 内层 j 看作"列号", 用一维 dp + 一个 prev 变量保存对角线值。

```python
dp = [0] * n
for i in range(n-1, -1, -1):
    dp[i] = 1
    prev = 0  # 即将作为 dp[i+1][j-1]
    for j in range(i+1, n):
        temp = dp[j]
        if s[i] == s[j]:
            dp[j] = prev + 2
        else:
            dp[j] = max(dp[j], dp[j-1])
        prev = temp
return dp[n-1]
```

## 反思

空间优化在面试里**经常被作为 follow-up**。能现场把 O(n^2) → O(n) 推一遍, 加分很多。

但**第一次写一定要画 dp 表手算**, 否则 prev 变量的更新时机很容易写错。
