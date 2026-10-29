# https://www.hack2hire.com/question-bank/companies/google/coding-questions/68c2d9081f64f4312b0a3df1/practice?questionId=68c2d9291f64f4312b0a3df2

from typing import List

class Solution:
    def findMedian(self, nums: List[int]) -> float:
        n = len(nums)

        # Time O(N * log R), R = 2^32 (value range)
        # Space O(1)
        def kth_smallest(k: int) -> int:  # k is 1-indexed
            l = -(2**31)
            r = 2**31  # exclusive upper bound, like r = len(nums)

            while l < r:
                m = (l + r) // 2
                if sum(x <= m for x in nums) < k:
                    l = m + 1
                else:
                    r = m

            # Post-processing:
            # End condition: l == r, the smallest value with at least k elements <= it
            # No bounds check needed: l never reaches 2^31
            return l

        if n % 2:
            return float(kth_smallest(n // 2 + 1))
        return (kth_smallest(n // 2) + kth_smallest(n // 2 + 1)) / 2
