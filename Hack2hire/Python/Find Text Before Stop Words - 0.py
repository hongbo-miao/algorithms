# https://www.hack2hire.com/question-bank/companies/perplexity/coding-questions/69dfe74795e80ae213e5c78f/practice?questionId=69dfe86895e80ae213e5c79a

from typing import List

class Solution:
    def findTextBeforeStop(self, text: str, stopWords: List[str]) -> str:
        earliest = len(text)

        for w in stopWords:
            i = text.find(w)
            if i != -1 and i < earliest:
                earliest = i

        return text[:earliest]
