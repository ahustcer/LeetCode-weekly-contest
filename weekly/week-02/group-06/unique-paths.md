# 不同路径 · g6 题解

> LeetCode 62

## 思路

DP 思路同前两组, 不复述。

我想试一下**记忆化递归**的写法。理由：前端面试中, 我观察到面试官有时会先让讲 brute force 递归, 再让加 cache, 最后让转 DP。这是一条"递归 → DP"的演进链, 比直接祭出 DP 更稳。

```python
@lru_cache(None)
def helper(i, j):
    if i == 0 or j == 0: return 1
    return helper(i-1, j) + helper(i, j-1)
```

## 反思

补一个**关于 cache 的小坑**：递归边界写错的时候, cache 会"长期记错的值"。这次我把 `if i == 0 or j == 0` 写成了 `i == 0 and j == 0`, 导致返回错的, 怎么 print 都奇怪。

教训：**用 lru_cache 之前先把不带 cache 的递归 print 一遍**, 确认每个 case 对了再加 cache。
