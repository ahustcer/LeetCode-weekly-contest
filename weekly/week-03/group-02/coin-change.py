# week-03 / group-02 / coin-change
# 思路: 完全背包, 一维 dp, 正序

from typing import List

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        INF = amount + 1
        dp = [INF] * (amount + 1)
        dp[0] = 0
        for coin in coins:
            for j in range(coin, amount + 1):  # 正序: 允许重复使用
                dp[j] = min(dp[j], dp[j - coin] + 1)
        return dp[amount] if dp[amount] != INF else -1

if __name__ == "__main__":
    s = Solution()
    print(s.coinChange([1, 2, 5], 11))  # 3
    print(s.coinChange([2], 3))         # -1
    print(s.coinChange([1], 0))         # 0
