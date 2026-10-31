# https://www.hack2hire.com/question-bank/companies/xai/coding-questions/67fad653ba41b3368f4e5869/practice?questionId=67fad958ba41b3368f4e586c


from typing import List

# Greedy approach
class Solution:
    def splitByNgram(self, text: str, dictionary: List[str], n: int) -> List[str]:
        words = text.split()
        phrases = set(dictionary)
        result = []
        i = 0

        while i < len(words):
            # Longest window first, down to a bigram
            # range(start, stop, step)
            for size in range(min(n, len(words) - i), 1, -1):
                candidate = " ".join(words[i : i + size])
                if candidate in phrases:
                    result.append(candidate)
                    i += size
                    break
            else:  # no n-gram matched
                result.append(words[i])
                i += 1

        return result
