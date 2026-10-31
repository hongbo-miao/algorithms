# https://www.hack2hire.com/question-bank/companies/google/coding-questions/68f6f35f86f7cb4953d40fbb/practice?questionId=68f6f36986f7cb4953d40fbc

from typing import List

class Solution:
    def bestStart(
        self, energyCosts: List[int], points: List[int], initialEnergy: int
    ) -> int:
        n = len(points)
        bestPoints  = float("-inf")
        bestIndex = -1
        j = 0  # window [i, j): layers passed from start i
        cost = pts = 0  # energy used / points gained in the window

        for i in range(n):
            # Expand: ball keeps falling while the next layer is affordable
            while j < n and cost + energyCosts[j] <= initialEnergy:
                cost += energyCosts[j]
                pts += points[j]
                j += 1

            # Empty window: layer i itself is unaffordable, skip it
            if j == i:
                j = i + 1
                continue

            # Strict ">" keeps the smallest index on ties
            if pts > bestPoints:
                bestPoints, bestIndex = pts, i

            # Shrink: drop layer i (valid since costs > 0, so j never moves back)
            cost -= energyCosts[i]
            pts -= points[i]

        return bestIndex
