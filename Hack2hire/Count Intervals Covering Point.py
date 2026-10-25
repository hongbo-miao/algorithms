# https://www.hack2hire.com/question-bank/companies/netflix/coding-questions/692fc0e2cd79766b0b31019f/practice?questionId=692fc0f4cd79766b0b3101a0

from typing import List
import bisect

# e.g., First, extract all start points and end points into two separate arrays and sort each in ascending order:
# Original Intervals: [1, 3], [2, 5], [4, 6]
# Sorted Start Points (starts): [1, 2, 4]
# Sorted End Points (ends): [3, 5, 6]
#
# Point x :   0   1   2   3   4   5   6   7
# [1, 3]      [===|===|===]
# [2, 5]          [===|===|===|===]
# [4, 6]                  [===|===|===]
# -----------------------------------------
# Coverage:   0   1   2   2   2   2   1   0
#
# Core Formula
# For any query point x:
# Intervals covering x = (Count of l ≤ x) - (Count of r < x)
# - Count of l <= x: Total intervals that have started at or before point x (found using binary search on starts).
# - Count of r < x: Total intervals that have ended strictly before point x (found using binary search on ends).
#
# e.g., For x = 4:
#   - Started <= 4 -> 3  (starts: [1, 2, 4])
#   - Ended < 4   -> 1  (ends:   [3])
#   - Result      -> 3 - 1 = 2 active intervals
class IntervalCounter:
    def __init__(self, intervals: List[List[int]]):
        self.starts = sorted([interval[0] for interval in intervals])
        self.ends = sorted([interval[1] for interval in intervals])

    def query(self, x: int) -> int:
        count_starts = bisect.bisect_right(self.starts, x)
        count_ends = bisect.bisect_left(self.ends, x)
        return count_starts - count_ends
