# week-03 / group-04 / partition-equal-subset-sum
# 思路: 0-1 背包 + 早停剪枝

from typing import List

class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total & 1:
            return False
        target = total // 2
        if max(nums) > target:
            return False  # 单个数都装不下

        dp = [False] * (target + 1)
        dp[0] = True
        for num in nums:
            for j in range(target, num - 1, -1):
                dp[j] = dp[j] or dp[j - num]
                if dp[target]:
                    return True  # 早停
        return dp[target]
