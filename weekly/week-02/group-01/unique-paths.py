# week-02 / group-01 / unique-paths
# 思路: 二维 DP, 空间优化到 O(n)

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n
        for _ in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j - 1]
        return dp[-1]

if __name__ == "__main__":
    s = Solution()
    print(s.uniquePaths(3, 7))  # 28
    print(s.uniquePaths(3, 2))  # 3
    print(s.uniquePaths(7, 3))  # 28
