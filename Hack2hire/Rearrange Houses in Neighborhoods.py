# https://www.hack2hire.com/question-bank/companies/google/coding-questions/67eae4964c9bb801bfd0ef47/practice?questionId=67eae60e4c9bb801bfd0ef48

from collections import Counter
from typing import List

class Solution:
    """
    Greedy pproach:
    1. Count how often each number appears across the whole grid.
    2. Build one sequence: most frequent number first, repeated `count` times.
    Ties go by smaller value.
    3. Fill the grid column by column (down column 0, then column 1, ...),
    taking numbers from that sequence in order.
    - Moving down a column visits different rows, so a number placed in
        consecutive cells lands in different rows (no duplicates in a row).
    - Rows too short for the current column are skipped, so row lengths
        never change.
    4. Sort each row ascending.
    5. If any row still has a duplicate, return the original input.

    Example: [[1,2], [4,4,7,8], [4,9,9,9]]

    Counts:   4->3, 9->3, 1->1, 2->1, 7->1, 8->1
    Sequence: 4,4,4, 9,9,9, 1, 2, 7, 8

    Column | Rows filled                 | Values placed
    -------|-----------------------------|--------------
    0      | row0, row1, row2            | 4, 4, 4
    1      | row0, row1, row2            | 9, 9, 9
    2      | row1, row2 (row0 too short) | 1, 2
    3      | row1, row2                  | 7, 8

    After sorting: [[4,9], [1,4,7,9], [2,4,8,9]]
    """
    def rearrangeHouses(self, houses: List[List[int]]) -> List[List[int]]:
        original = [row[:] for row in houses]

        # 1. Count each value
        freq = Counter(v for row in houses for v in row)

        # 2. Most frequent first, ties by smaller value
        ordered = []
        for value, count in sorted(freq.items(), key=lambda x: (-x[1], x[0])):
            ordered.extend([value] * count)

        # 3. Fill column by column, using an index to track the next value
        idx = 0
        max_col = max(len(row) for row in houses)
        for j in range(max_col):
            for row in houses:
                if j < len(row):
                    row[j] = ordered[idx]
                    idx += 1

        # 4. Sort each row and check for duplicates
        for row in houses:
            row.sort()
            if len(set(row)) != len(row):
                return original

        return houses
