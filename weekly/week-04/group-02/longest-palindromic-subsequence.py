# week-04 / group-02 / longest-palindromic-subsequence
# 思路: 区间 DP, 外层 i 倒序, 内层 j 正序

class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n = len(s)
        dp = [[0] * n for _ in range(n)]
        for i in range(n):
            dp[i][i] = 1
        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n):
                if s[i] == s[j]:
                    dp[i][j] = dp[i + 1][j - 1] + 2
                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
        return dp[0][n - 1]

if __name__ == "__main__":
    s = Solution()
    print(s.longestPalindromeSubseq("bbbab"))  # 4
    print(s.longestPalindromeSubseq("cbbd"))   # 2
