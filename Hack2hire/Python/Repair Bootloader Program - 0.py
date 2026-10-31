# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/6a373b2b6849fecc81442861/practice?questionId=6a373b356849fecc81442862

from typing import List


class Solution:
    def findLoopStart(self, instructions: List[str]) -> int:
        n = len(instructions)
        seen = set()
        i = 0

        while 0 <= i < n:
            if i in seen:
                return i
            seen.add(i)

            op, val = instructions[i].split()
            i += int(val) if op == "jump" else 1

        return -1
