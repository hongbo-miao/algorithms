# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/6a373b2b6849fecc81442861/practice?questionId=6a373b366849fecc81442863
from typing import List


class Solution:
    # Time Complexity: O(n^2)
    def runWithCorrection(self, instructions: List[str]) -> int:
        n = len(instructions)

        def run(flip_at):
            seen = set()
            acc = 0
            i = 0

            while 0 <= i < n:
                if i in seen:
                    return None          # loops forever
                seen.add(i)

                op, val = instructions[i].split()
                if i == flip_at and op != "plus":
                    op = "next" if op == "jump" else "jump"

                if op == "plus":
                    acc += int(val)
                i += int(val) if op == "jump" else 1

            return acc if i == n else None   # only i == n is a real termination

        for flip_at in range(-1, n):     # -1 means "no flip"
            result = run(flip_at)
            if result is not None:
                return result
