# week-04 / group-06 / burst-balloons
# 思路: 区间 DP 模板版 (代码同 g1, 但变量命名更模板化)

from typing import List

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        a = [1] + nums + [1]
        n = len(a)
        dp = [[0] * n for _ in range(n)]

        # 模板: 外层区间长度, 中层左端点, 内层分割点
        for length in range(2, n):
            for left in range(0, n - length):
                right = left + length
                for k in range(left + 1, right):
                    dp[left][right] = max(
                        dp[left][right],
                        dp[left][k] + dp[k][right] + a[left] * a[k] * a[right],
                    )
        return dp[0][n - 1]
