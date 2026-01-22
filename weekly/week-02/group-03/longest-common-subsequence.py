# week-02 / group-03 / longest-common-subsequence
# 思路: 一维滚动 DP, 空间 O(min(m, n))

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # 让 text2 更短, 作为内层 n
        if len(text1) < len(text2):
            text1, text2 = text2, text1
        m, n = len(text1), len(text2)
        dp = [0] * (n + 1)
        for i in range(1, m + 1):
            top_left = 0  # dp[i-1][0]
            for j in range(1, n + 1):
                old = dp[j]  # 即将被覆盖的 dp[i-1][j]
                if text1[i - 1] == text2[j - 1]:
                    dp[j] = top_left + 1
                else:
                    dp[j] = max(dp[j], dp[j - 1])
                top_left = old
        return dp[n]
