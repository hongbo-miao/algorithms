# https://www.hack2hire.com/question-bank/questions/coding-questions/6834c930071112104d71e173/practice?questionId=6834d05d071112104d71e177&collectionKey=hack2hire-50-picks

from typing import List

class Solution:
    def findOriginals(self, encoded: str) -> List[str]:
        # Backtracking
        n = len(encoded)
        res = []

        def neighbors(u, prev):
            # from position u, yield (next_position, digit, count)
            if encoded[u] == '0':          # count can't start with 0
                return
            for w in (1, 2):               # count is 1 or 2 digits wide
                if u + w < n:
                    cnt, d = int(encoded[u:u + w]), encoded[u + w]
                    if d != prev:          # adjacent runs must differ
                        yield u + w + 1, d, cnt

        def DFS(u, prev, target, path):
            if u == target:
                res.append("".join(path))
                return
            for v, d, cnt in neighbors(u, prev):
                path.append(d * cnt)       # choose
                DFS(v, d, target, path)
                path.pop()                 # un-choose

        DFS(0, "", n, [])
        return res
