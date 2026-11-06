# https://www.hack2hire.com/question-bank/questions/coding-questions/6789faf011318cc872dd83f2/practice?questionId=6789faf811318cc872dd83f3&collectionKey=hack2hire-50-picks


from typing import List

class Solution:
    def findRobotsPosition(self, board: List[List[str]], distance: List[int]) -> List[List[int]]:
        if not board or not board[0] or len(distance) != 4:
            return []

        m, n = len(board), len(board[0])
        # same order as distance: left, top, bottom, right
        dirs = [(0, -1), (-1, 0), (1, 0), (0, 1)]

        def go(x, y, dx, dy):
            steps = 1  # distance to the first cell, which may be X or the edge
            i, j = x + dx, y + dy
            while 0 <= i < m and 0 <= j < n and board[i][j] != 'X':
                steps += 1
                i += dx
                j += dy
            return steps

        res = []
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'O':
                    if [go(i, j, dx, dy) for dx, dy in dirs] == distance:
                        res.append([i, j])
        return res
