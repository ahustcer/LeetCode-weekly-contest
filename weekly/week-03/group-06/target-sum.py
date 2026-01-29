# week-03 / group-06 / target-sum
# 思路: 0-1 背包求方案数 + 暴力 DFS (作为变体应对)

from typing import List

class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)
        if abs(target) > total or (target + total) % 2 != 0:
            return 0
        cap = (target + total) // 2
        dp = [0] * (cap + 1)
        dp[0] = 1
        for num in nums:
            for j in range(cap, num - 1, -1):
                dp[j] += dp[j - num]
        return dp[cap]

    def findTargetSumWays_brute(self, nums: List[int], target: int) -> int:
        """允许负数变体: 暴力 2^n 枚举"""
        ans = 0

        def dfs(i: int, cur: int) -> None:
            nonlocal ans
            if i == len(nums):
                if cur == target:
                    ans += 1
                return
            dfs(i + 1, cur + nums[i])
            dfs(i + 1, cur - nums[i])

        dfs(0, 0)
        return ans
