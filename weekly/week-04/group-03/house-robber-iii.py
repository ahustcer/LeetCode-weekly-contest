# week-04 / group-03 / house-robber-iii
# 思路: 朴素递归 + 记忆化 (作为对比, 不如 g1 的 tuple 版优雅)

from functools import lru_cache
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        @lru_cache(maxsize=None)
        def helper(node: Optional[TreeNode]) -> int:
            if not node:
                return 0
            rob_this = node.val
            if node.left:
                rob_this += helper(node.left.left) + helper(node.left.right)
            if node.right:
                rob_this += helper(node.right.left) + helper(node.right.right)
            not_rob = helper(node.left) + helper(node.right)
            return max(rob_this, not_rob)

        return helper(root)
