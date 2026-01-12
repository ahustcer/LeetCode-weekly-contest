# week-01 / group-03 / house-robber
# 思路: 从递归一步步推到空间 O(1) DP
# 仓库展示最终版本

from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2, prev1 = 0, 0
        for x in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + x)
        return prev1
