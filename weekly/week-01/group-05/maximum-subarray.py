# week-01 / group-05 / maximum-subarray
# 思路: Kadane + 返回起止区间 (面试变体)

from typing import List, Tuple

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur = ans = nums[0]
        for x in nums[1:]:
            cur = max(x, cur + x)
            ans = max(ans, cur)
        return ans

    def max_subarray_with_range(self, nums: List[int]) -> Tuple[int, int, int]:
        """返回 (最大和, 起始下标, 结束下标)"""
        cur = ans = nums[0]
        cur_start = ans_l = ans_r = 0
        for i in range(1, len(nums)):
            if cur + nums[i] >= nums[i]:
                cur += nums[i]
            else:
                cur = nums[i]
                cur_start = i
            if cur > ans:
                ans = cur
                ans_l, ans_r = cur_start, i
        return ans, ans_l, ans_r

if __name__ == "__main__":
    s = Solution()
    print(s.max_subarray_with_range([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # (6, 3, 6)
