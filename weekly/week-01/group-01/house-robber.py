# week-01 / group-01 / house-robber
# 思路: 一维 DP, 空间 O(1)

from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]

        # prev = dp[i-2], cur = dp[i-1]
        prev, cur = nums[0], max(nums[0], nums[1])
        for i in range(2, len(nums)):
            prev, cur = cur, max(cur, prev + nums[i])
        return cur

if __name__ == "__main__":
    s = Solution()
    print(s.rob([1, 2, 3, 1]))      # 4
    print(s.rob([2, 7, 9, 3, 1]))   # 12
    print(s.rob([2, 1, 1, 2]))      # 4
