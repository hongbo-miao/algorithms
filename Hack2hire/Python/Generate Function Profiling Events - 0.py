# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/69308191cd79766b0b310224/practice?questionId=69308197cd79766b0b310225

from typing import List

def parse(sample: str):
    time, _, stack = sample.partition(":")
    return int(time), (stack.split("->") if stack else [])


class Solution:
    def stackEvents(self, samples: List[str]) -> List[str]:
        events = []
        prev = []  # Stores the stack paths from the previous sample

        for sample in samples:
            time, frames = parse(sample)

            # Represent each call frame as a prefix tuple of the stack path.
            # Example: ["main", "calc"] -> [('main',), ('main', 'calc')]
            #
            # WHY PREFIX TUPLES?
            # Using unique path prefixes prevents confusion when recursive calls occur
            # (e.g., "a->b->a" produces ('a',), ('a','b'), and ('a','b','a')).
            curr = [tuple(frames[:i + 1]) for i in range(len(frames))]

            # Convert to sets for O(1) lookup speed during comparison
            prev_set = set(prev)
            curr_set = set(curr)

            # -------------------------------------------------------------
            # 1. GENERATE "END" EVENTS (INNERMOST -> OUTERMOST)
            # -------------------------------------------------------------
            # We iterate through 'prev' in REVERSED order (top of stack to bottom).
            # WHY REVERSED?
            # Inner functions must complete and exit before their caller functions can.
            for p in reversed(prev):
                if p not in curr_set:
                    # p[-1] extracts the innermost function name at the leaf of the path
                    events.append(f"end:{time}:{p[-1]}")

            # -------------------------------------------------------------
            # 2. GENERATE "START" EVENTS (OUTERMOST -> INNERMOST)
            # -------------------------------------------------------------
            # We iterate through 'curr' in FORWARD order (bottom of stack to top).
            # WHY FORWARD?
            # Outer caller functions start executing before the inner functions they invoke.
            for p in curr:
                if p not in prev_set:
                    events.append(f"start:{time}:{p[-1]}")

            # Update state for comparison in the next iteration
            prev = curr
        return events
