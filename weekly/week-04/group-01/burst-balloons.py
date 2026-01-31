# week-04 / group-01 / burst-balloons
# 思路: 区间 DP, 枚举开区间内最后戳破的气球

from typing import List

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        # 首尾各加一个 1 作为虚拟边界
        a = [1] + nums + [1]
        n = len(a)
        # dp[i][j] = 戳破开区间 (i, j) 内所有气球的最大金币
        dp = [[0] * n for _ in range(n)]

        # 按区间长度从小到大
        for length in range(2, n):
            for i in range(0, n - length):
                j = i + length
                for k in range(i + 1, j):
                    dp[i][j] = max(
                        dp[i][j],
                        dp[i][k] + dp[k][j] + a[i] * a[k] * a[j],
                    )
        return dp[0][n - 1]

if __name__ == "__main__":
    s = Solution()
    print(s.maxCoins([3, 1, 5, 8]))  # 167
    print(s.maxCoins([1, 5]))        # 10
