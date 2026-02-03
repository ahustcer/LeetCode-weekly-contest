# week-04 / group-03 / burst-balloons
# 思路: 记忆化递归

import sys
from functools import lru_cache
from typing import List

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        sys.setrecursionlimit(10000)
        a = [1] + nums + [1]
        n = len(a)

        @lru_cache(maxsize=None)
        def solve(i: int, j: int) -> int:
            if j - i < 2:
                return 0
            best = 0
            for k in range(i + 1, j):
                best = max(best, solve(i, k) + solve(k, j) + a[i] * a[k] * a[j])
            return best

        return solve(0, n - 1)
