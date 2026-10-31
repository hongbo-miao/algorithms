# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/6913b4290ac116974ccedd12/practice?questionId=6913b4310ac116974ccedd13

import heapq
from collections import defaultdict


class CreditSystem:
    def __init__(self):
        # After the example's setup calls, this holds:
        # {startTime: [expirationTime, amount]}
        #   self.grants = {
        #       10: [(60, 3)],    # grant "a": 3 credits, starts at 10, expires at 60
        #       20: [(40, 2)],    # grant "b": 2 credits, starts at 20, expires at 40
        #   }
        self.grants = defaultdict(list)

        # After the example's setup calls, this holds:
        # {time: total credits subtracted at that time}
        #   self.uses = {
        #       30: 1,            # subtract(1, 30)
        #       50: 3,            # subtract(3, 50)
        #   }
        self.uses = defaultdict(int)

    def grantCredit(
        self, id: str, amount: int, startTime: int, expirationTime: int
    ) -> None:
        # grantCredit("a", 3, 10, 60) -> grants[10].append((60, 3))
        self.grants[startTime].append((expirationTime, amount))

    def subtract(self, amount: int, timestamp: int) -> None:
        # subtract(1, 30) -> uses[30] += 1
        self.uses[timestamp] += amount

    def getBalance(self, timestamp: int) -> int:
        # Walkthrough below is for getBalance(50).

        # Step 1: Active grant pool (min-heap of (expiration, remaining)).
        # Starts empty: pq = []
        pq = []

        # Step 2: Collect event times <= 50.
        #   grants keys = {10, 20}, uses keys = {30, 50}
        #   union       = {10, 20, 30, 50}
        #   times       = [10, 20, 30, 50]
        times = sorted(
            t for t in self.grants.keys() | self.uses.keys() if t <= timestamp
        )

        # Step 3: Replay each event time in order.
        for t in times:
            # (a) Expire grants that have ended.
            #     t=10: pq = []                       -> nothing to expire
            #     t=20: pq = [(60,3)]                 -> 60 > 20, keep
            #     t=30: pq = [(40,2), (60,3)]         -> 40 > 30, keep
            #     t=50: pq = [(40,1), (60,3)]         -> 40 <= 50, REMOVE (40,1)
            #                                            pq = [(60,3)]
            while pq and pq[0][0] <= t:
                heapq.heappop(pq)

            # (b) Add grants that start at t.
            #     t=10: push (60,3)  -> pq = [(60,3)]
            #     t=20: push (40,2)  -> pq = [(40,2), (60,3)]   (b on top, expires sooner)
            #     t=30: nothing starts
            #     t=50: nothing starts
            for grant in self.grants.get(t, ()):
                heapq.heappush(pq, grant)

            # (c) Spend credits, soonest-expiring grant first.
            #     t=10: need = 0, skip
            #     t=20: need = 0, skip
            #     t=30: need = 1
            #           pop (40,2): take = min(1,2) = 1, need = 0
            #           leftover 1 -> push back (40,1)
            #           pq = [(40,1), (60,3)]
            #     t=50: need = 3 (pq was already trimmed to [(60,3)] in step a)
            #           pop (60,3): take = min(3,3) = 3, need = 0
            #           leftover 0 -> nothing pushed back
            #           pq = []
            need = self.uses.get(t, 0)
            while need > 0 and pq:
                end, remaining = heapq.heappop(pq)
                take = min(need, remaining)
                need -= take
                if remaining > take:
                    heapq.heappush(pq, (end, remaining - take))

            # need is 0 at every step here, so no -1.
            # (If at t=50 only 2 credits were available, need would be 1 -> return -1.)
            if need > 0:
                return -1

        # Step 4: Final calculation.
        #   pq = [] -> sum = 0, which matches the expected output for getBalance(50).
        return sum(rem for end, rem in pq if end > timestamp)
