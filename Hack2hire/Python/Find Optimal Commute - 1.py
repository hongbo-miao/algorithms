# https://www.hack2hire.com/question-bank/questions/coding-questions/68521e291af0034b322764c7/practice?questionId=6944670d867a3f9f539ff548&collectionKey=hack2hire-50-picks

from typing import List

class Solution:
    def findOptimalCommute(
        self, 
        grid: List[List[str]], 
        modes: List[str], 
        costs: List[int], 
        times: List[int]
    ) -> List[int]:
        m, n = len(grid), len(grid[0])
        dirs = [[0, 1], [1, 0], [0, -1], [-1, 0]]

        # 1. Locate Start 'S' and Destination 'D'
        si = sj = di = dj = -1
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 'S':
                    si, sj = i, j
                elif grid[i][j] == 'D':
                    di, dj = i, j

        inf = float('inf')

        def BFS():
            # dist[i][j] stores the optimal (time, cost) tuple to reach cell (i, j)
            dist = [[(inf, inf)] * n for _ in range(m)]
            dist[si][sj] = (0, 0)
            q = [(si, sj)]

            while q:
                nodes = q.copy()
                q = []
                while nodes:
                    i, j = nodes.pop(0)
                    
                    # Terminal guard: stop expanding past destination 'D'
                    if i == di and j == dj:
                        continue  # never leave D

                    # Determine departure costs/times from current cell (i, j)
                    dt = dc = 0
                    if grid[i][j] != 'S':
                        k = int(grid[i][j]) - 1
                        dt, dc = times[k], costs[k]
                    t, c = dist[i][j]

                    # Explore 4 orthogonal adjacent cells
                    for dx, dy in dirs:
                        x, y = i + dx, j + dy
                        if 0 <= x < m and 0 <= y < n and grid[x][y] != 'X':
                            cur = (t + dt, c + dc)

                            # Update and re-enqueue if a better path is found
                            if cur < dist[x][y]:
                                dist[x][y] = cur
                                q.append((x, y))
            return dist[di][dj]

        t, c = BFS()
        if t == inf:
            return [-1, -1]
        return [t, c]
