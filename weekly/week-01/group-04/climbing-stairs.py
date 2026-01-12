# week-01 / group-04 / climbing-stairs
# 思路: 矩阵快速幂 O(log n)
# 注: 面试不推荐, 仅作为 DP 思维拓展

from typing import List

Matrix = List[List[int]]

def mat_mul(a: Matrix, b: Matrix) -> Matrix:
    return [
        [a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
        [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]],
    ]

def mat_pow(m: Matrix, p: int) -> Matrix:
    result: Matrix = [[1, 0], [0, 1]]  # 单位矩阵
    while p > 0:
        if p & 1:
            result = mat_mul(result, m)
        m = mat_mul(m, m)
        p >>= 1
    return result

class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        # A^(n-1) * [F(2), F(1)]^T = [F(n+1), F(n)]^T
        # 这里只关心 F(n), 即矩阵幂结果的第二行第一列乘以初始向量
        a: Matrix = [[1, 1], [1, 0]]
        ap = mat_pow(a, n - 1)
        # 初始向量 [F(2)=2, F(1)=1]
        return ap[0][0] * 2 + ap[0][1] * 1

if __name__ == "__main__":
    s = Solution()
    for n in [1, 2, 3, 4, 5, 10, 45]:
        print(n, s.climbStairs(n))
