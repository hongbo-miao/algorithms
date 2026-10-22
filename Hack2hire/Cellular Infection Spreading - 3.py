# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/69d4147079bf03c0074bcec0/practice?questionId=69d414a479bf03c0074bcec5

from typing import List

class Solution:
    def daysToFullStabilityWithRecovery(self, grid: List[List[int]], threshold: int, recoveryDays: int) -> int:
        m, n = len(grid), len(grid[0])
        count = [[0] * n for _ in range(m)]
        dirs = [[0, 1], [1, 0], [0, -1], [-1, 0], [1, 1], [1, -1], [-1, 1], [-1, -1]]

        step = 0
        q = [(i, j) for i in range(m) for j in range(n) if grid[i][j] == 1]
        if not q:
            return 0
        days = []  # days[d] = cells infected on day d

        while q:
            days.append(q)
            nodes = q.copy()
            q = []
            
            # Cells infected recoveryDays ago recover before today's spread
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
            step += 1

        # Last infection happened on day step - 1, and it recovers recoveryDays later
        return step - 1 + recoveryDays
