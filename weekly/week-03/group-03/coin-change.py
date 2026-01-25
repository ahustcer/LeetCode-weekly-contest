# week-03 / group-03 / coin-change
# 思路: 完全背包, 同时提供 322 和 518 两种解法

from typing import List

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        """322: 凑 amount 的最少硬币数"""
        INF = amount + 1
        dp = [INF] * (amount + 1)
        dp[0] = 0
        for coin in coins:
            for j in range(coin, amount + 1):
                dp[j] = min(dp[j], dp[j - coin] + 1)
        return dp[amount] if dp[amount] != INF else -1

    def change(self, amount: int, coins: List[int]) -> int:
        """518: 凑 amount 的方案数 (附带解法, 帮助对比)"""
        dp = [0] * (amount + 1)
        dp[0] = 1
        for coin in coins:           # 外层物品
            for j in range(coin, amount + 1):  # 内层容量
                dp[j] += dp[j - coin]
        return dp[amount]
