# https://www.hack2hire.com/question-bank/questions/coding-questions/6867207da2d59460201f2cad/practice

from typing import List

class Solution:
    def findSmallestIndex(self, nums: List[int], k: int) -> int:
        """
        Core Phenomenon & Approach:
        1. Removal Split: Removing k consecutive elements starting at 'start' divides the array into two parts:
            - Left elements (0 .. start-1): Indices remain unaffected; original parity is preserved.
            - Right elements (start+k .. n-1): Shift left by k positions due to the removed window.
        2. Parity Flip Rule:
            - If k is odd: The index parity of right elements flips (original even becomes new odd, original odd becomes new even).
            - If k is even: The index parity of right elements remains unchanged.
        3. Prefix Sum Optimization:
            Using even/odd prefix sums, the total new even and odd sums can be calculated in O(1) time per window, yielding an overall O(n) time complexity.
        """

        n = len(nums)

        # evenPrefix[i] / oddPrefix[i] = sum of elements at even / odd indices among the first i elements
        evenPrefix = [0] * (n + 1)
        oddPrefix = [0] * (n + 1)

        for i, value in enumerate(nums):
            evenPrefix[i + 1] = evenPrefix[i] + (value if i % 2 == 0 else 0)
            oddPrefix[i + 1] = oddPrefix[i] + (value if i % 2 == 1 else 0)

        totalEven = evenPrefix[n]
        totalOdd = oddPrefix[n]
        parityFlips = k % 2 == 1  # elements after the removed window shift by k positions

        for start in range(n - k + 1):
            # Elements before the window keep their parity
            evenBefore = evenPrefix[start]
            oddBefore = oddPrefix[start]

            # Elements after the window (indices start + k .. n - 1)
            evenSuffix = totalEven - evenPrefix[start + k]
            oddSuffix = totalOdd - oddPrefix[start + k]

            if parityFlips:
                evenSuffix, oddSuffix = oddSuffix, evenSuffix

            if evenBefore + evenSuffix == oddBefore + oddSuffix:
                return start

        return -1
