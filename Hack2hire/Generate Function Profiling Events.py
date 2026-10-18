# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/69308191cd79766b0b310224/practice?questionId=69308197cd79766b0b310225

from typing import List

class Solution:
    def stackEvents(self, samples: List[str]) -> List[str]:
        events = []
        prev = []

        for sample in samples:
            time, _, trace = sample.partition(":")
            curr = trace.split("->") if trace else []

            # Length of the common prefix
            prefix = 0
            for a, b in zip(prev, curr):
                if a != b:
                    break
                prefix += 1

            # End old frames (innermost first), then start new ones
            events += [f"end:{time}:{f}" for f in reversed(prev[prefix:])]
            events += [f"start:{time}:{f}" for f in curr[prefix:]]

            prev = curr

        return events
