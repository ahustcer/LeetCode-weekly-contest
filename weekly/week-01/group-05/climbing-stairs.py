# week-01 / group-05 / climbing-stairs
# 思路: 一维 DP, 空间 O(1), 处理 n=0 边界

class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 1  # 空状态: 不爬也是 1 种方法
        if n <= 2:
            return n

        a, b = 1, 2  # dp[1], dp[2]
        for _ in range(3, n + 1):
            a, b = b, a + b
        return b
