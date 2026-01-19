# week-02 / group-06 / unique-paths
# 思路: 记忆化递归

from functools import lru_cache

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        @lru_cache(maxsize=None)
        def helper(i: int, j: int) -> int:
            if i == 0 or j == 0:
                return 1
            return helper(i - 1, j) + helper(i, j - 1)

        return helper(m - 1, n - 1)
