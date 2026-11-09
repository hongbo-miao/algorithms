# https://www.hack2hire.com/question-bank/questions/coding-questions/68ac0a961bf7d2097f647ee1/practice?questionId=68ac0aa71bf7d2097f647ee2&collectionKey=hack2hire-50-picks

from collections import Counter
from typing import List


class Solution:
    def findMostFrequentCallStack(self, traces: List[str]) -> List[str]:
        """
        Example: traces = ["-> func1", "-> func2", "<- func2", "-> func2", "<- func2", "<- func1"]

        Event       Stack after         Recorded chain      Counts so far
        ---------   -----------------   -----------------   ----------------------
        -> func1    [func1]             func1               func1: 1
        -> func2    [func1, func2]      func1 -> func2      func1 -> func2: 1
        <- func2    [func1]             (none)              unchanged
        -> func2    [func1, func2]      func1 -> func2      func1 -> func2: 2
        <- func2    [func1]             (none)              unchanged
        <- func1    []                  (none)              unchanged

        Final counts: {"func1": 1, "func1 -> func2": 2}
        Highest count is 2, so the answer is ["func1 -> func2", "2"].

        Note: returns only change the stack. Chains are recorded only on calls.
        """

        # The stack holds the functions that are currently active,
        # ordered from the first called (bottom) to the most recent (top).
        stack = []

        # Maps each call chain (as a string) to how many times it was recorded.
        # Counter returns 0 for missing keys, so we can increment directly.
        counts = Counter()

        for trace in traces:
            if trace.startswith("->"):
                # A function was called: strip the "-> " prefix (3 characters)
                # and push the name onto the stack.
                stack.append(trace[3:])

                # The problem says to record the chain right after every call.
                # Joining the stack turns it into one hashable string, e.g.
                # ["main", "onButtonPress"] -> "main -> onButtonPress".
                counts[" -> ".join(stack)] += 1
            else:
                # Otherwise it's a "<- name" return, so the most recent call
                # is finished. Pop it to restore the caller's chain.
                # (Input is guaranteed valid, so no empty-stack check is needed.)
                stack.pop()

        # Pick the chain with the highest count. The key is a tuple, and Python
        # compares tuples left to right, so:
        #   1. the higher count wins
        #   2. if counts tie, the larger number of " -> " separators wins,
        #      which means the deeper chain (more functions)
        best = max(counts, key=lambda chain: (counts[chain], chain.count(" -> ")))

        # The problem expects the count as a string.
        return [best, str(counts[best])]
