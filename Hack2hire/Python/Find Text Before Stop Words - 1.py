# https://www.hack2hire.com/question-bank/companies/perplexity/coding-questions/69dfe74795e80ae213e5c78f/practice?questionId=69dfee0f95e80ae213e5c7bc

from typing import List

class Solution:
    def processStream(self, textChunks: List[str], stopWords: List[str]) -> str:
        maxLen = max(len(w) for w in stopWords)
        buffer = ""
        output = []

        def findEarliest(s: str) -> int:
            earliest = len(s)
            for w in stopWords:
                i = s.find(w)
                if i != -1 and i < earliest:
                    earliest = i
            return earliest  # len(s) means "not found"

        for chunk in textChunks:
            window = buffer + chunk
            earliest = findEarliest(window)

            # safeEnd splits the current window into two zones:
            #
            # [------------------- current window -------------------]
            # |------------ safe zone ------------|-- last maxLen-1 --|
            #                                     ^
            #                                  safeEnd
            #
            # Safe zone  (index < safeEnd):
            #   No unfinished stop word can START here, because a stop word
            #   starting here would be at most maxLen long and would already
            #   end inside this window. So this part is final.
            #
            # Tail zone  (index >= safeEnd):
            #   A stop word could START here and finish in the NEXT chunk,
            #   so we keep these characters in the buffer and decide later.
            #
            # Example with maxLen = 8 (tail = 7 chars) and len(window) = 15:
            #   safeEnd = 15 - 7 = 8
            #   indices 0..7  -> safe zone
            #   indices 8..14 -> tail zone
            safeEnd = len(window) - (maxLen - 1)

            # Commit only if no longer stop word starting earlier could still complete.
            # A match at `earliest` is trustworthy only if it lies in the safe zone
            # (earliest <= safeEnd). Any unfinished word starts at safeEnd or later,
            # so it cannot beat this match.
            if earliest < len(window) and earliest <= safeEnd:
                output.append(window[:earliest])
                return "".join(output)

            # Otherwise flush the safe zone and keep the tail (and any tentative match).
            # If the window is shorter than the tail, safeEnd is negative: clamp to 0
            # so nothing is flushed and the whole window stays in the buffer.
            safeEnd = max(safeEnd, 0)
            output.append(window[:safeEnd])
            buffer = window[safeEnd:]

        # End of stream: no more text is coming, so resolve whatever the buffer holds.
        output.append(buffer[:findEarliest(buffer)])
        return "".join(output)
