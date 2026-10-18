# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/6a373b2b6849fecc81442861/practice?questionId=6a373b356849fecc81442862

from typing import List

class Solution:
    def findLoopStart(self, instructions: List[str]) -> int:
        # TODO: Implement findLoopStart logic

        # Actually there is no "global accumulator" here. We don't need track a running total.
        n = len(instructions)
        visited = set()   # indices of instructions we've already executed
        index = 0         # the "program counter": which instruction runs next

        # Keep running until we either fall off the end or hit a repeat
        while 0 <= index < n and index not in visited:
            visited.add(index)

            op, value = instructions[index].split()

            if op == "jump":
                index += int(value)   # only "jump" moves by its value (e.g. "-2" or "+3")
            else:
                index += 1            # "plus" and "next" just go to the next instruction

        # If we stopped on an index we've already seen, that's where the loop starts.
        # Otherwise we ran off the end of the program, so there is no loop.
        return index if index in visited else -1
