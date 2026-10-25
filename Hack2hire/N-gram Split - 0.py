# https://www.hack2hire.com/question-bank/companies/xai/coding-questions/67fad653ba41b3368f4e5869/practice?questionId=67fad958ba41b3368f4e586c


from typing import List

# Greedy approach
class Solution:
    def splitByBigram(self, text: str, dictionary: List[str]) -> List[str]:
        words = text.split()
        phrases = set(dictionary)
        result = []
        i = 0

        while i < len(words):
            candidate = " ".join(words[i : i + 2])
            if candidate in phrases:
                result.append(candidate)
                i += 2
            else:
                result.append(words[i])
                i += 1

        return result
