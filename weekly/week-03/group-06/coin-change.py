# week-03 / group-06 / coin-change
# 思路: 记忆化递归

from functools import lru_cache
from typing import List

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        @lru_cache(maxsize=None)
        def dfs(rest: int) -> int:
            if rest == 0:
                return 0
            if rest < 0:
                return -1
            best = float("inf")
            for coin in coins:
                sub = dfs(rest - coin)
                if sub != -1:
                    best = min(best, sub + 1)
            return best if best != float("inf") else -1

        return dfs(amount)
