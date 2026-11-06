# https://www.hack2hire.com/question-bank/questions/coding-questions/6933c5bb5f306485cc5f07bf/practice?questionId=6933c5c85f306485cc5f07c0&collectionKey=hack2hire-50-picks

from typing import List

class Solution:
    def maxPerimeter(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0
        m, n = len(grid), len(grid[0])
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        seen = set()

        def go(x, y):
            st = [(x, y)]
            seen.add((x, y))
            perimeter = 0

            while st:
                x, y = st.pop()
                for dx, dy in dirs:
                    i, j = x + dx, y + dy
                    # boundary or water: this edge counts
                    if not (0 <= i < m and 0 <= j < n) or grid[i][j] == 0:
                        perimeter += 1
                        continue
                    if (i, j) not in seen:
                        st.append((i, j))
                        seen.add((i, j))
            return perimeter

        res = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1 and (i, j) not in seen:
                    res = max(res, go(i, j))
        return res
