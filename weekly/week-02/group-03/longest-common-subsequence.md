# 最长公共子序列 · g3 题解（含空间优化版）

> LeetCode 1143

## 思路

二维 DP 同 g1, 我重点写**空间 O(min(m,n))** 的版本。

观察转移：`dp[i][j]` 只依赖 `dp[i-1][j-1]`, `dp[i-1][j]`, `dp[i][j-1]`。

把短边作为内层 n, 用一维 dp[0..n]。需要一个额外变量 `topLeft` 来保存 `dp[i-1][j-1]`（因为遍历到 dp[i][j] 时 dp[j-1] 已经被更新）。

```python
for i in ...:
    topLeft = dp[0]
    for j in ...:
        old = dp[j]              # 保存即将被覆盖的 dp[i-1][j]
        if char_match:
            dp[j] = topLeft + 1
        else:
            dp[j] = max(dp[j], dp[j-1])
        topLeft = old           # 下一次内层迭代的 dp[i-1][j-1]
```

## 反思

第一次写这种"对角线依赖"的滚动 DP, 卡了 30 分钟没搞清楚 topLeft 的位置。**最后用一张 4×4 的表格手算, 一步一步过, 才理顺**。

强烈建议**任何一维滚动 DP 都要画格子手算一次**, 否则 bug 难调。
