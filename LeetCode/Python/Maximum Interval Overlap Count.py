# https://www.hack2hire.com/question-bank/companies/netflix/coding-questions/68eda9b25abdefad4f6693bd/practice?questionId=68eda9cd5abdefad4f6693be

from typing import List

class Solution:
    """
    Core Solution Approach (Sweep-Line Algorithm):

    1. Event Breakdown:
    Split each closed interval [start, end] into two discrete events:
    - Start event: at position `start`, overlap count +1.
    - End event: at position `end`, overlap count 0.

    2. Event Sorting:
    Sort all events in ascending order by position.
    - Crucial detail for closed intervals: If a start point matches an end point
        (e.g., [1, 3] and [3, 5] overlap at x = 3), start events (+1) MUST be processed
        before end events (0) at the exact same coordinate.

    3. Line Sweep & Counting:
    Traverse the sorted events from left to right, updating `current_overlap`
    and recording the peak count in `max_overlap`.


    Step-by-Step Trace (Example 1: intervals = [[1, 3], [2, 5], [4, 6]]):

    +-----------+------------+-----------------+-------------+------------------------------------+
    | Point (x) | Event Type | current_overlap | max_overlap | Notes                              |
    +-----------+------------+-----------------+-------------+------------------------------------+
    |     1     | Start (+1) |    0 + 1 = 1    |      1      | Enter [1, 3]                       |
    |     2     | Start (+1) |    1 + 1 = 2    |      2      | Enter [2, 5] (Covered by 2)        |
    |     3     | End (0)    |    2 - 1 = 1    |      2      | Exit [1, 3]                        |
    |     4     | Start (+1) |    1 + 1 = 2    |      2      | Enter [4, 6] (Covered by 2)        |
    |     5     | End (0)    |    2 - 1 = 1    |      2      | Exit [2, 5]                        |
    |     6     | End (0)    |    1 - 1 = 0    |      2      | Exit [4, 6]                        |
    +-----------+------------+-----------------+-------------+------------------------------------+
    Result: max_overlap = 2


    Complexity Analysis:
    - Time Complexity: O(N log N) due to sorting 2N events.
    - Space Complexity: O(N) to store 2N events.
    """

    def maxOverlap(self, intervals: List[List[int]]) -> int:
        events = []

        # Transform each interval into two discrete events
        for start, end in intervals:
            # Assign 0 to start events and +1 to end events.
            # This ensures that when sorting, start events (0) come before end events (+1)
            # at the exact same coordinate (required for closed intervals).
            events.append((start, 0))
            events.append((end, 1))

        # Sort primarily by position ascending.
        # For identical positions, 0 (start) comes before 1 (end).
        events.sort()

        max_overlap = 0
        current_overlap = 0

        # Sweep through all sorted events
        for _position, event_type in events:
            if event_type == 0:  # Entering an interval
                current_overlap += 1
                max_overlap = max(max_overlap, current_overlap)
            else:  # Exiting an interval
                current_overlap -= 1

        return max_overlap
