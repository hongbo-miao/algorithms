# https://www.hack2hire.com/question-bank/companies/google/coding-questions/67886cfb402dc47b67a1493f/practice?questionId=67886e3c402dc47b67a14940

from typing import List
from sortedcontainers import SortedList

class Solution:
    def SlidingWindowAverage(self, nums: List[int], windowSize: int, k: int) -> List[float]:
        """
        Time:  O(n * (log w + k))
            n = len(nums), w = windowSize
            Per element:
                - window.add(x)       -> O(log w)
                - window.remove(old)  -> O(log w)
                - sum(window[-k:])    -> O(log w + k)
            Repeated for n elements, so O(n * (log w + k)).
            Worst case is k close to w, which makes it O(n * w).
            (Summing window[:keep] instead gives O(n * (log w + w - k)).)

        Space: O(w)
            - `window` holds at most windowSize + 1 values at any moment.
            - `result` holds n - w + 1 averages. This is the required output,
                so it is usually not counted as extra space.
            - Everything else (total, keep, i, x, old) is O(1).
            Total extra space: O(w).
        """
        if windowSize > len(nums) or not 0 <= k < windowSize:
            return []

        # SortedList: a list that stays sorted after every add/remove.
        # Internally it is NOT one big array. It is a list of small sorted
        # "buckets" (default ~1000 items each), plus a list of each bucket's max:
        #
        #   buckets: [[1, 3, 4], [7, 8, 9], [12, 15]]
        #   maxes:   [4, 9, 15]
        #
        # Because buckets are small, inserting or deleting in the middle only
        # shifts a few items, instead of shifting all n like a plain list would.
        window = SortedList()          # space: O(w)
        total = 0                      # running sum of the current window
        keep = windowSize - k          # how many values count toward the average
        result = []                    # space: O(n - w + 1), the output

        for i, x in enumerate(nums):   # runs n times
            # add(x): binary search `maxes` to find the right bucket,
            # then binary search inside that bucket and insert.
            # Duplicates are fine; they are stored as separate entries.
            # Time: O(log w)
            window.add(x)
            total += x

            # Window is now too big (size windowSize + 1), so evict the element
            # that just slid out on the left.
            if i >= windowSize:
                old = nums[i - windowSize]
                # remove(old): binary search to locate one occurrence and delete
                # it. Only ONE copy is removed if there are duplicates.
                # (Raises ValueError if the value is missing, which can't
                # happen here because we always remove something we added.)
                # Time: O(log w)
                window.remove(old)
                total -= old

            # First full window is complete once i reaches windowSize - 1.
            if i >= windowSize - 1:
                # Sorted ascending, so the largest k values are at the END.
                # window[-k:] uses SortedList's positional index to jump
                # straight to the right bucket, then copies k items out.
                # The `if k else 0` matters because window[-0:] would return
                # the WHOLE list, not an empty one.
                # Time: O(log w + k)   <- the dominant term when k is large
                top_k = sum(window[-k:]) if k else 0

                # Average of everything except the k largest. Time: O(1)
                result.append((total - top_k) / keep)

        return result
