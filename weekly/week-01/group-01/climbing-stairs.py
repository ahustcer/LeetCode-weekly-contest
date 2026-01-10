# week-01 / group-01 / climbing-stairs
# 思路: 一维 DP, 空间优化到 O(1)

from typing import List

class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n

        # prev = dp[i-2], cur = dp[i-1]
        prev, cur = 1, 2
        for _ in range(3, n + 1):
            prev, cur = cur, prev + cur
        return cur

# 简单自测
if __name__ == "__main__":
    s = Solution()
    cases = [1, 2, 3, 4, 5, 10, 45]
    for n in cases:
        print(f"n={n} -> {s.climbStairs(n)}")
