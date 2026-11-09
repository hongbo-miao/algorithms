# https://www.hack2hire.com/question-bank/questions/coding-questions/68ac40c41bf7d2097f647eef/practice?questionId=68ac41b61bf7d2097f647ef1&collectionKey=hack2hire-50-picks

from typing import List
from collections import deque

class Solution:
    def rateLimit(self, timestamps: List[int], maxRequests: int, windowSize: int) -> List[bool]:
        allowed = deque()
        res = []
        for t in timestamps:
            start = t - windowSize + 1  # window is [start, t]

            # Remove requests outside the current window
            while allowed and allowed[0] < start:
                allowed.popleft()

            # Check if we can allow this request
            if len(allowed) < maxRequests:
                allowed.append(t)
                res.append(True)
            else:
                res.append(False)

        return res
