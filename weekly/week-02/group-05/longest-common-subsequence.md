# 最长公共子序列 · g5 题解

> LeetCode 1143

## 思路

g1 / g3 把代码和空间优化都讲透了, 我换个角度：**输出 LCS 本身（不只是长度）**。

面试 follow-up: "如果让你不仅返回长度, 还要返回任意一个 LCS 字符串呢？"

**做法**：填完 dp 表后, 从 `dp[m][n]` 倒推：

```python
i, j = m, n
result = []
while i > 0 and j > 0:
    if text1[i-1] == text2[j-1]:
        result.append(text1[i-1])
        i, j = i-1, j-1
    elif dp[i-1][j] >= dp[i][j-1]:
        i -= 1
    else:
        j -= 1
return ''.join(reversed(result))
```

## 反思

子序列 DP 题里, **"求长度"和"求方案"是两类**。求方案通常需要倒推。这个套路记一遍, 后面所有 DP 题求路径/方案都能套。
