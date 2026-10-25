# https://www.hack2hire.com/question-bank/companies/netflix/coding-questions/6938fd66b03e15724c2174bb/practice?questionId=693903ffb03e15724c2174c5

from typing import List
from collections import defaultdict

class Solution:
    def parallelTaskOrder(self, dependencies: List[List[str]]) -> List[List[str]]:
        graph = defaultdict(list)
        in_degrees = defaultdict(int)
        tasks = set()

        for u, v in dependencies:
            graph[u].append(v)
            in_degrees[v] += 1
            tasks.update((u, v))

        q = [t for t in tasks if in_degrees[t] == 0]
        res = []
        count = 0

        while q:
            res.append(sorted(q))
            count += len(q)
            nxt = []
            for u0 in q:
                for v in graph[u0]:
                    in_degrees[v] -= 1
                    if in_degrees[v] == 0:
                        nxt.append(v)
            q = nxt

        return res if count == len(tasks) else []
