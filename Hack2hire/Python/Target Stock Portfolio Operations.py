# https://www.hack2hire.com/question-bank/questions/coding-questions/6961f1ea8742114304441d26/practice?questionId=6961f1ef8742114304441d28&collectionKey=hack2hire-50-picks

from collections import deque


# BFS (correct but exponential, only for tiny m)
class Solution:
    def countTargetSequences(self, initial: int, target: int, m: int) -> int:
        step = 0
        q = deque([initial])  # one entry per sequence
        res = 0

        while q and step <= m:
            nodes = q.copy()
            q = deque()
            while nodes:
                u = nodes.popleft()
                if u == target:
                    res += 1  # count it, don't return
                if step < m:
                    q.append(u + 1)  # buy
                    if u > 0:
                        q.append(u - 1)  # sell
            step += 1
        return res


# BFS + DP (merge same holdings, keep a count)
class Solution:
    def countTargetSequences(self, initial: int, target: int, m: int) -> int:
        step = 0
        q = {initial: 1}  # initial shares: number of sequences reaching it
        res = 0

        while q and step <= m:
            nodes = deque(q.items())  # (shares, count) pairs of this level
            q = {}  # merges same holdings for the next level
            while nodes:
                u, count = nodes.popleft()
                if u == target:
                    res += count
                if step < m:
                    q[u + 1] = q.get(u + 1, 0) + count  # buy
                    if u > 0:
                        q[u - 1] = q.get(u - 1, 0) + count  # sell
            step += 1
        return res
