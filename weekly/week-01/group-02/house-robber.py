# week-01 / group-02 / house-robber
# 思路: 双状态 (偷 / 不偷) 写法

from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        rob, not_rob = 0, 0
        for x in nums:
            new_rob = not_rob + x
            new_not_rob = max(rob, not_rob)
            rob, not_rob = new_rob, new_not_rob
        return max(rob, not_rob)
