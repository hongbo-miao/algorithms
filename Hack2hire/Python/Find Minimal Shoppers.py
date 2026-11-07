# https://www.hack2hire.com/question-bank/questions/coding-questions/688102f5f96758aa78e1d679/practice?questionId=688102fcf96758aa78e1d67a&collectionKey=hack2hire-50-picks

from typing import List
import heapq

class Solution:
    """
    High-Level Strategy: Simulation + Binary Search

    Key Insight:
    Total wait time monotonically decreases as the number of shoppers (m) increases. 
    This monotonicity allows us to use Binary Search to find the minimum feasible number of shoppers.

    1. Preprocessing & Constraint Conversion:
    - Sort orders by arrival time to satisfy the FIFO (First-In, First-Out) requirement.
    - Convert average wait time constraint (total / n <= k) into a total wait time limit (total <= k * n)

    2. Core Simulator (`total_wait(m)`):
    - Min-Heap Scheduling: Maintain a min-heap of size `m` storing the earliest time each 
        shopper becomes free.
    - Greedy Assignment: Assign each arriving order to the shopper who becomes available first:
        start_time = max(shopper_free_time, arrival_time)
        end_time   = start_time + duration
        wait_time  = end_time - arrival_time
    - Push `end_time` back into the heap and accumulate `wait_time`.

    3. Binary Search Controller (Half-open interval `[1, n + 1)`):
    - Search space: 1 to n shoppers (n + 1 serves as a sentinel for "impossible").
    - Shrink search range based on feasibility:
        - If feasible: try fewer shoppers (`r = m`).
        - If infeasible: increase shoppers (`l = m + 1`).
    - Post-processing: If `l == n + 1`, even assigning one shopper per order fails -> return -1. 
        Otherwise, return `l`.

    Analogy:
    `total_wait(m)` acts like an airport security lane simulator (calculating total queue time with m lanes open),
    while Binary Search acts like the airport manager finding the minimum lanes needed to keep average wait time under k.
    """
    def getMinShoppers(self, orders: List[List[int]], k: float) -> int:
        if not orders:
            return 0

        n = len(orders)
        orders = sorted(orders, key=lambda x: (x[1], x[0]))
        limit = k * n

        def total_wait(m: int) -> int:

            heap = [0] * m  # all m shoppers are idle and immediately available to accept incoming orders 
            total = 0
            for dur, arr in orders:
                free = heapq.heappop(heap)
                end = max(free, arr) + dur
                total += end - arr
                heapq.heappush(heap, end)
            return total

        # Time O(n log^2 n)
        # Space O(n)
        l = 1
        r = n + 1  # exclusive; n + 1 means "no valid m"

        while l < r:
            m = (l + r) // 2
            if total_wait(m) <= limit:
                r = m
            else:
                l = m + 1

        # Post-processing:
        # End condition: l == r
        if l != n + 1:
            return l
        return -1
