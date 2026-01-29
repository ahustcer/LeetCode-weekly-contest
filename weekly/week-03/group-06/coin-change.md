# 零钱兑换 · g6 题解

> LeetCode 322

## 思路

完全背包 + 一维 dp, 跟 g2 / g3 一样。

我重点写**记忆化递归版本**:

```python
@lru_cache(None)
def dfs(rest: int) -> int:
    if rest == 0: return 0
    if rest < 0: return -1
    best = float('inf')
    for coin in coins:
        sub = dfs(rest - coin)
        if sub != -1:
            best = min(best, sub + 1)
    return best if best != float('inf') else -1
```

**注意**: 这种"返回 -1 表示无解"的写法配合 cache 容易出 bug, 因为 -1 会被 cache 住, 但**对当前 dfs 调用栈, -1 不代表错, 代表"暂时凑不出"**。

实际上 lru_cache 在这种语义下也是正确的, 因为同一个 rest 凑不出就是凑不出, 不会因为调用栈不同而改变结论。

## 反思

记忆化递归和迭代 DP **完全等价**, 但前者**更适合递归思维**, 后者**更适合 follow-up 空间优化**。

面试时, 我会先写 BFS or 记忆化递归（看哪个更直觉）, 然后被追问"能不能 O(amount) 空间", 再现场转 DP。
