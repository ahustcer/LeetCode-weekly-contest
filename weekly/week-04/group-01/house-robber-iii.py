# week-04 / group-01 / house-robber-iii
# 思路: 树形 DP, 每个节点返回 (偷, 不偷) 两个值

from typing import Optional, Tuple

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(node: Optional[TreeNode]) -> Tuple[int, int]:
            if not node:
                return (0, 0)
            l_rob, l_not = dfs(node.left)
            r_rob, r_not = dfs(node.right)
            rob = node.val + l_not + r_not
            not_rob = max(l_rob, l_not) + max(r_rob, r_not)
            return (rob, not_rob)

        return max(dfs(root))
