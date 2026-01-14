# week-01 / group-06 / house-robber
# 思路: 原题 + 环形版本 (一起练)

from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        return self._rob_line(nums)

    def _rob_line(self, nums: List[int]) -> int:
        prev2, prev1 = 0, 0
        for x in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + x)
        return prev1

    def rob_circle(self, nums: List[int]) -> int:
        # leetcode 213 拓展
        if len(nums) <= 1:
            return sum(nums)
        return max(
            self._rob_line(nums[:-1]),  # 不偷最后一间
            self._rob_line(nums[1:]),   # 不偷第一间
        )

if __name__ == "__main__":
    s = Solution()
    print(s.rob([1, 2, 3, 1]))         # 4
    print(s.rob_circle([2, 3, 2]))     # 3
    print(s.rob_circle([1, 2, 3, 1]))  # 4
