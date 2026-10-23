# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/69308191cd79766b0b310224/practice?questionId=69308714cd79766b0b310228

from typing import List

def parse(sample: str):
    time, _, stack = sample.partition(":")
    return int(time), (stack.split("->") if stack else [])


class Solution:
    def debouncedEvents(self, samples: List[str], n: int) -> List[str]:
        events, prev_valid = [], []
        info = {}  # path -> (streak, first_time)
        for sample in samples:
            time, frames = parse(sample)
            # e.g., ["main", "calc"] -> [('main',), ('main', 'calc')]
            paths = [tuple(frames[:i + 1]) for i in range(len(frames))]

            # 1. 更新记账本（没出现的路径直接丢弃，自动重置打卡次数）
            new_info = {}
            for p in paths:
                streak, first_time = info.get(p, (0, time))
                new_info[p] = (streak + 1, first_time)
            info = new_info

            # 2. 发证书：只留下打卡次数 >= n 的路径
            valid = [p for p in paths if info[p][0] >= n]
            prev_set, valid_set = set(prev_valid), set(valid)

            # 3. 发吊销通知（end）：上轮有证书，这轮没证书的
            for p in reversed(prev_valid):
                if p not in valid_set:
                    events.append(f"end:{time}:{p[-1]}")

            # 4. 发新办通知（start）：这轮新拿到证书的，用它首次打卡的时间 info[p][1]
            for p in valid:
                if p not in prev_set:
                    events.append(f"start:{info[p][1]}:{p[-1]}")

            prev_valid = valid
        return events
