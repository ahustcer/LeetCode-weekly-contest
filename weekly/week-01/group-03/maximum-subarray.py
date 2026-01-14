# week-01 / group-03 / maximum-subarray
# 思路: Kadane 算法, 空间 O(1)

from typing import List

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur = ans = nums[0]
        for x in nums[1:]:
            cur = max(x, cur + x)
            ans = max(ans, cur)
        return ans

if __name__ == "__main__":
    s = Solution()
    print(s.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
    print(s.maxSubArray([1]))                              # 1
    print(s.maxSubArray([5, 4, -1, 7, 8]))                 # 23
    print(s.maxSubArray([-1, -2, -3]))                     # -1
