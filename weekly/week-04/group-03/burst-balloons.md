# 戳气球 · g3 题解（记忆化递归版）

> LeetCode 312

## 思路

g1 的迭代 DP 已经讲透了。我作为复盘会主讲人, 这里写**记忆化递归版本**, 因为很多同学在复盘会上反映"区间 DP 的遍历顺序难记"。

递归版本不需要担心遍历顺序, **自然按需求子问题**:

```python
@lru_cache(None)
def solve(i: int, j: int) -> int:
    if j - i < 2:  # 开区间内已无气球
        return 0
    best = 0
    for k in range(i+1, j):
        best = max(best, solve(i, k) + solve(k, j) + a[i]*a[k]*a[j])
    return best
```

## 反思

**面试中如果区间 DP 遍历顺序写错, 一行 bug debug 半小时**。这种情况下, 用记忆化递归是更稳的选择。

但记忆化递归的栈深可能爆（Python 默认 1000）, 大输入要 `sys.setrecursionlimit`。
