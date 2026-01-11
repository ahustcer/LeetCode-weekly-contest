# week-01 / group-02 / climbing-stairs
# 思路: 记忆化递归（用 functools.lru_cache）

from functools import lru_cache

class Solution:
    def climbStairs(self, n: int) -> int:
        @lru_cache(maxsize=None)
        def helper(k: int) -> int:
            if k <= 2:
                return k
            return helper(k - 1) + helper(k - 2)

        return helper(n)

if __name__ == "__main__":
    s = Solution()
    for n in [1, 2, 5, 10, 45]:
        print(n, s.climbStairs(n))
