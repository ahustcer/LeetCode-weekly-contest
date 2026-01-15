# week-01 / group-06 / maximum-subarray
# 思路: 前缀和 + 最小前缀, 空间 O(1)

from typing import List

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        pre = 0
        min_pre = 0
        ans = float("-inf")
        for x in nums:
            pre += x
            ans = max(ans, pre - min_pre)
            min_pre = min(min_pre, pre)
        return ans

if __name__ == "__main__":
    s = Solution()
    print(s.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
    print(s.maxSubArray([-1, -2, -3]))                     # -1
