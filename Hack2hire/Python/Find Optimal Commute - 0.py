# https://www.hack2hire.com/question-bank/questions/coding-questions/68521e291af0034b322764c7/practice?questionId=68523a801af0034b322764d9&collectionKey=hack2hire-50-picks

from typing import List

class Solution:
    def findOptimalCommute(self, grid: List[List[str]], modes: List[str], costs: List[int], times: List[int]) -> str:
        m, n = len(grid), len(grid[0])
        dirs = [[0, 1], [1, 0], [0, -1], [-1, 0]]

        si = sj = di = dj = -1
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 'S':
                    si, sj = i, j
                elif grid[i][j] == 'D':
                    di, dj = i, j

        def BFS(c):
            step = 0
            q = [(si, sj)]
            seen = [[False] * n for _ in range(m)]
            seen[si][sj] = True

            while q:
                nodes = q.copy()
                q = []
                while nodes:
                    i, j = nodes.pop(0)
                    if i == di and j == dj:
                        return step

                    for dx, dy in dirs:
                        x, y = i + dx, j + dy
                        if 0 <= x < m and 0 <= y < n and not seen[x][y] and grid[x][y] in (c, 'D'):
                            seen[x][y] = True
                            q.append((x, y))
                step += 1
            return -1

        res = ""
        best = None  # (time, cost)
        for k in range(len(modes)):
            step = BFS(str(k + 1))
            if step == -1:
                continue
            cells = step - 1  # leaving S is free
            cur = (cells * times[k], cells * costs[k])
            if best is None or cur[0] < best[0]:
                best = cur
                res = modes[k]

        return res
