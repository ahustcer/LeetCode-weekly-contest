# week-03 / group-04 / target-sum
# 思路: 转化为 0-1 背包求方案数

from typing import List

class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)
        if abs(target) > total:
            return 0
        if (target + total) % 2 != 0:
            return 0
        cap = (target + total) // 2
        dp = [0] * (cap + 1)
        dp[0] = 1
        for num in nums:
            for j in range(cap, num - 1, -1):
                dp[j] += dp[j - num]
        return dp[cap]

if __name__ == "__main__":
    s = Solution()
    print(s.findTargetSumWays([1, 1, 1, 1, 1], 3))  # 5
    print(s.findTargetSumWays([1], 1))              # 1
