# https://www.hack2hire.com/question-bank/companies/google/coding-questions/677c3ffa5cbaff553b53b069/practice?questionId=677c44295cbaff553b53b06a

from collections import defaultdict


class Solution:
    def canTypeWord(self, keyboard, jumpDistance, word):
        graph = defaultdict(list)
        for i, row in enumerate(keyboard):
            for j, col in enumerate(row):
                graph[col].append((i, j))

        # If any character in the word isn't on the keyboard, it's impossible
        if any(c not in graph for c in word):
            return False

        # Multi-source start: every cell holding the first letter, with k = 0
        # State is (x, y, k): finger position and index of the char just typed
        q = [(x, y, 0) for x, y in graph[word[0]]]
        seen = set(q)
        target = len(word) - 1  # k value that means the whole word is typed

        while q:
            u = q.pop(0)
            x, y, k = u

            # Typed the last character, so the word is possible
            if k == target:
                return True

            # Try every cell of the next character within jump distance
            for nx, ny in graph[word[k + 1]]:
                v = (nx, ny, k + 1)
                if v not in seen and abs(x - nx) + abs(y - ny) <= jumpDistance:
                    q.append(v)
                    seen.add(v)

        # Queue emptied without finishing the word
        return False
