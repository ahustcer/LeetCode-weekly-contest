# week-04 / group-05 / longest-palindromic-subsequence
# 思路: 一维滚动 DP, 空间 O(n)

class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n = len(s)
        dp = [0] * n
        for i in range(n - 1, -1, -1):
            dp[i] = 1
            prev = 0  # 对角线上 dp[i+1][j-1] 的旧值
            for j in range(i + 1, n):
                temp = dp[j]  # 即 dp[i+1][j]
                if s[i] == s[j]:
                    dp[j] = prev + 2
                else:
                    dp[j] = max(dp[j], dp[j - 1])
                prev = temp
        return dp[n - 1]
