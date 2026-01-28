# week-03 / group-05 / coin-change
# 思路: BFS 解法 (作为对比, AC 但比 DP 慢)

from collections import deque
from typing import List

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        coins = sorted(set(coins), reverse=True)
        visited = {amount}
        queue = deque([amount])
        step = 0
        while queue:
            step += 1
            for _ in range(len(queue)):
                cur = queue.popleft()
                for coin in coins:
                    nxt = cur - coin
                    if nxt == 0:
                        return step
                    if nxt > 0 and nxt not in visited:
                        visited.add(nxt)
                        queue.append(nxt)
        return -1
