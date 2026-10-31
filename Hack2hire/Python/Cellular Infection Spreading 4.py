# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/69d4147079bf03c0074bcec0/practice?questionId=6a4ff779665efda9311f57b5

from typing import List

class Solution:
    def minimumDeaths(
        self,
        grid: List[List[int]],
        threshold: int,
        recoveryDays: int,
        deathThreshold: int,
    ) -> int:
        m, n = len(grid), len(grid[0])

        # burn nothing
        best = self.simulate(grid, -1, -1, threshold, recoveryDays, deathThreshold)

        # burn row i
        for i in range(m):
            best = min(
                best,
                self.simulate(grid, i, -1, threshold, recoveryDays, deathThreshold),
            )

        # burn column j
        for j in range(n):
            best = min(
                best,
                self.simulate(grid, -1, j, threshold, recoveryDays, deathThreshold),
            )
        return best

    def simulate(
        self,
        originalGrid: List[List[int]],
        burnRow: int,
        burnCol: int,
        threshold: int,
        recoveryDays: int,
        deathThreshold: int,
    ) -> int:
        m, n = len(originalGrid), len(originalGrid[0])
        # Burned cells become 4: not healthy, not infected, never counted
        grid = [
            [4 if i == burnRow or j == burnCol else originalGrid[i][j] for j in range(n)]
            for i in range(m)
        ]
        count = [[0] * n for _ in range(m)]
        dirs = [[0, 1], [1, 0], [0, -1], [-1, 0], [1, 1], [1, -1], [-1, 1], [-1, -1]]

        step = 0
        dead = 0
        q = [(i, j) for i in range(m) for j in range(n) if grid[i][j] == 1]
        if not q:
            return 0

        # Initial infected cells are fatal if enough initial infected neighbors surround them
        for i, j in q:
            c = 0
            for dx, dy in dirs:
                x, y = i + dx, j + dy
                if 0 <= x < m and 0 <= y < n and grid[x][y] == 1:
                    c += 1
            if c >= deathThreshold:
                dead += 1

        days = []  # days[d] = cells infected on day d

        while q:
            days.append(q)
            nodes = q.copy()
            q = []

            # Cells infected recoveryDays ago stop being contagious
            if step >= recoveryDays:
                for i, j in days[step - recoveryDays]:
                    grid[i][j] = 2
                    for dx, dy in dirs:
                        x, y = i + dx, j + dy
                        if 0 <= x < m and 0 <= y < n and grid[x][y] == 0:
                            count[x][y] -= 1

            while nodes:
                i, j = nodes.pop(0)
                for dx, dy in dirs:
                    x, y = i + dx, j + dy
                    if 0 <= x < m and 0 <= y < n and grid[x][y] == 0:
                        count[x][y] += 1
                        if count[x][y] == threshold:
                            q.append((x, y))

            # Mark after the whole day so spread stays simultaneous
            for x, y in q:
                grid[x][y] = 1
                if count[x][y] >= deathThreshold:
                    dead += 1
            if q:
                step += 1

        return dead
