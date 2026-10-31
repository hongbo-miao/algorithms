# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/69308191cd79766b0b310224/practice?questionId=69308716cd79766b0b310229

from typing import List

def parse(sample: str):
    time, _, stack = sample.partition(":")
    return int(time), (stack.split("->") if stack else [])


class Solution:
    def suffixDebouncedEvents(self, samples: List[str], n: int) -> List[str]:
        events, prev_valid = [], []
        info = {}  # path -> (streak, first_time)
        for sample in samples:
            time, frames = parse(sample)
            # e.g., ["main", "calc"] -> [('main', 'calc'), ('calc',)]
            paths = [tuple(frames[i:]) for i in range(len(frames))]   # changed: suffixes

            new_info = {}
            for p in paths:
                streak, first_time = info.get(p, (0, time))
                new_info[p] = (streak + 1, first_time)
            info = new_info

            valid = [p for p in paths if info[p][0] >= n]
            prev_set, valid_set = set(prev_valid), set(valid)

            for p in reversed(prev_valid):
                if p not in valid_set:
                    events.append(f"end:{time}:{p[0]}")                # changed: name is first frame
            for p in valid:
                if p not in prev_set:
                    events.append(f"start:{info[p][1]}:{p[0]}")        # changed: name is first frame
            prev_valid = valid
        return events
